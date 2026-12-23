#!/usr/bin/env python3
"""Compare compiled Raichu graphics with source PNGs through the Yellow loader.

Requires PyBoy and Pillow. VRAM transfers are intercepted for deterministic
headless execution; decompression, header selection and tilemap code run in ROM.
"""
import argparse
from pathlib import Path
import re
from PIL import Image
from pyboy_test_helpers import read_symbols, start_routine_test


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    parser.add_argument("symbols", type=Path)
    args = parser.parse_args()
    symbols = read_symbols(args.symbols)
    addr = lambda name: symbols[name][1]
    game, mem, regs = start_routine_test(args.rom)

    def put(name, value):
        mem[addr(name)] = value

    def ret():
        sp = regs.SP
        regs.PC = mem[sp] | mem[sp + 1] << 8
        regs.SP = (sp + 2) & 0xffff

    def copy_video(_):
        dest, source, length = regs.HL, (regs.D << 8) | regs.E, regs.C * 16
        bank = mem[addr("hLoadedROMBank")]
        mem[0x2000] = regs.B
        data = [mem[(source + i) & 0xffff] for i in range(length)]
        mem[0x2000] = bank
        mem[dest:dest + length] = data
        ret()

    def run(name, value=0):
        bank, pc = symbols[name]
        mem[0x2000] = bank or 1
        mem[addr("hLoadedROMBank")] = bank or 1
        mem[0xdff0:0xdff2] = [0, 0xc0]
        regs.A, regs.F, regs.SP, regs.PC = value, 0, 0xdff0, pc
        for _ in range(120):
            game.tick(1, False)
            if regs.PC == 0xc000:
                return
        raise AssertionError((name, hex(regs.PC)))

    def tile(index):
        data = mem[0x8000 + index * 16:0x8010 + index * 16]
        image = Image.new("L", (8, 8))
        for y in range(8):
            for x in range(8):
                color = ((data[y * 2] >> (7 - x)) & 1) | (((data[y * 2 + 1] >> (7 - x)) & 1) << 1)
                image.putpixel((x, y), 255 - color * 85)
        return image

    files = {}
    for source in ("gfx/raichu.asm", "gfx/pikachu.asm"):
        files.update(re.findall(r'(?m)^(\w+)::\n\s*INCBIN "(gfx/[^"]+)\.(?:pic|2bpp)"',
                                Path(source).read_text()))
    headers = re.findall(r'dbw BANK\((\w+)\), \1',
                         Path("data/pikachu/raichu_pic_headers.asm").read_text())
    assert len(headers) == 62
    game.hook_register(*symbols["CopyVideoData"], copy_video, None)
    try:
        put("wStarterLocation", 1)
        put("wStarterIndex", 0)
        mem[addr("wPartySpecies")] = 0x55
        put("wSpriteFlipped", 0)
        for index, label in enumerate(headers, 1):
            # Load through the same command used by the animation interpreter.
            run("ClearPikaPicUsedGFXBuffer")
            mem[0xdff8] = index
            ptr = addr("wPikaPicAnimPointer")
            mem[ptr:ptr + 2] = [0xf8, 0xdf]
            run("PikaPicAnimCommand_loadgfx")
            assert mem[addr("wPikaPicUsedGFXCount")] > 0, label
            reference = Image.open(files[label] + ".png").convert("L")
            image = Image.new("L", reference.size)
            if reference.size == (40, 40) and label.endswith("Pic"):
                # Compressed sprites use the game's column-major tilemap.
                put("wPikaPicPikaDrawStartX", 0)
                put("wPikaPicPikaDrawStartY", 0)
                put("wCurPikaPicAnimObjectXOffset", 0)
                put("wCurPikaPicAnimObjectYOffset", 0)
                put("wCurPikaPicAnimObjectVTileOffset", 0x80)
                run("LoadCurPikaPicObjectTilemap", 1)
                for y in range(5):
                    for x in range(5):
                        idx = mem[addr("wTileMap") + y * 20 + x]
                        image.paste(tile(idx), (x * 8, y * 8))
            else:
                # Uncompressed fragments are stored in raster tile order.
                for i in range(reference.width * reference.height // 64):
                    image.paste(tile(0x80 + i), (i % (reference.width // 8) * 8,
                                                i // (reference.width // 8) * 8))
            assert image.tobytes() == reference.tobytes(), label
        print(f"{len(headers)} compiled graphics matched source PNGs after loading")
    finally:
        game.stop(save=False)


if __name__ == "__main__":
    main()
