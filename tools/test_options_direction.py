#!/usr/bin/env python3
"""Exercise Options through the in-game Start menu with a disposable save."""
import argparse
import hashlib
import io
from pathlib import Path

from pyboy import PyBoy
from test_counter_state import read_symbols


def run(rom, sym, save, direction, screenshots=None, inject_entry=False, clean=False, hold_opening=False, repeat_mode=False):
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

    def press(key, frames=8):
        boy.button(key, frames)
        boy.tick(frames + 55, False)

    def enter():
        entries.append((read("wOptions"), read("wPrinterSettings"), read("hJoy5")))
        if repeat_mode and len(entries) == 1:
            memory[address("hJoy7")] = 1
        if inject_entry and len(entries) == 1:
            mask = 0x20 if direction == "left" else 0x10
            memory[address("hJoyInput")] |= mask
            memory[address("hJoyLast")] &= ~mask

    def loop():
        loops.append((read("wOptions"), read("wPrinterSettings"), read("hJoy5"), read("hJoyHeld"), read("hJoyPressed")))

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
        if not clean:
            boy.button_press(direction)
        boy.button_press("a")
        for _ in range(300):
            boy.tick(1, False)
            if entries:
                break
        assert entries, (seen, entries)
        boy.button_release("a")
        if hold_opening:
            boy.tick(120, False)
        if not clean:
            boy.button_release(direction)
        boy.tick(100, False)
        assert loops, (seen, entries, loops[:3])
        print("entry", entries[0], "first loop", loops[0], flush=True)
        if not clean:
            assert entries[0][2] & (0x20 if direction == "left" else 0x10), entries[0]
        text = screen("opened")
        speed_labels = {0: "INSTANT", 1: "FAST", 3: "MID", 5: "SLOW"}
        assert "SPEED:" in text and "ANIMATION" in text, text
        assert speed_labels[read("wOptions") & 7] in text
        assert loops[0][:2] == entries[0][:2], (entries[0], loops[0])
        if not (repeat_mode and hold_opening and not clean):
            assert (read("wOptions"), read("wPrinterSettings")) == entries[0][:2]
        else:
            assert any(v[:2] != entries[0][:2] for v in loops[1:]), loops[:10]
        initial = read("wOptions")
        press("right")
        right_value = read("wOptions")
        right_screen = screen("right")
        assert right_value != initial and right_screen != text
        assert speed_labels[right_value & 7] in right_screen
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
        print("hold mode hJoy7", read("hJoy7"), "changes", changes, flush=True)
        assert (changes >= 2 if repeat_mode else changes == 1), values
        held_value = read("wOptions")
        press("right")
        assert read("wOptions") != held_value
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
    parser.add_argument("--inject-entry", action="store_true")
    parser.add_argument("--clean", action="store_true")
    parser.add_argument("--hold-opening", action="store_true")
    parser.add_argument("--repeat-mode", action="store_true", help="Exercise the held-input mode with hJoy7 set")
    args = parser.parse_args()
    print("ROM SHA256", hashlib.sha256(args.rom.read_bytes()).hexdigest(), flush=True)
    for direction in ([args.direction] if args.direction else ["left", "right"]):
        run(args.rom, args.sym, args.save, direction, args.screenshots,
            args.inject_entry, args.clean, args.hold_opening, args.repeat_mode)
