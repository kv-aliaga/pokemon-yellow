#!/usr/bin/env python3
"""Check the compiled TM/HM and tutor compatibility against every proposal row."""
import argparse
import re
from pathlib import Path
from pyboy import PyBoy
from check_learnset_proposal import proposal, source, read, move_ids


def moves_in(section):
    return set(re.findall(r"\(`(\w+)`\)", section))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    parser.add_argument("symbols", type=Path)
    args = parser.parse_args()
    symbols = {}
    for line in args.symbols.read_text().splitlines():
        m = re.match(r"([\da-fA-F]+):([\da-fA-F]+) (\w+)$", line)
        if m:
            symbols[m[3]] = (int(m[1], 16), int(m[2], 16))
    def addr(name):
        return symbols[name][1]

    game = PyBoy(str(args.rom), window="null", sound_emulated=False)
    game.tick(1, False)
    mem, regs = game.memory, game.register_file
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

    text = read("docs/features/move-expansion/learnset-proposal.md")
    catalog = text.split("## 3.")[1].split("## 4.")[0]
    tm_moves = set(re.findall(r"^\| TM\d+ \| .*?\(`(\w+)`\)", catalog, re.M))
    tm_moves.update(re.findall(r"^\s*add_hm (\w+)", read("constants/item_constants.asm"), re.M))
    tutor_moves = set(re.findall(r"^\| TUT\d+ \| .*?\(`(\w+)`\)", text, re.M))
    assert len(tm_moves) == 72 and len(tutor_moves) == 16
    dex, mapping, _, _ = source()
    ptrs = re.findall(r"^\s*dw (\w+)EvosMoves", read("data/pokemon/evos_moves.asm")
                      .split("EvosMovesPointerTable:")[1].split("assert_table_length")[0], re.M)
    cases = []
    for n, (name, _, body) in proposal().items():
        cases.append((name, ptrs.index(mapping[dex[n-1]]) + 1,
                      moves_in(body.split("##### TM")[1].split("##### Tutor")[0]),
                      moves_in(body.split("##### Tutor")[1].split("#####")[0])))
    ghost = text.split("##### Variante de encontro — Ghost Marowak")[1].split("#### #106")[0]
    cases.append(("Ghost Marowak", ptrs.index("GhostMarowak") + 1,
                  moves_in(ghost.split("###### TM")[1].split("###### Tutor")[0]),
                  moves_in(ghost.split("###### Tutor")[1].split("O encontro")[0])))
    ids = move_ids()
    checks = 0
    for name, species, tms, tutors in cases:
        mem[addr("wCurPartySpecies")] = species
        for move in sorted(tm_moves):
            mem[addr("wMoveNum")] = ids[move]
            call("CanLearnTM")
            assert bool(regs.C) == (move in tms), (name, move, "TM")
            checks += 1
        mem[addr("wRelearnerSpecies")] = species
        mem[addr("wRelearnerPartyIndex")] = 0
        mem[addr("wPartyMon1Moves"):addr("wPartyMon1Moves")+4] = [0]*4
        mem[addr("wRelearnerCount")] = 0
        call("BuildMoveTutorCandidates")
        count = mem[addr("wRelearnerCount")]
        got = set(mem[addr("wRelearnerCandidates"):addr("wRelearnerCandidates")+count]) if count else set()
        assert got == {ids[m] for m in tutors}, (name, "tutor", got, tutors)
        checks += len(tutor_moves)
    game.stop(save=False)
    print(f"{checks} compiled TM/HM and tutor compatibility decisions passed for 154 forms")


if __name__ == "__main__":
    main()
