#!/usr/bin/env python3
"""Run Counter's damage-source regression probes in PyBoy.

These probes call the assembled battle routine with controlled WRAM. Full battle
flows are tested separately. The ROM and save are never modified.
"""
import argparse
import io
from pathlib import Path

from pyboy import PyBoy


def read_symbols(path):
    symbols = {}
    for line in path.read_text().splitlines():
        if not line or line.startswith(";") or ":" not in line.split()[0]:
            continue
        address, name = line.split(maxsplit=1)
        bank, offset = address.split(":")
        symbols[name.strip()] = int(bank, 16), int(offset, 16)
    return symbols


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rom", type=Path, default=Path("pokeyellow.gbc"))
    parser.add_argument("--sym", type=Path, default=Path("pokeyellow.sym"))
    parser.add_argument("--save", type=Path, default=Path("pokeyellow.sav"))
    args = parser.parse_args()
    symbols = read_symbols(args.sym)
    boy = PyBoy(str(args.rom), ram_file=io.BytesIO(args.save.read_bytes()),
                window="null", sound_emulated=False)
    boy.set_emulation_speed(0)

    def address(name):
        return symbols[name][1]

    def write(name, value):
        boy.memory[address(name)] = value

    def read(name):
        return boy.memory[address(name)]

    def write_word(name, value):
        boy.memory[address(name)] = value >> 8
        boy.memory[address(name) + 1] = value & 255

    def read_word(name):
        return (boy.memory[address(name)] << 8) | boy.memory[address(name) + 1]

    returned = []
    def on_return(_):
        returned.append(True)
        # Park the CPU in a two-byte WRAM loop until the next probe.
        boy.memory[0xdff0] = 0x18
        boy.memory[0xdff1] = 0xfe
        boy.register_file.PC = 0xdff0

    boy.hook_register(0, 0x100, on_return, None)

    def skip_accuracy_test(_):
        # This probe tests damage eligibility, independently of accuracy RNG.
        sp = boy.register_file.SP
        boy.register_file.PC = boy.memory[sp] | (boy.memory[sp + 1] << 8)
        boy.register_file.SP = sp + 2

    bank, pc = symbols["MoveHitTest"]
    boy.hook_register(bank, pc, skip_accuracy_test, None)

    def call(name):
        returned.clear()
        boy.memory[0xffff] = 0
        boy.memory[0xff0f] = 0
        bank, pc = symbols[name]
        boy.memory[0x2000] = bank
        boy.register_file.SP = 0xdfec
        boy.memory[0xdfec] = 0x00
        boy.memory[0xdfed] = 0x01
        boy.register_file.PC = pc
        for _ in range(30):
            boy.tick()
            if returned:
                return
        raise AssertionError(f"{name} did not return")

    try:
        # Counter must fail even when the shared damage and a cursor-selected
        # opposing move look eligible, if no eligible attack occurred this turn.
        for _ in range(180):
            boy.tick()
        write("hWhoseTurn", 0)
        write("wPlayerMoveNum", 0x44)
        write("wPlayerSelectedMove", 0x44)  # Counter
        write("wEnemySelectedMove", 0x21)   # Tackle
        write("wEnemyMovePower", 35)
        write("wEnemyMoveType", 0)          # Normal
        write_word("wDamage", 42)
        if "wCounterDamageSource" in symbols:
            write("wCounterDamageSource", 0)
        call("HandleCounterMove")
        assert read("wMoveMissed") != 0, "Counter reused stale shared damage"
        print("PASS: stale shared damage rejected")

        # Record actual target damage, then overwrite the shared scratch word
        # as a subsequent calculation might. Counter must use the saved value.
        for attacker, target, source in [(0, 1, "wPlayer"), (1, 0, "wEnemy")]:
            opposing = "wEnemy" if source == "wPlayer" else "wPlayer"
            boy.memory[address("hWhoseTurn")] = attacker
            write("wCounterDamageSource", 0)
            write(source + "MoveNum", 0x21)  # Tackle
            write(source + "MovePower", 35)
            write(source + "MoveType", 0)    # Normal
            write_word("wDamage", 42)
            call("RecordCounterDamage")
            assert read_word("wCounterDamage") == 42
            assert read("wCounterDamageSource") == attacker + 1
            boy.memory[address("hWhoseTurn")] = target
            write(opposing + "MoveNum", 0x44)
            write_word("wDamage", 9)
            call("HandleCounterMove")
            assert read("wMoveMissed") == 0
            assert read_word("wDamage") == 84
            print(f"PASS: {source} attack reflected from recorded damage")

        # A different user's damage must not be available to Counter.
        boy.memory[address("hWhoseTurn")] = 0
        write("wPlayerMoveNum", 0x44)
        write("wCounterDamageSource", 1)
        call("HandleCounterMove")
        assert read("wMoveMissed") != 0
        print("PASS: same-side damage rejected")

        for power, move_type, move, damage in [
            (0, 0, 0x21, 42),   # non-damaging move
            (35, 20, 0x21, 42), # non-counterable type
            (35, 0, 0x44, 42),  # Counter itself
            (35, 0, 0x21, 0),   # no damage
        ]:
            write("wCounterDamageSource", 0)
            write("wPlayerMoveNum", move)
            write("wPlayerMovePower", power)
            write("wPlayerMoveType", move_type)
            write_word("wDamage", damage)
            call("RecordCounterDamage")
            assert read("wCounterDamageSource") == 0
        print("PASS: ineligible attacks do not create a record")

        write_word("wCounterDamage", 0x9000)
        write("wCounterDamageSource", 2)
        write("wPlayerMoveNum", 0x44)
        call("HandleCounterMove")
        assert read_word("wDamage") == 0xffff
        print("PASS: reflected damage saturates at 65535")

        # The same source and damage rules apply in link battles. This
        # exercises the routines with link state set, without a serial peer.
        write("wLinkState", 4)  # LINK_STATE_BATTLING
        for attacker, source, defender in [(0, "wPlayer", "wEnemy"),
                                           (1, "wEnemy", "wPlayer")]:
            write("hWhoseTurn", attacker)
            write("wCounterDamageSource", 0)
            write(source + "MoveNum", 0x21)
            write(source + "MovePower", 35)
            write(source + "MoveType", 0)
            write_word("wDamage", 150)
            call("RecordCounterDamage")
            write("hWhoseTurn", 1 - attacker)
            write(defender + "MoveNum", 0x44)
            call("HandleCounterMove")
            assert read("wMoveMissed") == 0 and read_word("wDamage") == 300
        print("PASS: link-state routines reflect both sides")
    finally:
        boy.stop(save=False)


if __name__ == "__main__":
    main()
