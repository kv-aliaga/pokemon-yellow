#!/usr/bin/env python3
"""Play the opening in PyBoy with different rival names and check the transition."""
import argparse
import hashlib
from pathlib import Path

from pyboy import PyBoy
from test_pikachu_tower import symbols


def run(rom, sym, choice):
    s = symbols(sym)
    p = PyBoy(str(rom), window="null", sound_emulated=False)
    p.set_emulation_speed(0)
    events = []
    comparisons = []
    hp_reads = []
    animations = []

    def read(name):
        return p.memory[s[name][1]]

    def tick(frames):
        p.tick(frames, render=False)

    def tap(key, frames=12):
        p.button(key, frames)
        tick(frames + 25)

    def observe(name):
        events.append(name)
        if name == "GetBattleTransitionID_CompareLevels":
            comparisons.append((read("wPartyCount"), read("wCurEnemyLevel")))
        if name.startswith("BattleTransition_"):
            animations.append(name)

    for name in ("MainMenu", "StartNewGame", "ChoosePlayerName", "ChooseRivalName",
                 "DisplayNamingScreen", "SpecialEnterMap", "PalletTownOakHeyWaitScript",
                 "PalletTownPikachuBattleScript", "BattleTransition",
                 "GetBattleTransitionID_CompareLevels", "StartBattle", "StarterPikachuBattleEntranceAnimation",
                 "BattleTransition_DoubleCircle",
                 "BattleTransition_Circle", "BattleTransition_Spiral",
                 "BattleTransition_HorizontalStripes", "BattleTransition_VerticalStripes",
                 "BattleTransition_Shrink", "BattleTransition_Split"):
        p.hook_register(*s[name], lambda _, name=name: observe(name), None)

    p.hook_register(*s["GetBattleTransitionID_CompareLevels.faintedLoop"],
                    lambda _: hp_reads.append(p.register_file.HL), None)

    def until(event, limit=600):
        for _ in range(limit):
            if event in events:
                return
            tap("a")
        raise AssertionError((event, events[-10:]))

    def pos():
        return tuple(read(n) for n in ("wCurMap", "wXCoord", "wYCoord"))

    try:
        tick(800)
        for _ in range(20):
            if "MainMenu" in events:
                break
            tap("start")
            tick(80)
        assert "MainMenu" in events
        # A fresh emulator has no save. New Game is the first menu entry.
        tick(300)
        tap("a")
        until("ChoosePlayerName")
        tick(300)
        tap("down")
        tap("a")
        until("ChooseRivalName")
        tick(300)
        if isinstance(choice, int) and choice > 0:
            for _ in range(choice):
                tap("down")
            tap("a")
            assert "DisplayNamingScreen" not in events
        else:
            tap("a")
            assert "DisplayNamingScreen" in events
            tick(200)
            for _ in range(-choice):
                tap("a")
            tap("start")
        until("SpecialEnterMap")
        tick(180)
        name_bytes = bytes(p.memory[s["wRivalName"][1]:s["wRivalName"][1] + 11])
        selected = {1: "BLUE", 2: "GARY", 3: "JOHN"}.get(choice)
        if selected is None:
            assert -7 <= choice <= -1, choice
            selected = "A" * -choice
        expected = bytes(0x80 + ord(char) - ord("A") for char in selected) + b"\x50"
        assert name_bytes.startswith(expected), (choice, name_bytes.hex(), expected.hex())
        assert pos() == (0x26, 3, 6), pos()
        for key in ["right"] * 2 + ["up"] * 5 + ["right"] * 2:
            tap(key, 14)
        tick(150)
        for key in ["down"] * 2 + ["left"] * 5 + ["down"] * 6:
            tap(key, 14)
            if pos()[0] == 0:
                break
        tick(150)
        assert pos()[0] == 0, pos()
        for key in ["right"] * 5 + ["up"] * 6:
            if "PalletTownOakHeyWaitScript" in events:
                break
            tap(key, 14)
        for _ in range(12):
            if "PalletTownOakHeyWaitScript" in events:
                break
            tap("up", 14)
        until("PalletTownPikachuBattleScript")
        until("BattleTransition")
        tick(1500)
        until("StartBattle")
        assert comparisons and comparisons[0][0] == 0, comparisons
        assert not hp_reads, hp_reads
        assert len(animations) == 1, animations
        assert "StartBattle" in events, events[-15:]
        assert events.index("StartBattle") > events.index("BattleTransition"), events[-15:]
        print("choice", choice, "name bytes", name_bytes.hex(),
              "party/level", comparisons[0], "animation", animations[0],
              "HP reads", hp_reads, flush=True)
        assert animations[0] == "BattleTransition_DoubleCircle", animations
        return name_bytes
    finally:
        p.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rom", type=Path, default=Path("pokeyellow.gbc"))
    parser.add_argument("--sym", type=Path, default=Path("pokeyellow.sym"))
    parser.add_argument("--choice", type=int, help="1–3 predefined, negative for custom length")
    args = parser.parse_args()
    print("ROM SHA256", hashlib.sha256(args.rom.read_bytes()).hexdigest(), flush=True)
    for choice in ([args.choice] if args.choice is not None else [1, 2, 3, -1, -3, -5]):
        run(args.rom, args.sym, choice)
