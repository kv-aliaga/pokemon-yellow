#!/usr/bin/env python3
"""Exercise Options through the in-game Start menu with a disposable save."""
import argparse
import hashlib
import io
from pathlib import Path

from pyboy import PyBoy
from test_counter_state import read_symbols


def run(rom, sym, save, direction, screenshots=None):
    symbols = read_symbols(sym)
    data = save.read_bytes()
    boy = PyBoy(str(rom), ram_file=io.BytesIO(data), window="null", sound_emulated=False)
    boy.set_emulation_speed(0)
    memory = boy.memory
    address = lambda name: symbols[name][1]
    read = lambda name: memory[address(name)]
    seen = []
    entries = []
    loops = []
    buttons = []

    def press(key, frames=5):
        boy.button(key, frames)
        boy.tick(frames + 20, False)

    def enter():
        entries.append((read("wOptions"), read("wPrinterSettings"), read("hJoy5")))
        boy.button_release("a")
        boy.button_release(direction)

    def loop():
        loops.append((read("wOptions"), read("wPrinterSettings"), read("hJoy5")))

    def tile_text():
        base = address("wTileMap")
        result = []
        for y in range(18):
            row = []
            for value in memory[base + y * 20:base + y * 20 + 20]:
                row.append(chr(ord("A") + value - 0x80) if 0x80 <= value <= 0x99
                           else " " if value == 0x7f else ":" if value == 0x9c else ">" if value == 0xed else ".")
            result.append("".join(row))
        return "\n".join(result)

    def screen(label):
        boy.tick(1, True)
        text = tile_text()
        print(label, "\n" + text, flush=True)
        if screenshots:
            screenshots.mkdir(parents=True, exist_ok=True)
            boy.screen.image.save(screenshots / f"{direction}-{label}.png")
        return text

    for name in ("MainMenu", "DisplayContinueGameInfo", "DisplayStartMenu", "StartMenu_Option"):
        boy.hook_register(*symbols[name], lambda _, name=name: seen.append(name), None)
    boy.hook_register(*symbols["DisplayOptionMenu_"], lambda _: enter(), None)
    boy.hook_register(*symbols["DisplayOptionMenu_.optionMenuLoop"], lambda _: loop(), None)
    try:
        boy.tick(700, False)
        for _ in range(20):
            if "MainMenu" in seen:
                break
            press("start")
            boy.tick(100, False)
        assert "MainMenu" in seen
        boy.tick(100, False)
        press("a")
        boy.tick(100, False)
        press("a")
        boy.tick(300, False)
        assert "DisplayContinueGameInfo" in seen
        press("start")
        boy.tick(100, False)
        assert "DisplayStartMenu" in seen
        print("start menu index", read("wCurrentMenuItem"), "max", read("wMaxMenuItem"))
        # The stable save has the Pokédex and Options is the sixth entry.
        for _ in range(8):
            if read("wCurrentMenuItem") == 5:
                break
            press("down")
        assert read("wCurrentMenuItem") == 5
        boy.button_press(direction)
        boy.button_press("a")
        boy.tick(100, False)
        assert entries and loops, (seen, entries, loops[:3])
        print("entry", entries[0], "first loop", loops[0], flush=True)
        assert entries[0][2] & (0x20 if direction == "left" else 0x10), entries[0]
        text = screen("opened")
        assert "SPEED:" in text and "ANIMATION" in text, text
        assert loops[0][:2] == entries[0][:2], (entries[0], loops[0])
        assert (read("wOptions"), read("wPrinterSettings")) == entries[0][:2]
        initial = read("wOptions")
        press("right")
        right_value = read("wOptions")
        right_screen = screen("right")
        assert right_value != initial and right_screen != text
        press("left")
        assert read("wOptions") == initial
        left_screen = screen("left")
        assert left_screen == text
        # Holding a direction should begin repeating after the existing delay.
        loop_start = len(loops)
        boy.button_press("right")
        boy.tick(120, False)
        boy.button_release("right")
        boy.tick(30, False)
        values = [v[0] for v in loops[loop_start:]]
        changes = sum(a != b for a, b in zip(values, values[1:]))
        assert changes >= 2, values
        saved = (read("wOptions"), read("wPrinterSettings"))
        screen("held")
        press("b")
        boy.tick(100, False)
        assert len(entries) == 1
        press("a")
        boy.tick(100, False)
        assert len(entries) == 2, entries
        assert entries[1][:2] == saved
        assert (read("wOptions"), read("wPrinterSettings")) == saved
        reopened = screen("reopened")
        assert reopened != "" and "SPEED:" in reopened
        print("repeat changes", changes, "persisted", saved, flush=True)
    finally:
        boy.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rom", type=Path, default=Path("pokeyellow.gbc"))
    parser.add_argument("--sym", type=Path, default=Path("pokeyellow.sym"))
    parser.add_argument("--save", type=Path, default=Path("pokeyellow.sav"))
    parser.add_argument("--screenshots", type=Path)
    parser.add_argument("--direction", choices=("left", "right"))
    args = parser.parse_args()
    print("ROM SHA256", hashlib.sha256(args.rom.read_bytes()).hexdigest(), flush=True)
    for direction in ([args.direction] if args.direction else ["left", "right"]):
        run(args.rom, args.sym, args.save, direction, args.screenshots)
