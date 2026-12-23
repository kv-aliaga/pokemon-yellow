#!/usr/bin/env python3
"""Check tutor move-name buffers and feedback selection in a compiled ROM."""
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
        b, pc = symbols[label]
        mem[0x2000] = b
        mem[addr("hLoadedROMBank")] = b
        mem[0xdff0:0xdff2] = [0, 0xc0]
        regs.A, regs.F, regs.SP, regs.PC = 0, 0, 0xdff0, pc
        for _ in range(20):
            game.tick(1, False)
            if regs.PC == 0xc000:
                return
        raise AssertionError((label, hex(regs.PC)))
    ids = move_ids()
    moves = re.findall(r"^\| TUT\d+ \| .*?\(`(\w+)`\)", read("docs/features/move-expansion/learnset-proposal.md"), re.M)
    assert len(moves) == 48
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
    print("48 tutor move names and distinct tutor/reminder success messages passed")


if __name__ == "__main__":
    main()
