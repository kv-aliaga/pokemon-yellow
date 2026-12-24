"""Exercise rematches, League battles and Kavhsao in one PyBoy session.

The harness starts after the first League, teleports between maps, accelerates
text and attacks, and enters the Hall of Fame after the Champion scene.
It does not verify walking routes, presentation or a natural Hall of Fame exit.
"""
import argparse
import os
from pathlib import Path

from pyboy import PyBoy
from pyboy_test_helpers import read_symbols


# Map ID, block width, NPC position, map-script variable.
GYMS = [
    (0x36, 5, 4, 1, "Pewter"), (0x41, 5, 4, 2, "Cerulean"),
    (0x5c, 5, 5, 1, "Vermilion"), (0x86, 5, 4, 3, "Celadon"),
    (0x9d, 5, 4, 10, "Fuchsia"), (0xb2, 10, 9, 8, "Saffron"),
    (0xa6, 10, 3, 3, "Cinnabar"), (0x2d, 10, 2, 1, "Viridian"),
]
ELITE = [
    (0xf5, 5, 5, 2, "LoreleisRoom", 0x8e1),
    (0xf6, 5, 5, 2, "BrunosRoom", 0x8e9),
    (0xf7, 5, 5, 2, "AgathasRoom", 0x8f1),
    (0x71, 13, 6, 1, "LancesRoom", 0x8f9),
    (0x78, 4, 4, 6, "ChampionsRoom", 0x901),
]


