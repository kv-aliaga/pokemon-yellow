#!/usr/bin/env python3
"""Verify the real text interpreter writes each tutor move before waiting."""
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
    snapshots = []
    def ret(_):
        sp = regs.SP
        regs.PC = mem[sp] | (mem[sp+1] << 8)
        regs.SP = (sp+2) & 0xffff
    def capture(_):
        tile = addr("wTileMap")
        snapshots.append(bytes(mem[tile+16*20+1:tile+17*20]))
    def stop(_):
        regs.PC = 0xc000
    # Leave PrintText, PlaceString and the text command processor running.
    for label in ("SaveScreenTilesToBuffer2", "DisplayTextBoxID", "UpdateSprites",
                  "Delay3", "PrintLetterDelay", "ManualTextScroll"):
        game.hook_register(*symbols[label], ret, None)
    game.hook_register(*symbols["TextCommand_WAIT_BUTTON"], capture, None)
    game.hook_register(*symbols["YesNoChoice"], stop, None)
    for move in moves:
        snapshots.clear()
        mem[addr("wRelearnerTutorMove")] = ids[move]
        run_routine(game, symbols, "MoveTutor", 30)
        expected = names[ids[move]-1] + b"\xe8"  # period
        assert len(snapshots) == 1, (move, "missing display pause", len(snapshots))
        assert snapshots[0].startswith(expected), (move, snapshots[0], expected)
    game.stop(save=False)
    print("16 tutor names written to the tilemap before the display pause")


if __name__ == "__main__":
    main()
