#!/usr/bin/env python3
"""Probe the linked battle level comparison in PyBoy with controlled party data.

The trace records each HP address examined by the conscious-Pokémon search.
The ROM and save are never modified. Full opening gameplay is tested separately.
"""
import argparse
import hashlib
from pathlib import Path

from pyboy import PyBoy
from test_counter_state import read_symbols


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rom", type=Path, default=Path("pokeyellow.gbc"))
    parser.add_argument("--sym", type=Path, default=Path("pokeyellow.sym"))
    parser.add_argument("--case", choices=("empty", "all"), default="all")
    args = parser.parse_args()
    symbols = read_symbols(args.sym)
    boy = PyBoy(str(args.rom), window="null", sound_emulated=False)
    boy.set_emulation_speed(0)
    memory, registers = boy.memory, boy.register_file
    address = lambda name: symbols[name][1]
    reads = []

    def trace_hp(_):
        reads.append(registers.HL)

    def park(_):
        memory[0xffff] = 0
        memory[0xff0f] = 0
        registers.PC = 0xcafe

    boy.hook_register(*symbols["GetBattleTransitionID_CompareLevels.faintedLoop"], trace_hp, None)
    boy.hook_register(0, 0x100, park, None)
    try:
        memory[0xcafe:0xcb01] = [0xc3, 0xfe, 0xca]
        for _ in range(180):
            boy.tick(1, False)
            if registers.PC == 0xcafe:
                break
        assert registers.PC == 0xcafe, "failed to park CPU at boot entry"

        def run(count, hp, enemy_level, levels, flags=0, rival=None):
            reads.clear()
            memory[address("wPartyCount")] = count
            first = address("wPartyMon1HP")
            for i in range(6):
                memory[first + 44*i:first + 44*i + 2] = [0, 0]
                memory[first + 44*i + 32] = levels[i] if i < len(levels) else 1
            for i, value in enumerate(hp):
                memory[first + 44*i:first + 44*i + 2] = [value >> 8, value & 255]
            # A nonzero byte past the party makes an unbounded scan terminate.
            memory[first + 44*11] = 0x80
            if rival is not None:
                start = address("wRivalName")
                memory[start:start + len(rival)] = list(rival)
            memory[address("wCurEnemyLevel")] = enemy_level
            memory[address("wBattleTransitionSpiralDirection")] = 0xff
            bank, pc = symbols["GetBattleTransitionID_CompareLevels"]
            memory[0x2000] = bank
            memory[address("hLoadedROMBank")] = bank
            registers.SP = 0xcfe0
            memory[0xcfe0:0xcfe2] = [0x00, 0x01]
            registers.B = 0xa5
            registers.C = flags
            registers.PC = pc
            for _ in range(30):
                boy.tick(1, False)
                if registers.PC == 0xcafe:
                    break
            assert registers.PC == 0xcafe, hex(registers.PC)
            assert registers.B == 0xa5, "comparison clobbered the high table-index byte"
            return registers.C, memory[address("wBattleTransitionSpiralDirection")], list(reads)

        print("ROM SHA256", hashlib.sha256(args.rom.read_bytes()).hexdigest(), flush=True)
        result = run(0, [], 5, [], flags=0x05)
        print("empty: flags, direction, HP reads", result, flush=True)
        assert result == (0x05, 1, []), "empty party must not read HP"
        if args.case == "empty":
            return
        for rival in (bytes([0x80, 0x50]), bytes([0x81]*10 + [0x50])):
            assert run(0, [], 5, [], flags=0x05, rival=rival) == (0x05, 1, [])
        print("empty: independent of rival-name bytes")
        result = run(2, [0, 10], 13, [1, 10], flags=0x05)
        print("first conscious second, stronger enemy:", result, flush=True)
        assert result == (0x07, 0, [address("wPartyMon1HP"), address("wPartyMon1HP") + 44])
        result = run(1, [10], 12, [10], flags=0x03)
        print("weaker enemy:", result, flush=True)
        assert result == (0x01, 1, [address("wPartyMon1HP")])
        result = run(2, [0, 0, 10], 5, [1, 1, 10], flags=0x07)
        print("two fainted with stale healthy third:", result, flush=True)
        assert result == (0x05, 1, [address("wPartyMon1HP") + 44*i for i in range(2)])
        result = run(6, [0]*6, 5, [1]*6, flags=0x07)
        print("all fainted:", result, flush=True)
        assert result == (0x05, 1, [address("wPartyMon1HP") + 44*i for i in range(6)])
        assert run(7, [0]*6, 5, [1]*6, flags=0x07) == result
        print("invalid party count is capped at six")
    finally:
        boy.stop(save=False)


if __name__ == "__main__":
    main()
