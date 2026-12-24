"""Exercise rematches, League battles and Kavhsao in one PyBoy session.

The harness starts after the first League, teleports between maps, accelerates
text and attacks, and invokes the Hall of Fame reset after the Champion win.
It does not verify walking routes, presentation or a natural Hall of Fame exit.
"""
import argparse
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
            if state["stage"] >= 0:
                sp = regs.SP
                regs.PC = mem[sp] | mem[sp + 1] << 8
                regs.SP = (sp + 2) & 65535

        def move(_):
            pos = addr("wEnemyMonHP")
            mem[pos:pos + 2] = [0, 0]

        def victory(_):
            state["victories"] += 1

        def enter_map(_):
            i = state["stage"]
            if i >= 0 and not state["pending"]:
                if i < 8 and flag(0x9f2 + i):
                    assert not flag(0x9fb), "Kavhsao unlocked before League"
                    state["stage"] += 1
                    state["pending"] = True
                    i += 1
                elif 8 <= i <= 12 and flag(ELITE[i - 8][5]):
                    state["stage"] += 1
                    state["pending"] = True
                    i += 1
                elif i == 13 and flag(0x9fc):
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
            if i == 13 and not state["hall"]:
                assert all(flag(bit) for bit in range(0x9f2, 0x9fa))
                assert all(flag(row[5]) for row in ELITE)
                assert not flag(0x9fb)
                state["hall"] = True
                # Call the real event-reset routine after the Champion victory.
                bank, target = symbols["HallOfFameResetEventsAndSaveScript"]
                switch, loop = addr("Bankswitch"), addr("OverworldLoop")
                code = [0x06, bank, 0x21, target & 255, target >> 8,
                        0xcd, switch & 255, switch >> 8, 0xc3, loop & 255, loop >> 8]
                mem[0xc100:0xc100 + len(code)] = code
                regs.PC = 0xc100
                return
            if i == 13:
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

        for label, callback in (("OverworldLoop", enter_map), ("PrintText", skip_text),
                                ("PrintEmptyString", skip_text), ("ExecutePlayerMove", move),
                                ("TrainerBattleVictory", victory)):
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
            for frame in range(6000):
                if state["done"]:
                    break
                game.button("up" if frame % 8 == 0 else "a", 2)
                game.tick(20, False)
            assert state["done"] and state["hall"] and flag(0x9fb), state
            assert flag(0x9fa) and stone_quantity() == state["initial_stones"] + 1
            assert state["victories"] >= 14, state
            print("Eight rematches, Elite Four, Champion, unlock and reward passed")
        finally:
            game.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    parser.add_argument("sym", type=Path)
    parser.add_argument("save", type=Path)
    args = parser.parse_args()
    test(args.rom, args.sym, args.save)
