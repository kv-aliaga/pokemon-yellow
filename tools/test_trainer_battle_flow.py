"""Exercise card #54's trainer and wild send-out paths with PyBoy 2.9.

The trainer fixture is a disposable copy of a checksum-valid Pidgeot-leading
save, positioned on SS Anne 1F Rooms. The wild fixture walks on Route 1
with the original starter-leading save. No files are saved.
The instruction hook observes only the animation dispatch's JP HL boundary.
"""
import argparse
import io
from pathlib import Path

from pyboy import PyBoy

from test_trainer_animation import EFFECTS
from test_type_effectiveness import symbols_from


def trainer_save(path, symbols, y):
    data = bytearray(path.read_bytes())
    start = 0x2000 + symbols["sGameData"][1] - 0xa000
    end = 0x2000 + symbols["sMainDataCheckSum"][1] - 0xa000
    assert (~sum(data[start:end]) & 255) == data[end], "Invalid save checksum"
    party = 0x2000 + symbols["sPartyData"][1] - 0xa000
    assert data[party + 1] == 0x97, "Trainer fixture needs Pidgeot leading"
    main = 0x2000 + symbols["sMainData"][1] - 0xa000
    wmain = symbols["wMainDataStart"][1]

    def put(name, value):
        data[main + symbols[name][1] - wmain] = value

    x = 11
    for name, value in (("wCurMap", 0x66), ("wXCoord", x), ("wYCoord", y),
                        ("wXBlockCoord", x & 1), ("wYBlockCoord", y & 1),
                        ("wLastMap", 0x5f), ("wDestinationWarpID", 255)):
        put(name, value)
    # Match the map-view pointer to the new position in the saved map.
    pointer = symbols["wOverworldMap"][1] + 7 + 12 + 18 * (y >> 1) + (x >> 1)
    index = main + symbols["wCurrentTileBlockMapViewPointer"][1] - wmain
    data[index:index + 2] = pointer.to_bytes(2, "little")
    data[end] = ~sum(data[start:end]) & 255
    return bytes(data)


def wild_save(path, symbols):
    data = bytearray(path.read_bytes())
    start = 0x2000 + symbols["sGameData"][1] - 0xa000
    end = 0x2000 + symbols["sMainDataCheckSum"][1] - 0xa000
    assert (~sum(data[start:end]) & 255) == data[end], "Invalid save checksum"
    party = 0x2000 + symbols["sPartyData"][1] - 0xa000
    assert data[party + 1] == 0x54, "Wild fixture needs starter Pikachu leading"
    main = 0x2000 + symbols["sMainData"][1] - 0xa000
    wmain = symbols["wMainDataStart"][1]
    for name, value in (("wCurMap", 0x0c), ("wXCoord", 15), ("wYCoord", 14),
                        ("wXBlockCoord", 1), ("wYBlockCoord", 0),
                        ("wLastMap", 0), ("wDestinationWarpID", 255),
                        ("wRepelRemainingSteps", 0)):
        data[main + symbols[name][1] - wmain] = value
    pointer = symbols["wOverworldMap"][1] + 7 + 10 + 16 * (14 >> 1) + (15 >> 1)
    index = main + symbols["wCurrentTileBlockMapViewPointer"][1] - wmain
    data[index:index + 2] = pointer.to_bytes(2, "little")
    data[end] = ~sum(data[start:end]) & 255
    return bytes(data)