def test(rom, sym, save):
    symbols = read_symbols(sym)
    addr = lambda name: symbols[name][1]
    with save.open("rb") as ram:
        game = PyBoy(str(rom), window="null", sound_emulated=False, ram_file=ram)
        mem, regs = game.memory, game.register_file
        read = lambda name: mem[addr(name)]
        write = lambda name, value: mem.__setitem__(addr(name), value)
        state = {"stage": -1, "pending": True, "hall": False, "done": False,
                     "world": False, "ui": False, "confirm": False,
                     "evolving": False, "returned": False, "evolved": False,
                     "victories": 0}

        def flag(bit, value=None):
            pos, mask = addr("wEventFlags") + bit // 8, 1 << (bit % 8)
            if value is not None:
                mem[pos] = mem[pos] | mask if value else mem[pos] & ~mask
            return bool(mem[pos] & mask)

        def stone_quantity():
            pos = addr("sBagWorking")
            entries = mem[0, pos + 1:pos + 1 + mem[0, pos] * 2]
            return sum(entries[i + 1] for i in range(0, len(entries), 2)
                       if entries[i] == 0x32)

        def skip_text(_):
            if state["stage"] >= 0 and not state["world"]:
                sp = regs.SP
                regs.PC = mem[sp] | mem[sp + 1] << 8
                regs.SP = (sp + 2) & 65535

        def move(_):
            pos = addr("wEnemyMonHP")
            mem[pos:pos + 2] = [0, 0]

        def victory(_):
            state["victories"] += 1

        def enter_map(_):
            if state["done"]:
                if state["ui"] and state["evolving"]:
                    state["evolved"] = True
                state["world"] = True
                return
            i = state["stage"]
            if i >= 0 and not state["pending"]:
                if i < 8 and flag(0x9f2 + i):
                    assert not flag(0x9fb), "Kavhsao unlocked before League"
                    state["stage"] += 1
                    state["pending"] = True
                    i += 1
                elif 8 <= i <= 12 and flag(ELITE[i - 8][5]) and (i != 12 or read("wChampionsRoomCurScript") == 9):
                    state["stage"] += 1
                    state["pending"] = True
                    i += 1
                elif i == 14 and flag(0x9fc):
                    state["done"] = True
                    return
            if not state["pending"]:
                return
            if i == -1:
                state["stage"] = i = 0
                write("wElite4Flags", read("wElite4Flags") | 1)
                write("wBeatGymFlags", 255)
                write("wOptions", read("wOptions") | 64)
                for bit in range(0x9f2, 0x9fd):
                    flag(bit, False)
                for bit in range(0x8e0, 0x908):
                    flag(bit, False)
            if i == 13:
                assert all(flag(bit) for bit in range(0x9f2, 0x9fa))
                assert all(flag(row[5]) for row in ELITE)
                assert not flag(0x9fb)
                mid, width, x, y = 0x76, 5, 4, 6
                write("wHallOfFameCurScript", 0)
            elif i == 14:
                assert flag(0x9fb), "League did not unlock Kavhsao"
                mid, width, x, y = 9, 10, 8, 6
                state["initial_stones"] = stone_quantity()
            elif i < 8:
                mid, width, x, y, name = GYMS[i]
                write("w" + name + "GymCurScript", 0)
            else:
                mid, width, x, y, name, _ = ELITE[i - 8]
                write("w" + name + "CurScript", 1 if i == 12 else 0)
            y += 1
            for name, value in (("wCurMap", mid), ("wXCoord", x), ("wYCoord", y),
                                ("wXBlockCoord", x % 2), ("wYBlockCoord", y % 2),
                                ("wDestinationWarpID", 255), ("wCurMapScript", 0),
                                ("wJoyIgnore", 0)):
                write(name, value)
            ptr = addr("wOverworldMap") + 7 + width + (width + 6) * (y >> 1) + (x >> 1)
            pos = addr("wCurrentTileBlockMapViewPointer")
            mem[pos:pos + 2] = [ptr & 255, ptr >> 8]
            state["pending"] = False
            regs.PC = addr("EnterMap")

        def hall_complete(_):
            assert flag(0x9fb), "Hall did not unlock Kavhsao"
            state["hall"] = True
            state["stage"] = 14
            state["pending"] = True
            regs.PC = addr("OverworldLoop")

        def confirm(_):
            if state["ui"]:
                state["confirm"] = True

        def evolve(_):
            if state["ui"]:
                state["evolving"] = True

        def bag_draw(_):
            if state["evolving"]:
                state["returned"] = True

        def reaction(_):
            state["reaction"] = True

        for label, callback in (("OverworldLoop", enter_map), ("PrintText", skip_text),
                                ("PrintEmptyString", skip_text), ("ExecutePlayerMove", move),
                                ("TrainerBattleVictory", victory),
                                ("ConfirmSpecialStone", confirm), ("TryEvolvingMon", evolve),
                                ("DrawBagTab", bag_draw), ("TalkToPikachu", reaction),
                                ("HallOfFameResetEventsAndSaveScript.delayLoop", hall_complete)):
            game.hook_register(*symbols[label], callback, None)
        try:
            game.tick(350, False)
            game.button("start", 2)
            game.tick(90, False)
            for _ in range(20):
                if state["stage"] >= 0:
                    break
                game.button("a", 2)
                game.tick(30, False)
            for frame in range(8000):
                if state["done"]:
                    break
                game.button("up" if frame % 8 == 0 else "a", 2)
                game.tick(20, False)
            assert state["done"] and state["hall"] and flag(0x9fb), state
            assert flag(0x9fa) and stone_quantity() == state["initial_stones"] + 1
            assert state["victories"] >= 14, state
            for _ in range(40):
                if state["world"]:
                    break
                game.button("a", 3)
                game.tick(30, False)
            assert state["world"], state
            index = read("wStarterIndex")
            assert read("wStarterLocation") == 1
            mon = addr("wPartyMons") + index * 44
            assert mem[mon] == 0x54
            identity = bytes(mem[mon + 12:mon + 14]) + bytes(mem[mon + 27:mon + 29])
            state["ui"] = True

            def press(key, frames=40):
                game.button(key, 3)
                game.tick(frames, False)

            press("start", 60)
            press("down")
            press("down")
            press("a", 90)
            assert read("wBagTabActive")
            for _ in range(3):
                press("right")
            assert read("wBagTab") == 3
            view = addr("sBagViewIndices")
            bag = addr("sBagWorking")
            indices = mem[0, view:view + read("wListCount")]
            items = [mem[0, bag + 1 + 2 * slot] for slot in indices]
            for _ in range(items.index(0x32)):
                press("down")
            press("a", 60)
            assert read("wCurItem") == 0x32
            press("a", 90)
            press("a", 90)
            assert state["confirm"], state
            for _ in range(100):
                if state["returned"]:
                    break
                press("a", 60)
            assert state["returned"], state
            for _ in range(20):
                if state["evolved"]:
                    break
                press("b", 40)
            assert state["evolved"] and mem[mon] == 0x55, state
            assert bytes(mem[mon + 12:mon + 14]) + bytes(mem[mon + 27:mon + 29]) == identity
            assert stone_quantity() == state["initial_stones"]
            bank, sprite = symbols["RaichuOverworldSprite"]
            offset = bank * 0x4000 + sprite - 0x4000
            expected = rom.read_bytes()[offset:offset + 0xc0]
            assert bytes(mem[0x80c0:0x8180]) == expected, "Raichu follower VRAM"
            screenshots = os.environ.get("KAVHSAO_FOLLOWER_SCREENSHOTS")
            if screenshots:
                directory = Path(screenshots)
                directory.mkdir(parents=True, exist_ok=True)
                game.tick(1, True)
                game.screen.image.save(directory / "00-evolved.png")
            for step, direction in enumerate(("down", "left", "right", "up"), 1):
                game.button(direction, 12)
                game.tick(35, bool(screenshots))
                if screenshots:
                    game.screen.image.save(directory / f"{step:02d}-{direction}.png")
            player = addr("wSpritePlayerStateData1")
            follower = addr("wSpritePikachuStateData1")
            delta = (mem[follower + 6] - mem[player + 6], mem[follower + 4] - mem[player + 4])
            facing = {(0, -16): 4, (0, 16): 0, (-16, 0): 8, (16, 0): 12}
            assert delta in facing, ("follower not adjacent", delta)
            mem[player + 9] = facing[delta]
            game.button("a", 3)
            for frame in range(4):
                game.tick(30, bool(screenshots))
                if screenshots:
                    game.screen.image.save(directory / f"reaction-{frame + 1}.png")
            assert state.get("reaction"), "follower interaction did not start"
            print("Eight rematches, League, Kavhsao, reward and starter evolution passed")
        finally:
            game.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    parser.add_argument("sym", type=Path)
    parser.add_argument("save", type=Path)
    args = parser.parse_args()
    test(args.rom, args.sym, args.save)
