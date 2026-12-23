#!/usr/bin/env python3
"""Drive TM CASE through the actual party menu using a copy of the stable save."""
import argparse
from pathlib import Path
import re
from pyboy import PyBoy


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    parser.add_argument("symbols", type=Path)
    parser.add_argument("save", type=Path)
    parser.add_argument("--screenshots", type=Path)
    args = parser.parse_args()
    symbols = {}
    for line in args.symbols.read_text().splitlines():
        match = re.match(r"([\da-fA-F]+):([\da-fA-F]+) ([\w.]+)$", line)
        if match:
            symbols[match[3]] = int(match[2], 16)
    with args.save.open("rb") as save:
        game = PyBoy(str(args.rom), window="null", sound_emulated=False, ram_file=save)

    def wait(frames=80):
        game.tick(frames - 1, False)
        game.tick(1, True)

    def key(button, delay=100):
        game.button_press(button)
        game.tick(10, False)
        game.button_release(button)
        wait(delay)

    def visible_sprites():
        return sum(1 for i in range(0, 160, 4)
                   if 16 <= game.memory[0xfe00 + i] < 160
                   and 8 <= game.memory[0xfe01 + i] < 168)

    def screenshot(name):
        if args.screenshots:
            args.screenshots.mkdir(parents=True, exist_ok=True)
            game.screen.image.save(args.screenshots / (name + ".png"))

    try:
        wait(3000)
        key("a", 180)
        key("a", 180)
        key("a", 400)
        wait(100)
        before = visible_sprites()
        assert before > 0, "No overworld sprites before opening the bag"
        screenshot("before")
        # Give TM01 to the working case in emulated SRAM only.
        game.memory[0] = 0x0a
        game.memory[0x6000] = 1
        game.memory[0x4000] = 0
        game.memory[symbols["sOriginalTMWorking"]] = 1
        game.memory[0] = 0
        key("start")
        key("down", 50)
        key("down", 50)
        key("a")
        # Navigate the stable save's bag to the last item, then back to TM CASE.
        for _ in range(20):
            game.button_press("down")
            game.tick(5, False)
            game.button_release("down")
            wait(17)
        key("up")
        key("a")
        key("a")
        key("a")
        assert game.memory[symbols["wCurItem"]] == 0xc9, "TM01 was not selected"
        key("a")
        key("a")
        key("a")
        assert game.memory[symbols["wPartyMenuTypeOrMessageID"]] == 3, "Party menu was not reached"
        screenshot("party")
        key("b")
        key("b")
        key("b")
        key("b")
        wait(120)
        after = visible_sprites()
        enabled = game.memory[symbols["wUpdateSpritesEnabled"]]
        screenshot("after")
        print(f"Overworld sprites before={before}, after={after}, update flag={enabled:#04x}")
        assert enabled == 1 and after > 0, "Overworld sprites disappeared after leaving TM CASE"
    finally:
        game.stop(save=False)


if __name__ == "__main__":
    main()
