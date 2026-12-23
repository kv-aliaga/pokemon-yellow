#!/usr/bin/env python3
"""Headless checks for the Special Stone text and follower fixes."""
import argparse
from pathlib import Path
from pyboy_test_helpers import read_symbols, start_routine_test, run_routine


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    parser.add_argument("symbols", type=Path)
    args = parser.parse_args()
    symbols = read_symbols(args.symbols)
    addr = lambda name: symbols[name][1]
    game, mem, regs = start_routine_test(args.rom)
    snapshots, sounds, cries = [], [], []

    def put(name, value):
        mem[addr(name)] = value

    def ret(_):
        sp = regs.SP
        regs.PC = mem[sp] | mem[sp + 1] << 8
        regs.SP = (sp + 2) & 0xffff

    def stop(_):
        regs.PC = 0xc000

    def capture_scroll(_):
        tile = addr("wTileMap")
        snapshots.append(bytes(mem[tile:tile + 360]))
        ret(None)

    def capture_sound(_):
        sounds.append(regs.A)
        ret(None)

    def capture_pikachu(_):
        cries.append(("voice", regs.E))
        ret(None)

    def capture_species(_):
        cries.append(("species", regs.A))
        ret(None)

    def give_item(_):
        regs.F |= 0x10
        ret(None)

    def run(name):
        run_routine(game, symbols, name, 120)

    def run_with_a(name, value):
        bank, pc = symbols[name]
        mem[0x2000] = bank or 1
        mem[addr("hLoadedROMBank")] = bank or 1
        mem[0xdff0:0xdff2] = [0, 0xc0]
        regs.A, regs.F, regs.SP, regs.PC = value, 0, 0xdff0, pc
        for _ in range(120):
            game.tick(1, False)
            if regs.PC == 0xc000:
                return
        raise AssertionError(name)

    def event(number, enabled):
        ptr, mask = addr("wEventFlags") + number // 8, 1 << (number % 8)
        mem[ptr] = (mem[ptr] | mask) if enabled else (mem[ptr] & ~mask)

    for name in ("SaveScreenTilesToBuffer2", "DisplayTextBoxID", "UpdateSprites",
                 "Delay3", "DelayFrame", "PrintLetterDelay", "WaitForSoundToFinish"):
        game.hook_register(*symbols[name], ret, None)
    game.hook_register(*symbols["PlayPikachuSoundClip"], capture_pikachu, None)
    game.hook_register(*symbols["PlayCry"], capture_species, None)
    game.hook_register(*symbols["ManualTextScroll"], capture_scroll, None)
    game.hook_register(*symbols["YesNoChoice"], stop, None)
    game.hook_register(*symbols["PlaySound"], capture_sound, None)
    game.hook_register(*symbols["GiveItem"], give_item, None)
    try:
        put("wWhichPokemon", 0)
        nick = addr("wPartyMon1Nick")
        mem[nick:nick + 11] = list(range(0x80, 0x8a)) + [0x50]
        run("ConfirmSpecialStone")
        tile = addr("wTileMap")
        final = bytes(mem[tile:tile + 360])
        assert any(bytes(range(0x80, 0x8a)) in frame for frame in snapshots + [final])
        print("Ten-character nickname rendered in confirmation")

        put("wStarterLocation", 1)
        put("wStarterIndex", 0)
        mem[addr("wPartySpecies")] = 0x55
        put("hVRAMSlot", 0)
        run("ReadSpriteSheetData")
        assert (regs.D << 8 | regs.E) == addr("RaichuOverworldSprite")
        assert regs.B == symbols["RaichuOverworldSprite"][0] and regs.C == 12
        put("hVRAMSlot", 1)
        run("ReadSpriteSheetData")
        assert (regs.D << 8 | regs.E) != addr("RaichuOverworldSprite")
        print("Follower sprite pointer and bank switch to Raichu")

        mem[addr("wPartySpecies")] = 0x54
        put("wWhichPokemon", 0)
        cries.clear()
        run_with_a("PlayEvolutionCry", 0x54)
        assert cries == [("voice", 0)]
        cries.clear()
        run_with_a("PlayEvolutionCry", 0x55)
        assert cries == [("species", 0x55)]
        print("Evolution uses Pikachu voice and Raichu species cry")

        run_with_a("GetPartyMonSpriteID", 0x55)
        assert regs.A == 0x0b * 4
        run_with_a("GetPartyMonSpriteID", 0x54)
        assert regs.A == 0x0a * 4
        print("Party icons distinguish Raichu from Pikachu")

        event(0x9fc, False)
        sounds.clear()
        run("IndigoPlateauGiveStone")
        assert sounds, "No item receipt sound"
        print("Item receipt sound command executed")

        game.hook_register(*symbols["RedsHouse1FMomHealScriptWithText"], stop, None)
        put("wStatusFlags4", 8)
        for won, evolved, label in (
            (True, False, "kavhsaoText"),
            (False, True, "evolutionText"),
            (True, True, "combinedText"),
        ):
            event(0x9fa, won)
            event(0x9fd, evolved)
            event(0x9fe, False)
            event(0x9ff, False)
            run("RedsHouse1FPrintMomText")
            assert regs.HL == addr("RedsHouse1FPrintMomText." + label)
        print("Mother selects victory, evolution and combined dialogue")
    finally:
        game.stop(save=False)


if __name__ == "__main__":
    main()
