"""Navigate the compiled Bag menu in PyBoy using a copied save."""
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
        state = {"opened": False}
        read = lambda name: mem[addr(name)]

        def open_menu(_):
            if state["opened"]:
                return
            state["opened"] = True
            bag = addr("sBagWorking")
            mem[0, bag:bag+10] = [4, 5, 1, 4, 3, 11, 2, 30, 1, 255]
            mem[addr("wNumBagItems")] = 4

        game.hook_register(*symbols["OverworldLoop"], open_menu, None)

        def press(key, frames=35):
            game.button(key, 3)
            game.tick(frames, True)

        try:
            game.tick(350, False)
            press("start", 90)
            for _ in range(20):
                if state["opened"]:
                    break
                game.button("a", 2)
                for _ in range(18):
                    game.tick(5, False)
                    if state["opened"]:
                        break
            game.tick(120, True)
            assert state["opened"]
            press("start", 60)
            press("down")
            press("down")
            press("a", 90)
            assert read("wBagTabActive") == 1, (hex(regs.PC), read("wBagTabActive"))
            assert read("wListCount") == 4
            for tab, count in ((1, 1), (2, 1), (3, 1), (4, 1), (0, 4), (1, 1)):
                press("right")
                assert read("wBagTab") == tab, (tab, read("wBagTab"))
                assert read("wListCount") == count
                if os.environ.get("BAG_TAB_SCREENSHOTS"):
                    output = Path(os.environ["BAG_TAB_SCREENSHOTS"])
                    output.mkdir(parents=True, exist_ok=True)
                    game.screen.image.save(output / f"tab-{tab}.png")
            press("a")
            assert read("wBagTabActive") == 0
            assert read("wWhichPokemon") == 1, read("wWhichPokemon")
            print("Bag menu navigation and selection passed")
        finally:
            game.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    parser.add_argument("sym", type=Path)
    parser.add_argument("save", type=Path)
    args = parser.parse_args()
    test(args.rom, args.sym, args.save)
