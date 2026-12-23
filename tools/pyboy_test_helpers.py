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
