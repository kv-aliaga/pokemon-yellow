#!/usr/bin/env python3
"""Verify the real text interpreter writes each tutor move before waiting."""
import argparse
from pathlib import Path
import re
from pyboy import PyBoy
from check_learnset_proposal import move_ids, read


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
    rom = args.rom.read_bytes()
    bank, offset = symbols["MoveNames"]
    names = rom[bank*0x4000+offset-0x4000:].split(b"\x50")
    game = PyBoy(str(args.rom), window="null", sound_emulated=False)
    game.tick(1, False)
    mem, regs = game.memory, game.register_file
    mem[0xff50] = 1
    mem[0xffff] = 0
    mem[0xc000:0xc002] = [0x18, 0xfe]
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
    ids = move_ids()
    moves = re.findall(r"^\| TUT\d+ \| .*?\(`(\w+)`\)", read("docs/features/move-expansion/learnset-proposal.md"), re.M)
    assert len(moves) == 16
    for move in moves:
        snapshots.clear()
        mem[addr("wRelearnerTutorMove")] = ids[move]
        bank, pc = symbols["MoveTutor"]
        mem[0x2000] = bank
        mem[addr("hLoadedROMBank")] = bank
        mem[0xdff0:0xdff2] = [0, 0xc0]
        regs.A, regs.F, regs.SP, regs.PC = 0, 0, 0xdff0, pc
        for _ in range(30):
            game.tick(1, False)
            if regs.PC == 0xc000:
                break
        else:
            raise AssertionError(("dialogue stalled", move, hex(regs.PC)))
        expected = names[ids[move]-1] + b"\xe8"  # period
        assert len(snapshots) == 1, (move, "missing display pause", len(snapshots))
        assert snapshots[0].startswith(expected), (move, snapshots[0], expected)
    game.stop(save=False)
    print("16 tutor names written to the tilemap before the display pause")


if __name__ == "__main__":
    main()
