#!/usr/bin/env python3
"""Check tutor move-name buffers and feedback selection in a compiled ROM."""
import argparse
from pathlib import Path
from pyboy_test_helpers import read_symbols, start_routine_test, run_routine, tutor_names_and_moves


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    parser.add_argument("symbols", type=Path)
    args = parser.parse_args()
    symbols = read_symbols(args.symbols)
    addr = lambda name: symbols[name][1]
    rom = args.rom.read_bytes()
    names, moves, ids = tutor_names_and_moves(rom, symbols)
    game, mem, regs = start_routine_test(args.rom)
    seen = []
    def ret(_):
        sp = regs.SP
        regs.PC = mem[sp] | (mem[sp+1] << 8)
        regs.SP = (sp+2) & 0xffff
    def print_text(_):
        hl = regs.HL
        seen.append(hl)
        if hl == addr("SafariZoneMoveRelearner.TutorIntroText"):
            buf = addr("wStringBuffer")
            actual = bytes(mem[buf:buf+len(expected)+1])
            assert actual == expected + b"\x50", (move, actual, expected)
            # The text command reads the stable string buffer.
            b, p = symbols["SafariZoneMoveRelearner.TutorIntroText"]
            data = rom[b*0x4000+p-0x4000:b*0x4000+p-0x4000+80]
            assert bytes([1, buf & 255, buf >> 8]) in data
        ret(None)
    def decline(_):
        mem[addr("wCurrentMenuItem")] = 1
        ret(None)
    game.hook_register(*symbols["PrintText"], print_text, None)
    game.hook_register(*symbols["SaveScreenTilesToBuffer2"], ret, None)
    game.hook_register(*symbols["YesNoChoice"], decline, None)
    game.hook_register(*symbols["SafariZoneMoveRelearner.RestorePartyScreen"], ret, None)
    def stop(_):
        regs.PC = 0xc000
    game.hook_register(*symbols["SafariZoneMoveRelearner.partyMenu"], stop, None)
    def run(label):
        run_routine(game, symbols, label, 20)
    for move in moves:
        expected = names[ids[move]-1]
        seen.clear()
        mem[addr("wRelearnerTutorMove")] = ids[move]
        run("MoveTutor")
        assert seen[0] == addr("SafariZoneMoveRelearner.TutorIntroText")
    for tutor, feedback in [(1, "TutorLearnedText"), (0, "LearnedText")]:
        seen.clear()
        mem[addr("wRelearnerTutorMove")] = tutor
        run("SafariZoneMoveRelearner.learned")
        assert seen == [addr("SafariZoneMoveRelearner." + feedback)]
    game.stop(save=False)
    print("16 tutor move names and distinct tutor/reminder success messages passed")


if __name__ == "__main__":
    main()
