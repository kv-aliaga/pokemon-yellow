"""Exercise the map NPC, battle and reward with controlled PyBoy inputs.

The unlock flag is supplied by the test. Enemy HP is reduced on attack and
text presentation is accelerated. League progression is tested separately.
"""
import argparse
import os
from pathlib import Path

from pyboy import PyBoy
from pyboy_test_helpers import read_symbols


def test(rom, sym, save):
    symbols = read_symbols(sym)
    addr = lambda name: symbols[name][1]
    with save.open("rb") as ram:
        game = PyBoy(str(rom), window="null", sound_emulated=False, ram_file=ram)
        mem, regs = game.memory, game.register_file
        read = lambda name: mem[addr(name)]
        write = lambda name, value: mem.__setitem__(addr(name), value)
        state = {"entered": False, "waiting": 0, "faints": 0, "victory": 0,
                 "reward": 0, "full": False, "restored": False}
        saved_bag = []
        screenshots = os.environ.get("KAVHSAO_SCREENSHOTS")

        def capture(name):
            if screenshots:
                directory = Path(screenshots)
                directory.mkdir(parents=True, exist_ok=True)
                game.tick(300, True)
                game.screen.image.save(directory / (name + ".png"))

        def flag(bit, value=None):
            pos = addr("wEventFlags") + bit // 8
            mask = 1 << (bit % 8)
            if value is not None:
                mem[pos] = (mem[pos] | mask) if value else (mem[pos] & ~mask)
            return bool(mem[pos] & mask)

        def stone_quantity():
            pos = addr("sBagWorking")
            count = mem[0, pos]
            entries = mem[0, pos + 1:pos + 1 + count * 2]
            return sum(entries[i + 1] for i in range(0, len(entries), 2)
                       if entries[i] == 0x32)

        def enter(_):
            if state["entered"]:
                restore_bag(None)
                return
            state["entered"] = True
            for name, value in (("wCurMap", 9), ("wXCoord", 8), ("wYCoord", 7),
                                ("wXBlockCoord", 0), ("wYBlockCoord", 1),
                                ("wDestinationWarpID", 255), ("wCurMapScript", 0)):
                write(name, value)
            write("wOptions", read("wOptions") | 64)
            for bit in (0x9fa, 0x9fb, 0x9fc):
                flag(bit, False)
            # Same view-pointer formula as event_displacement in macros/coords.asm.
            ptr = addr("wOverworldMap") + 7 + 10 + (10 + 6) * (7 >> 1) + (8 >> 1)
            pos = addr("wCurrentTileBlockMapViewPointer")
            mem[pos:pos + 2] = [ptr & 255, ptr >> 8]
            regs.PC = addr("EnterMap")

        def skip_text(_):
            if state["entered"]:
                sp = regs.SP
                regs.PC = mem[sp] | mem[sp + 1] << 8
                regs.SP = (sp + 2) & 65535

        def move(_):
            pos = addr("wEnemyMonHP")
            mem[pos:pos + 2] = [0, 0]

        def count(key):
            def callback(_):
                state[key] += 1
            return callback

        def reward(_):
            state["reward"] += 1
            if saved_bag:
                return
            pos = addr("sBagWorking")
            saved_bag.extend(mem[0, pos:pos + 204])
            items = [item for item in range(1, 103) if item != 0x32]
            assert len(items) == 101
            entries = [value for item in items for value in (item, 1)]
            mem[0, pos:pos + 204] = [101] + entries + [255]
            write("wNumBagItems", 101)

        def full(_):
            state["full"] = True

        def restore_bag(_):
            if state["full"] and not state["restored"]:
                pos = addr("sBagWorking")
                mem[0, pos:pos + 204] = saved_bag
                write("wNumBagItems", saved_bag[0])
                state["restored"] = True

        if not screenshots:
            for label in ("PrintText", "PrintEmptyString"):
                game.hook_register(*symbols[label], skip_text, None)
        for label, callback in (("OverworldLoop", enter), ("ExecutePlayerMove", move),
                                ("FaintEnemyPokemon", count("faints")),
                                ("TrainerBattleVictory", count("victory")),
                                ("IndigoPlateauKavhsaoText.waiting", count("waiting")),
                                ("IndigoPlateauGiveStone.full", full),
                                ("IndigoPlateauGiveStone", reward)):
            game.hook_register(*symbols[label], callback, None)

        def press(key, frames=15):
            game.button(key, 2)
            game.tick(frames, False)

        try:
            game.tick(350, False)
            press("start", 90)
            for _ in range(20):
                if state["entered"]:
                    break
                press("a", 30)
            assert state["entered"]
            game.tick(120, False)
            capture("01-map")
            press("up")
            for _ in range(20):
                if state["waiting"]:
                    break
                press("a", 45)
            assert state["waiting"] and not state["victory"] and not flag(0x9fc), state
            capture("02-waiting")
            game.tick(120, False)
            initial_stones = stone_quantity()
            flag(0x9fb, True)
            for _ in range(600):
                if state["restored"]:
                    break
                if state["full"] and not state.get("full_captured"):
                    capture("03-full-bag")
                    state["full_captured"] = True
                press("a")
            assert state["full"] and state["restored"] and not flag(0x9fc), state
            for _ in range(600):
                if flag(0x9fc):
                    break
                press("a")
            capture("04-reward")
            assert state["faints"] == 6 and state["victory"] == 1, state
            assert flag(0x9fa) and flag(0x9fc), state
            assert read("wTrainerClass") == 0x30
            assert stone_quantity() == initial_stones + 1
            bag_count = read("wNumBagItems")
            game.tick(120, False)
            previous = state["reward"]
            for _ in range(20):
                press("a", 45)
                if state["reward"] > previous:
                    break
            assert state["reward"] > previous and read("wNumBagItems") == bag_count, state
            assert stone_quantity() == initial_stones + 1
            print("Kavhsao: waiting, victory, full-bag retry and unique reward passed")
        finally:
            game.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    parser.add_argument("sym", type=Path)
    parser.add_argument("save", type=Path)
    args = parser.parse_args()
    test(args.rom, args.sym, args.save)