def run_case(rom, sym, trainer_path, starter_path, case):
    symbols = symbols_from(sym)
    if case == "wild":
        data = wild_save(starter_path, symbols)
    else:
        data = trainer_save(trainer_path, symbols, 12 if case == "approach" else 15)

    boy = PyBoy(str(rom), ram_file=io.BytesIO(data), window="null", sound_emulated=False)
    boy.set_emulation_speed(0)
    memory, registers = boy.memory, boy.register_file
    events, dispatches, faults, poofs = [], [], [], []
    walk_scripts, sprite_positions = [], []

    def read(name):
        return memory[symbols[name][1]]

    def write(name, value):
        memory[symbols[name][1]] = value

    def hook(name, callback):
        boy.hook_register(*symbols[name], callback, None)

    def event(name):
        def observe(_):
            if name == "DisplayBattleMenu" or name not in events:
                events.append(name)
        return observe

    def animation(_):
        if registers.A == 0xc3:  # POOF_ANIM
            poofs.append(read("wAnimationType"))

    def dispatch(_):
        value, target = read("wAnimationType"), registers.HL
        dispatches.append((value, target))
        if not 1 <= value <= 6 or target != symbols[EFFECTS[value - 1]][1]:
            faults.append(f"unsafe dispatch type {value:#x} to {target:#x}")

    def walk_script(_):
        walk_scripts.append((registers.A, registers.C))

    def move_sprite(_):
        if walk_scripts and not sprite_positions:
            offset = read("wTrainerSpriteOffset")
            base = symbols["wSpriteStateData2"][1] + offset
            sprite_positions.append((base, memory[base + 4], memory[base + 5]))

    def rst38(_):
        faults.append(f"RST $38 at {registers.PC:#x}")

    def tick(count):
        for _ in range(count):
            boy.tick(render=False)
            assert not faults, faults

    def tap(key):
        boy.button_press(key)
        tick(3)
        boy.button_release(key)
        tick(12)

    def wait_for(name, limit=3000):
        for _ in range(limit):
            if name in events:
                return
            tick(1)
        raise AssertionError((case, "timed out", name, events[-12:]))

    def advance_text(name, limit=100):
        for _ in range(limit):
            if name in events:
                return
            tap("a")
            tick(45)
        raise AssertionError((case, "text stalled", name, events[-12:]))

    try:
        for name in ("MainMenu", "DisplayContinueGameInfo", "OverworldLoop",
                     "TrainerWalkUpToPlayer", "TalkToTrainer",
                     "DisplayEnemyTrainerTextAndStartBattle", "StartTrainerBattle",
                     "SendOutMon", "StarterPikachuBattleEntranceAnimation",
                     "DisplayBattleMenu", "MoveSelectionMenu", "ExecutePlayerMove",
                     "MoveAnimation.animationFinished", "HandleEnemyMonFainted"):
            hook(name, event(name))
        hook("PlayMoveAnimation", animation)
        hook("TrainerWalkUpToPlayer.writeWalkScript", walk_script)
        hook("MoveSprite_", move_sprite)
        bank, table = symbols["AnimationTypePointerTable"]
        offset = bank * 0x4000 + table - 0x4000
        assert rom.read_bytes()[offset - 1] == 0xe9, "Expected JP HL before table"
        boy.hook_register(bank, table - 1, dispatch, None)
        boy.hook_register(0, 0x38, rst38, None)
        tick(700)
        for _ in range(20):
            if "MainMenu" in events:
                break
            tap("start")
            tick(120)
        wait_for("MainMenu")
        tick(100)
        if case == "wild":
            boy.button("a", 3)
            boy.tick(150, render=False)
            wait_for("DisplayContinueGameInfo")
            boy.button("a", 2)
            boy.tick(300, render=False)
        else:
            tap("a")
            wait_for("DisplayContinueGameInfo")
            tick(100)
            tap("a")
        if case == "approach":
            # No buttons are pressed between loading the map and engagement.
            wait_for("TrainerWalkUpToPlayer", 1500)
            wait_for("DisplayEnemyTrainerTextAndStartBattle")
            assert "TalkToTrainer" not in events
            assert any(direction == 0x40 and steps > 0 for direction, steps in walk_scripts), walk_scripts
            assert sprite_positions, "Trainer movement was not scheduled"
            base, old_y, old_x = sprite_positions[0]
            assert (memory[base + 4], memory[base + 5]) != (old_y, old_x), (
                "Trainer sprite did not change map position", sprite_positions)
        elif case == "talk":
            wait_for("OverworldLoop")
            tap("up")  # Face the trainer from the tile immediately below.
            tick(60)
            assert "TrainerWalkUpToPlayer" not in events
            tap("a")
            wait_for("TalkToTrainer")
        else:
            wait_for("OverworldLoop")
            for step in range(100):
                if read("wIsInBattle"):
                    break
                boy.button("up" if step % 2 == 0 else "down", 12)
                boy.tick(30, render=False)
                assert not faults, faults
            assert read("wIsInBattle"), "No wild encounter after walking"
            advance_text("StarterPikachuBattleEntranceAnimation")

        advance_text("DisplayBattleMenu")
        assert "SendOutMon" in events
        if case == "wild":
            assert read("wBattleMonSpecies") == 0x54
            assert "StarterPikachuBattleEntranceAnimation" in events
        else:
            assert read("wBattleMonSpecies") == 0x97
            assert read("wEnemyMonSpecies") == 0x03
            assert "StartTrainerBattle" in events
            assert poofs and poofs[0] == 0, poofs
        # Fight, then select the first move. Both inputs must be accepted.
        tap("a")
        wait_for("MoveSelectionMenu")
        tap("a")
        wait_for("ExecutePlayerMove")
        # A strong starter can knock out the wild Pokémon immediately.
        # Observe either the next command menu or the normal faint flow.
        for _ in range(100):
            if events.count("DisplayBattleMenu") >= 2 or "HandleEnemyMonFainted" in events:
                break
            tap("a")
            tick(45)
        assert events.count("DisplayBattleMenu") >= 2 or "HandleEnemyMonFainted" in events, (case, events[-12:])
        assert dispatches, (case, "no attack animation dispatch observed")
        print(f"PASS {case}: send-out, command input, battle continuation; "
              f"{len(dispatches)} safe JP HL dispatches, no RST $38")
    finally:
        boy.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rom", type=Path, default=Path("pokeyellow.gbc"))
    parser.add_argument("--sym", type=Path, default=Path("pokeyellow.sym"))
    parser.add_argument("--trainer-save", type=Path, default=Path("pokeyellow.before-strong-team.sav"))
    parser.add_argument("--starter-save", type=Path, default=Path("pokeyellow.sav"))
    args = parser.parse_args()
    for scenario in ("approach", "talk", "wild"):
        run_case(args.rom, args.sym, args.trainer_save, args.starter_save, scenario)
