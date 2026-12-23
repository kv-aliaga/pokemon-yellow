#!/usr/bin/env python3
"""Exercise the compiled expanded-TM save extension and shop prices in PyBoy."""
import argparse
from pathlib import Path
import re
from pyboy import PyBoy
from check_learnset_proposal import read


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    parser.add_argument("symbols", type=Path)
    parser.add_argument("save", type=Path)
    args = parser.parse_args()
    symbols = {}
    for line in args.symbols.read_text().splitlines():
        m = re.match(r"([\da-fA-F]+):([\da-fA-F]+) (\w+)$", line)
        if m:
            symbols[m[3]] = (int(m[1], 16), int(m[2], 16))
    game = PyBoy(str(args.rom), window="null", sound_emulated=False)
    game.tick(1, False)
    mem, regs = game.memory, game.register_file
    addr = lambda name: symbols[name][1]
    mem[0xff50] = 1
    mem[0xffff] = 0
    mem[0xc000:0xc002] = [0x18, 0xfe]

    def call(name):
        bank, pc = symbols[name]
        mem[0x2000] = bank or 1
        mem[addr("hLoadedROMBank")] = bank or 1
        mem[0xdff0:0xdff2] = [0, 0xc0]
        regs.A, regs.F, regs.SP, regs.PC = 0, 0, 0xdff0, pc
        for _ in range(12):
            game.tick(1, False)
            if regs.PC == 0xc000:
                return
        raise AssertionError((name, hex(regs.PC)))

    def select_sram():
        mem[0] = 0x0a
        mem[0x6000] = 1
        mem[0x4000] = 1

    save = args.save.read_bytes()
    assert len(save) == 32768
    select_sram()
    mem[0xa000:0xc000] = list(save[0x2000:0x4000])
    header = addr("sExpandedTMHeader")
    counts = addr("sExpandedTMCounts")
    working = addr("wExpandedTMCounts")
    mem[header] = 0  # old save has no extension signature
    mem[working:working+17] = [99]*17
    call("ExpandedTMLoad")
    assert list(mem[working:working+17]) == [0]*17
    values = [0, 1, 99, *range(3, 17)]
    mem[working:working+17] = values
    call("ExpandedTMSave")
    select_sram()
    assert list(mem[header:header+3]) == [0x54, 0x4d, sum(values) & 255]
    assert list(mem[counts:counts+17]) == values
    mem[working:working+17] = [0]*17
    call("ExpandedTMLoad")
    assert list(mem[working:working+17]) == values
    select_sram()
    mem[header+2] ^= 1
    call("ExpandedTMLoad")
    assert list(mem[working:working+17]) == [0]*17
    select_sram()
    mem[counts] = 100
    mem[header+2] = (sum(values) + 100) & 255
    call("ExpandedTMLoad")
    assert list(mem[working:working+17]) == [0]*17

    maps = {name: i for i, name in enumerate(re.findall(
        r"^\s*map_const (\w+),", read("constants/map_constants.asm"), re.M))}
    for shop, price in [("PEWTER_MART", 0x20), ("CERULEAN_MART", 0x30),
                        ("VERMILION_MART", 0x40), ("CELADON_MART_2F", 0x50),
                        ("INDIGO_PLATEAU_LOBBY", 0x60)]:
        mem[addr("wCurMap")] = maps[shop]
        mem[addr("wListMenuID")] = 2
        mem[addr("hHalveItemPrices")] = 0
        mem[addr("wCurItem")] = 0xc9
        call("GetSpecialTMPrice")
        assert regs.F & 0x10, shop
        assert list(mem[addr("hItemPrice"):addr("hItemPrice")+3]) == [0, price, 0], shop
    for i in range(17):
        mem[addr("wCurItem")] = 0x62 + i
        call("GetSpecialTMPrice")
        price = [0x20, 0x30, 0x40, 0x50][min(i//4, 3)]
        assert regs.F & 0x10
        assert list(mem[addr("hItemPrice"):addr("hItemPrice")+3]) == [0, price, 0], i
    game.stop(save=False)
    print("TM migration, checksum, range validation, save/reload and 22 shop prices passed")


if __name__ == "__main__":
    main()
