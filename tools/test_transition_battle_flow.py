#!/usr/bin/env python3
"""Observe ordinary wild and trainer battle transitions in PyBoy.

A copy of the stable save is placed on Route 1 or Route 3. The grass encounter
roll is forced to succeed. The trainer's defeat flag is cleared in the copy.
Inputs, map movement, trainer engagement, transition selection and battle
initialization run in the game. The original save is never written.
"""
import argparse
import hashlib
import io
from pathlib import Path

from pyboy import PyBoy
from test_counter_state import read_symbols


def run(rom, sym, save, trainer):
    symbols = read_symbols(sym)
    data = bytearray(save.read_bytes())

    def offset(name):
        return 0x2000 + symbols[name][1] - 0xa000

    def main(name):
        return offset("sMainData") + symbols[name][1] - symbols["wMainDataStart"][1]

    start, end = offset("sGameData"), offset("sMainDataCheckSum")
    assert (~sum(data[start:end]) & 255) == data[end]
    assert data[offset("sPartyData")] == 6
    x, y, width, map_id = (12, 6, 35, 0x0e) if trainer else (12, 7, 10, 0x0c)
    for name, value in (("wCurMap", map_id), ("wXCoord", x), ("wYCoord", y),
                        ("wXBlockCoord", x & 1), ("wYBlockCoord", y & 1),
                        ("wDestinationWarpID", 255), ("wLastMap", 0),
                        ("wRoute3CurScript", 0)):
        data[main(name)] = value
    pointer = symbols["wOverworldMap"][1] + 7 + width + (width + 6) * (y >> 1) + (x >> 1)
    i = main("wCurrentTileBlockMapViewPointer")
    data[i:i+2] = pointer.to_bytes(2, "little")
    if trainer:
        # EVENT_BEAT_ROUTE_3_TRAINER_0 is $3e2 in event_constants.asm.
        data[main("wEventFlags") + 0x3e2 // 8] &= ~(1 << (0x3e2 % 8))
    data[end] = ~sum(data[start:end]) & 255
    boy = PyBoy(str(rom), ram_file=io.BytesIO(data), window="null", sound_emulated=False)
    boy.set_emulation_speed(0)
    seen = []
    hp_reads = []

    def read(name):
        return boy.memory[symbols[name][1]]

    def hook(name):
        boy.hook_register(*symbols[name], lambda _: seen.append(name), None)

    def press(key, frames=3):
        boy.button(key, frames)
        boy.tick(frames + 15, False)

    for name in ("MainMenu", "EngageMapTrainer", "TryDoWildEncounter.willEncounter",
                 "BattleTransition", "GetBattleTransitionID_CompareLevels",
                 "BattleTransition_DoubleCircle", "BattleTransition_Spiral",
                 "StartBattle", "DisplayBattleMenu"):
        hook(name)
    boy.hook_register(*symbols["GetBattleTransitionID_CompareLevels.faintedLoop"],
                      lambda _: hp_reads.append(boy.register_file.HL), None)
    boy.hook_register(*symbols["TryDoWildEncounter"],
                      lambda _: boy.memory.__setitem__(symbols["hRandomAdd"][1], 0), None)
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
        assert (read("wCurMap"), read("wXCoord"), read("wYCoord")) == (map_id, x, y)
        for _ in range(20):
            if "DisplayBattleMenu" in seen:
                break
            press("a" if "BattleTransition" in seen or "EngageMapTrainer" in seen else
                  "left" if trainer else "down", 8)
            boy.tick(100, False)
        assert "BattleTransition" in seen and "GetBattleTransitionID_CompareLevels" in seen, seen
        assert ("EngageMapTrainer" if trainer else "TryDoWildEncounter.willEncounter") in seen, seen
        expected = "BattleTransition_Spiral" if trainer else "BattleTransition_DoubleCircle"
        assert expected in seen, seen
        assert "StartBattle" in seen and "DisplayBattleMenu" in seen, (seen, hex(boy.register_file.PC), read("hLoadedROMBank"), read("wIsInBattle"))
        assert read("wIsInBattle") == (2 if trainer else 1)
        assert hp_reads and all(symbols["wPartyMon1HP"][1] <= a <=
                                symbols["wPartyMon6HP"][1] for a in hp_reads), hp_reads
        print("trainer" if trainer else "wild", "transition", expected,
              "HP addresses", [hex(a) for a in hp_reads], "battle menu reached")
    finally:
        boy.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rom", type=Path, default=Path("pokeyellow.gbc"))
    parser.add_argument("--sym", type=Path, default=Path("pokeyellow.sym"))
    parser.add_argument("--save", type=Path, default=Path("pokeyellow.sav"))
    args = parser.parse_args()
    print("ROM SHA256", hashlib.sha256(args.rom.read_bytes()).hexdigest())
    for trainer in (False, True):
        run(args.rom, args.sym, args.save, trainer)
