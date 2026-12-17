"""Run the new-game Pikachu capture tutorial in a temporary PyBoy ROM."""
import argparse
from pathlib import Path
import shutil
import tempfile

from pyboy import PyBoy
from test_bag_storage import load_symbols


def test(rom, sym):
    symbols = load_symbols(sym)
    with tempfile.TemporaryDirectory() as directory:
        copy = Path(directory) / "test.gbc"
        shutil.copy(rom, copy)
        boy = PyBoy(str(copy), window="null", sound_emulated=False)
        uses = []
        crashed = []
        try:
            def value(name):
                return boy.memory[symbols[name][1]]

            def press(key, frames):
                boy.button(key, delay=8)
                boy.tick(frames, False)

            def ball_used(_):
                uses.append(value("wCurItem"))

            def rst38(_):
                if not crashed:
                    crashed.append(True)
                    boy.register_file.PC = 0x100

            boy.hook_register(*symbols["ItemUseBall"], ball_used, None)
            boy.hook_register(0, 0x38, rst38, None)
            boy.tick(1000, False)
            for index in range(1, 50):
                press("start" if index in (1, 17, 23) else "a", 240)

            def walk(key, steps):
                for _ in range(steps):
                    old_map = value("wCurMap")
                    press(key, 24)
                    if value("wCurMap") != old_map:
                        return

            for key, steps in (
                ("right", 2), ("up", 6), ("right", 3),
                ("down", 7), ("left", 5), ("down", 8),
                ("left", 2), ("down", 2), ("right", 8),
                ("down", 8), ("right", 4), ("up", 4),
                ("left", 5), ("up", 8),
            ):
                walk(key, steps)
            for _ in range(45):
                press("a", 180)
            assert not crashed, "CPU reached RST $38"
            assert 4 in uses, f"Expected tutorial Poké Ball, got {uses}"
            assert value("wCurMap") == 0x28, "Did not reach Oak's Lab"
        finally:
            boy.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("rom")
    parser.add_argument("sym")
    args = parser.parse_args()
    test(args.rom, args.sym)
    print("Pikachu tutorial passed")
