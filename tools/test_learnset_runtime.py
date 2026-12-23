#!/usr/bin/env python3
"""Exercise the compiled Yellow reminder against the proposal using PyBoy."""
import argparse
import re
from pathlib import Path
from pyboy import PyBoy
from check_learnset_proposal import proposal, source, read


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    parser.add_argument("symbols", type=Path)
    parser.add_argument("--allow-legacy-tutors", action="store_true")
    args = parser.parse_args()
    symbols = {}
    for line in args.symbols.read_text().splitlines():
        m = re.match(r"([\da-fA-F]+):([\da-fA-F]+) (\w+)$", line)
        if m:
            symbols[m[3]] = (int(m[1], 16), int(m[2], 16))
    rom = args.rom.read_bytes()
    move_ids = {}
    value = 0
    for line in read("constants/move_constants.asm").splitlines():
        reset = re.match(r"\s*const_def(?: \$([0-9a-fA-F]+))?", line)
        const = re.match(r"\s*const (\w+)", line)
        if reset:
            value = int(reset[1], 16) if reset[1] else 0
        elif const:
            move_ids[const[1]] = value
            value += 1
        elif re.match(r"\s*const_skip", line):
            value += 1
    dex, mapping, _, _ = source()
    ptrs = re.findall(r"^\s*dw (\w+)EvosMoves", read("data/pokemon/evos_moves.asm")
                      .split("EvosMovesPointerTable:")[1].split("assert_table_length")[0], re.M)
    game = PyBoy(str(args.rom), window="null", sound_emulated=False)
    game.tick(1, False)
    mem, regs = game.memory, game.register_file
    mem[0xff50] = 1
    mem[0xffff] = 0
    mem[0xc000:0xc002] = [0x18, 0xfe]

    def addr(label):
        return symbols[label][1]

    def call(label):
        bank, pc = symbols[label]
        mem[0x2000] = bank or 1
        mem[addr("hLoadedROMBank")] = bank or 1
        mem[0xdff0:0xdff2] = [0, 0xc0]
        regs.A, regs.F, regs.SP, regs.PC = 0, 0, 0xdff0, pc
        for _ in range(12):
            game.tick(1, False)
            if regs.PC == 0xc000:
                return
        raise AssertionError((label, hex(regs.PC)))

    entries = proposal()
    ghost = read("docs/features/move-expansion/learnset-proposal.md").split("##### Variante de encontro — Ghost Marowak")[1].split("#### #106")[0]
    ghost_levels = [(int(a), b) for a, b in re.findall(r"^\| (\d+) \| .*?\(`([A-Z0-9_]+)`\)", ghost.split("###### Level up")[1].split("###### TM")[0], re.M)]
    cases = [(name, levels, ptrs.index(mapping[dex[n-1]]) + 1)
             for n, (name, levels, _) in entries.items()]
    cases.append(("Ghost Marowak", ghost_levels, ptrs.index("GhostMarowak") + 1))
    checks = 0
    for name, levels, species in cases:
        for level in (1, 30, 100):
            mem[addr("wPartyCount")] = 1
            mem[addr("wPartySpecies")] = species
            mem[addr("wRelearnerPartyIndex")] = 0
            mem[addr("wPartyMon1Level")] = level
            known = [move_ids[levels[0][1]], 0, 0, 0] if level == 30 else [0] * 4
            mem[addr("wPartyMon1Moves"):addr("wPartyMon1Moves")+4] = known
            call("RelearnerBuildCandidates")
            count = mem[addr("wRelearnerCount")]
            got = list(mem[addr("wRelearnerCandidates"):addr("wRelearnerCandidates")+count]) if count else []
            expected = [move_ids[move] for lv, move in levels if lv <= level and move_ids[move] not in known]
            # The reminder must offer exactly the eligible level moves.
            assert (got[:len(expected)] if args.allow_legacy_tutors else got) == expected, (name, level, got, expected)
            # Wild encounter move construction starts with the header moves.
            initial = [move_ids[m] for lv, m in levels if lv == 1]
            mem[0xc100:0xc104] = (initial + [0] * 4)[:4]
            mem[addr("wPredefDE"):addr("wPredefDE")+2] = [0xc1, 0x00]
            mem[addr("wCurPartySpecies")] = species
            mem[addr("wCurEnemyLevel")] = level
            mem[addr("wLearningMovesFromDayCare")] = 0
            call("WriteMonMoves")
            generated = list(mem[0xc100:0xc104])
            learned = [move_ids[m] for lv, m in levels if lv <= level]
            expected_slots = (learned[-4:] + [0] * 4)[:4]
            assert generated == expected_slots, (name, level, generated, expected_slots)
            checks += 1
    game.stop(save=False)
    print(f"{checks} compiled reminder and encounter cases passed for 154 forms")


if __name__ == "__main__":
    main()
