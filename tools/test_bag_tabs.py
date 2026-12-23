"""Verify compiled Bag tab views and physical slot mapping with PyBoy."""
import argparse
from pathlib import Path
import shutil
import tempfile

from pyboy import PyBoy
from test_bag_storage import load_symbols


def test(rom, sym):
    symbols = load_symbols(sym)
    addr = lambda name: symbols[name][1]
    with tempfile.TemporaryDirectory() as directory:
        copy = Path(directory) / "test.gbc"
        shutil.copy(rom, copy)
        game = PyBoy(str(copy), window="null", sound_emulated=False)
        try:
            game.tick(120, False)
            mem, regs = game.memory, game.register_file

            def run(name, **values):
                bank, pc = symbols[name]
                mem[0xffff] = 0
                mem[0x2000] = bank or 1
                mem[addr("hLoadedROMBank")] = bank or 1
                mem[0xcafe:0xcb01] = [0xc3, 0xfe, 0xca]
                regs.SP = 0xcfe0
                mem[0xcfe0:0xcfe2] = [0xfe, 0xca]
                for key, value in values.items():
                    setattr(regs, key, value)
                regs.PC = pc
                for _ in range(120):
                    game.tick(1, False)
                    if regs.PC == 0xcafe:
                        return regs.A, regs.E
                raise AssertionError((name, hex(regs.PC)))

            mem[0] = 0x0a
            mem[0x6000] = 1
            mem[0x4000] = 0
            bag = addr("sBagWorking")
            # Ball, key, medicine, other, repeated ball and Special Stone.
            mem[bag:bag+14] = [6, 4, 3, 5, 1, 11, 2, 30, 1, 3, 99, 50, 1, 255]
            virtual = addr("wNumBagItems")
            mem[addr("wListPointer"):addr("wListPointer")+2] = [virtual & 255, virtual >> 8]
            mem[addr("wListMenuID")] = 3  # ITEMLISTMENU
            run("BeginBagTabs")
            assert mem[addr("wBagTabActive")] == 1
            for tab, expected in enumerate(([0, 1, 2, 3, 4, 5], [0, 4], [2], [1, 5], [3])):
                mem[addr("wBagTab")] = tab
                run("BuildBagTab")
                mem[0] = 0x0a
                mem[0x6000] = 1
                mem[0x4000] = 0
                assert mem[0, addr("sBagViewCount")] == len(expected), (tab, mem[0, addr("sBagViewCount")], list(mem[0, addr("sBagViewIndices"):addr("sBagViewIndices")+8]))
                assert list(mem[0, addr("sBagViewIndices"):addr("sBagViewIndices")+len(expected)]) == expected, tab
                for visible, physical in enumerate(expected):
                    assert run("MapBagTabIndex", A=visible)[0] == physical
                    for byte in range(2):
                        target = virtual + 1 + visible * 2 + byte
                        value, _ = run("BagReadListByte", D=target >> 8, E=target & 255)
                        assert value == [4, 3, 5, 1, 11, 2, 30, 1, 3, 99, 50, 1][physical * 2 + byte]
                target = virtual + 1 + len(expected) * 2
                assert run("BagReadListByte", D=target >> 8, E=target & 255)[0] == 255
            # Swap two visible balls, leaving other categories in place.
            mem[addr("wBagTab")] = 1
            run("BuildBagTab")
            mem[addr("wMenuItemToSwap")] = 0
            mem[addr("wListScrollOffset")] = 0
            mem[addr("wCurrentMenuItem")] = 0
            run("BagHandleSwap")
            mem[addr("wCurrentMenuItem")] = 1
            run("BagHandleSwap")
            mem[0] = 0x0a
            mem[0x6000] = 1
            mem[0x4000] = 0
            assert list(mem[0, bag:bag+14]) == [6, 3, 99, 5, 1, 11, 2, 30, 1, 4, 3, 50, 1, 255]
        finally:
            game.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("rom")
    parser.add_argument("sym")
    args = parser.parse_args()
    test(args.rom, args.sym)
    print("Bag tab routine tests passed")
