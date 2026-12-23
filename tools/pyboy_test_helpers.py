"""Shared setup for tests that execute routines in a compiled Yellow ROM."""

import re

from pyboy import PyBoy


def read_symbols(path):
    symbols = {}
    for line in path.read_text().splitlines():
        match = re.match(r"([\da-fA-F]+):([\da-fA-F]+) ([\w.]+)$", line)
        if match:
            symbols[match[3]] = (int(match[1], 16), int(match[2], 16))
    return symbols


def start_routine_test(rom):
    game = PyBoy(str(rom), window="null", sound_emulated=False)
    game.tick(1, False)
    memory = game.memory
    memory[0xff50] = 1
    memory[0xffff] = 0
    memory[0xc000:0xc002] = [0x18, 0xfe]
    return game, memory, game.register_file


def run_routine(game, symbols, name, frames=12):
    memory, registers = game.memory, game.register_file
    bank, address = symbols[name]
    memory[0x2000] = bank or 1
    memory[symbols["hLoadedROMBank"][1]] = bank or 1
    memory[0xdff0:0xdff2] = [0, 0xc0]
    registers.A, registers.F, registers.SP, registers.PC = 0, 0, 0xdff0, address
    for _ in range(frames):
        game.tick(1, False)
        if registers.PC == 0xc000:
            return
    raise AssertionError((name, hex(registers.PC)))


def tutor_names_and_moves(rom, symbols):
    from check_learnset_proposal import move_ids, read

    bank, offset = symbols["MoveNames"]
    names = rom[bank * 0x4000 + offset - 0x4000:].split(b"\x50")
    moves = re.findall(r"^\| TUT\d+ \| .*?\(\x60(\w+)\x60\)",
                       read("docs/features/move-expansion/learnset-proposal.md"), re.M)
    assert len(moves) == 16
    return names, moves, move_ids()
