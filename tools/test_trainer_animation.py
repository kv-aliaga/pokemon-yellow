"""Exercise Yellow's send-out and animation dispatch in PyBoy.

Use the ROM and symbols from the same build. The dispatch probe observes the six effect entry points and lets each
effect return normally. The send-out probe runs a wild battle from an
in-memory save copy with Pidgeot's species selected.
"""
import argparse
import io
from pathlib import Path

from pyboy import PyBoy

from test_type_effectiveness import symbols_from


EFFECTS = (
    "ShakeScreenVertically",
    "ShakeScreenHorizontallyHeavy",
    "ShakeScreenHorizontallySlow",
    "BlinkEnemyMonSprite",
    "ShakeScreenHorizontallyLight",
    "ShakeScreenHorizontallySlow2",
)


def test_dispatch(rom, sym, save):
    symbols = symbols_from(sym)
    boy = PyBoy(str(rom), ram_file=io.BytesIO(save.read_bytes()),
                window="null", sound_emulated=False)
    boy.set_emulation_speed(0)
    memory, registers = boy.memory, boy.register_file
    reached, returned = [], []

    def on_return(_):
        returned.append(True)
        memory[0xdff0:0xdff2] = [0x18, 0xfe]
        registers.PC = 0xdff0

    def effect(name):
        def observe(_):
            reached.append(name)
            # Observe the actual effect without interrupting its execution.
        return observe

    try:
        boy.tick(180, render=False)
        boy.hook_register(0, 0x100, on_return, None)
        for name in EFFECTS:
            boy.hook_register(*symbols[name], effect(name), None)
        for value in range(256):
            reached.clear()
            returned.clear()
            memory[symbols["wAnimationType"][1]] = value
            memory[0xffff] = 1
            memory[0xff0f] = 0
            bank, pc = symbols["PlayApplyingAttackAnimation"]
            memory[0x2000] = bank
            memory[symbols["hLoadedROMBank"][1]] = bank
            registers.SP = 0xdfec
            memory[0xdfec:0xdfee] = [0x00, 0x01]
            # Enable VBlank interrupts before the effect's DelayFrame calls.
            memory[0xdfe0:0xdfe5] = [0xfb, 0xc3, pc & 255, pc >> 8, 0]
            registers.PC = 0xdfe0
            for _ in range(180):
                boy.tick(render=False)
                if returned:
                    break
            assert returned, f"Animation type {value:#x} did not return PC={registers.PC:04x} SP={registers.SP:04x} IE={memory[0xffff]:02x} IF={memory[0xff0f]:02x} reached={reached}"
            expected = [EFFECTS[value - 1]] if 1 <= value <= 6 else []
            assert reached == expected, (hex(value), reached, expected)
            if 1 <= value <= 6:
                print(f"PASS dispatch {value:#04x}: {reached[0]} completed")
        print("PASS all 250 out-of-range types returned without dispatch")
    finally:
        boy.stop(save=False)


def test_sendout(rom, sym, save):
    symbols = symbols_from(sym)
    boy = PyBoy(str(rom), ram_file=io.BytesIO(save.read_bytes()),
                window="null", sound_emulated=False)
    boy.set_emulation_speed(0)
    memory, registers = boy.memory, boy.register_file
    started, sendout, poof, menu = [], [], [], []

    def address(name):
        return symbols[name][1]

    def write(name, value):
        memory[address(name)] = value

    def start(_):
        if started:
            return
        started.append(True)
        # Select Pidgeot's species in the disposable party copy. The root
        # save currently leads with the starter Pikachu.
        write("wPartyMon1Species", 0x97)
        write("wPartySpecies", 0x97)
        write("wCurOpponent", 0x15)
        write("wCurEnemyLevel", 30)
        bank, pc = symbols["InitBattle"]
        memory[0x2000] = bank
        write("hLoadedROMBank", bank)
        registers.SP = (registers.SP - 2) & 65535
        memory[registers.SP] = 0xfe
        memory[registers.SP + 1] = 0xca
        memory[0xcafe:0xcb01] = [0xc3, 0xfe, 0xca]
        registers.PC = pc

    def enter_sendout(_):
        sendout.append(True)

    def seed_stale_type(_):
        # The non-starter branch has been selected. Model stale
        # wNPCMovementDirections immediately before the send-out setup.
        write("wAnimationType", 0x40)

    def animation(_):
        # POOF_ANIM is the non-starter send-out's call to PlayMoveAnimation.
        if sendout and not poof and registers.A == 0xc3:  # POOF_ANIM
            poof.append(memory[address("wAnimationType")])

    def command_menu(_):
        menu.append(True)

    try:
        boy.hook_register(*symbols["OverworldLoopLessDelay"], start, None)
        boy.hook_register(*symbols["SendOutMon"], enter_sendout, None)
        # Locate the conditional branch to the starter-only path. Seeding
        # here makes the non-starter initialization observable even if prior
        # setup routines happen to reuse the same WRAM.
        bank, start = symbols["SendOutMon"]
        _, end = symbols["SendOutMon.starterPikachu"]
        data = rom.read_bytes()
        offset = bank * 0x4000 + start - 0x4000
        code = data[offset:offset + end - start]
        branches = [i for i in range(len(code) - 1)
                    if code[i] == 0x38 and start + i + 2 + int.from_bytes(
                        code[i + 1:i + 2], "little", signed=True) == end]
        assert len(branches) == 1, "Cannot locate send-out branch"
        boy.hook_register(bank, start + branches[0], seed_stale_type, None)
        boy.hook_register(*symbols["PlayMoveAnimation"], animation, None)
        boy.hook_register(*symbols["DisplayBattleMenu"], command_menu, None)
        boy.tick(700, render=False)
        for _ in range(160):
            if menu:
                break
            boy.button("a", 3)
            boy.tick(60, render=False)
        assert started and sendout and poof == [0] and menu, (started, sendout, poof, menu)
        print("PASS non-starter send-out clears stale animation type and reaches menu")
    finally:
        boy.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rom", type=Path, default=Path("pokeyellow.gbc"))
    parser.add_argument("--sym", type=Path, default=Path("pokeyellow.sym"))
    parser.add_argument("--save", type=Path, default=Path("pokeyellow.sav"))
    args = parser.parse_args()
    test_dispatch(args.rom, args.sym, args.save)
    test_sendout(args.rom, args.sym, args.save)
