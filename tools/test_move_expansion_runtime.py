#!/usr/bin/env python3
"""Exercise ROM routines in PyBoy. Requires pyboy and matching ROM/symbols."""
import argparse
import csv
import re
from pathlib import Path
from pyboy import PyBoy

ROOT = Path(__file__).resolve().parents[1]


def read_symbols(path):
    result = {}
    for line in path.read_text().splitlines():
        match = re.match(r"([\da-fA-F]+):([\da-fA-F]+) (\w+)$", line)
        if match:
            result[match[3]] = (int(match[1], 16), int(match[2], 16))
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    parser.add_argument("symbols", type=Path)
    args = parser.parse_args()
    symbols = read_symbols(args.symbols)
    rows = list(csv.DictReader((ROOT/"docs/features/move-expansion/moves-reviewed.csv").open()))
    game = PyBoy(str(args.rom), window="null", sound_emulated=False)
    game.tick(1, False)
    game.memory[0xffff] = 0
    game.memory[0xc000:0xc002] = [0x18, 0xfe]  # stop in a WRAM loop after return
    regs = game.register_file

    def call(label, a=0):
        bank, address = symbols[label]
        selected = bank or 1
        game.memory[0x2000] = selected
        game.memory[symbols["hLoadedROMBank"][1]] = selected
        game.memory[0xdff0:0xdff2] = [0x00, 0xc0]
        regs.A, regs.F, regs.SP, regs.PC = a, 0, 0xdff0, address
        game.tick(1, False)
        assert regs.PC == 0xc000, (label, hex(regs.PC))
        return regs.A

    def decode(raw):
        chars = []
        for byte in raw:
            if byte == 0x50:
                return "".join(chars)
            if 0x80 <= byte <= 0x99:
                chars.append(chr(byte - 0x80 + ord("A")))
            elif byte == 0x7f:
                chars.append(" ")
            else:
                raise AssertionError(f"Unexpected character {byte:02x}")
        raise AssertionError("Missing terminator")

    names = re.findall(r'^\s*li "([^"]+)"', (ROOT/"data/moves/names.asm").read_text(), re.M)
    for row in rows:
        move_id = int(row["id"])
        priority = int(row["priority"])
        actual = call("GetMovePriority", move_id)
        assert actual == (7 if priority == 1 else 0 if priority == -6 else 6), row
        game.memory[symbols["wNamedObjectIndex"][1]] = move_id
        call("GetMoveName")
        start = symbols["wNameBuffer"][1]
        assert decode(game.memory[start:start+20]) == names[move_id-1], row
    game.stop(save=False)
    print(f"PyBoy: {len(rows)} move names and priorities verified")


if __name__ == "__main__":
    main()
