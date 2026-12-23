#!/usr/bin/env python3
"""Exercise level-up move selection in the compiled ROM with the learn UI intercepted."""
import argparse
from pathlib import Path
import re
from pyboy import PyBoy
from check_learnset_proposal import proposal, source, read, move_ids


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    parser.add_argument("symbols", type=Path)
    args = parser.parse_args()
    symbols = {}
    for line in args.symbols.read_text().splitlines():
        m = re.match(r"([\da-fA-F]+):([\da-fA-F]+) ([\w.]+)$", line)
        if m:
            symbols[m[3]] = (int(m[1], 16), int(m[2], 16))
    addr = lambda name: symbols[name][1]
    game = PyBoy(str(args.rom), window="null", sound_emulated=False)
    game.tick(1, False)
    mem, regs = game.memory, game.register_file
    mem[0xff50] = 1
    mem[0xffff] = 0
    mem[0xc000:0xc002] = [0x18, 0xfe]
    offered = []
    def intercept(_):
        offered.append(mem[addr("wMoveNum")])
        sp = regs.SP
        regs.PC = mem[sp] | (mem[sp+1] << 8)
        regs.SP = (sp+2) & 0xffff
        regs.B = 0  # cancellation leaves the move set unchanged
    game.hook_register(*symbols["LearnMove"], intercept, None)
    def run(species, level):
        mem[addr("wPokedexNum")] = species
        mem[addr("wCurEnemyLevel")] = level
        mem[addr("wMonDataLocation")] = 0
        mem[addr("wWhichPokemon")] = 0
        bank, pc = symbols["LearnMoveFromLevelUp"]
        mem[0x2000] = bank
        mem[addr("hLoadedROMBank")] = bank
        mem[0xdff0:0xdff2] = [0, 0xc0]
        regs.A, regs.F, regs.SP, regs.PC = 0, 0, 0xdff0, pc
        offered.clear()
        for _ in range(12):
            game.tick(1, False)
            if regs.PC == 0xc000:
                return list(offered)
        raise AssertionError(("level-up stalled", hex(regs.PC)))
    ids = move_ids()
    dex, mapping, _, asm = source()
    ptrs = re.findall(r"^\s*dw (\w+)EvosMoves", asm.split("EvosMovesPointerTable:")[1].split("assert_table_length")[0], re.M)
    cases = [(name, rows, ptrs.index(mapping[dex[n-1]])+1)
             for n, (name, rows, _) in proposal().items()]
    ghost = read("docs/features/move-expansion/learnset-proposal.md").split("##### Variante de encontro — Ghost Marowak")[1].split("#### #106")[0]
    levels = [(int(a), b) for a, b in re.findall(r"^\| (\d+) \| .*?\(`([A-Z0-9_]+)`\)", ghost.split("###### Level up")[1].split("###### TM")[0], re.M)]
    cases.append(("Ghost Marowak", levels, ptrs.index("GhostMarowak")+1))
    checks = 0
    moves = addr("wPartyMon1Moves")
    for name, rows, species in cases:
        for level in sorted({lv for lv, _ in rows if lv > 1}):
            # Multiple moves at one level must each be offered.
            moves_at_level = [ids[m] for lv, m in rows if lv == level]
            move = moves_at_level[0]
            mem[moves:moves+4] = [0, 0, 0, 0]
            assert run(species, level) == moves_at_level, (name, level)
            mem[moves:moves+4] = [move, 0, 0, 0]
            assert run(species, level) == moves_at_level[1:], (name, level, "known")
            checks += 2
    game.stop(save=False)
    print(f"{checks} compiled level-up offers and already-known checks passed")


if __name__ == "__main__":
    main()
