"""Exercise the compiled Bag routines with PyBoy using a temporary ROM copy."""
import argparse
from pathlib import Path
import shutil
import tempfile

from pyboy import PyBoy


def load_symbols(path):
    symbols = {}
    for line in Path(path).read_text().splitlines():
        try:
            location, name = line.split()
            bank, address = location.split(":")
            symbols[name] = int(bank, 16), int(address, 16)
        except ValueError:
            continue
    return symbols


def test(rom, sym):
    symbols = load_symbols(sym)
    addr = lambda name: symbols[name][1]
    with tempfile.TemporaryDirectory() as directory:
        copy = Path(directory) / "test.gbc"
        shutil.copy(rom, copy)
        boy = PyBoy(str(copy), window="null", sound_emulated=False)
        try:
            boy.tick(120, False)
            mem, regs = boy.memory, boy.register_file

            def run(name, **values):
                bank, pc = symbols[name]
                mem[0xffff] = 0
                mem[0x2000] = bank
                mem[addr("hLoadedROMBank")] = bank
                mem[0xcafe:0xcb01] = [0xc3, 0xfe, 0xca]
                regs.SP = 0xcfe0
                mem[0xcfe0:0xcfe2] = [0xfe, 0xca]
                for key, value in values.items():
                    setattr(regs, key, value)
                regs.PC = pc
                boy.tick(2, False)
                assert regs.PC == 0xcafe, (name, hex(regs.PC))
                return regs.A, bool(regs.F & 0x10)

            def select():
                mem[0] = 0x0a
                mem[0x6000] = 1
                mem[0x4000] = 0

            bag = addr("sBagWorking")
            def contents():
                select()
                return list(mem[bag:bag+204])

            def add(item, quantity, inventory="wNumBagItems"):
                mem[addr("wCurItem")] = item
                mem[addr("wItemQuantity")] = quantity
                return run("AddItemToInventory_", HL=addr(inventory))[1]

            def remove(index, quantity):
                mem[addr("wWhichPokemon")] = index
                mem[addr("wItemQuantity")] = quantity
                run("RemoveItemFromInventory_", HL=addr("wNumBagItems"))

            run("BagInitialize")
            assert contents()[:4] == [1, 0x2c, 1, 255]
            assert add(1, 98) and add(1, 3)
            assert contents()[:8] == [3, 0x2c, 1, 1, 99, 1, 2, 255]
            remove(1, 99)
            run("BagSave")
            assert add(2, 7)
            assert not run("BagLoad")[1]
            assert contents()[:6] == [2, 0x2c, 1, 1, 2, 255]

            header = addr("sBagSaveHeader")
            mem[1, header+3] ^= 1
            before = contents()
            assert run("BagLoad")[1]
            assert contents() == before

            # Fill all 101 slots with valid repeated stacks.
            select()
            mem[bag:bag+204] = [101, 0x2c, 1] + [1, 99]*100 + [255]
            mem[addr("wNumBagItems")] = 101
            before = contents()
            assert not add(2, 1)
            assert contents() == before
            run("BagSave")
            remove(100, 99)
            assert not run("BagLoad")[1]
            assert contents()[:204] == before[:204]

            handle = addr("wNumBagItems")
            mem[addr("wListPointer"):addr("wListPointer")+2] = [handle & 255, handle >> 8]
            target = handle + 1 + 2*100
            assert run("BagReadListByte", D=target >> 8, E=target & 255)[0] == 1
            mem[addr("wMenuItemToSwap")] = 0
            mem[addr("wCurrentMenuItem")] = 0
            mem[addr("wListScrollOffset")] = 0
            run("BagHandleSwap")
            mem[addr("wListScrollOffset")] = 100
            run("BagHandleSwap")
            assert contents()[1:3] == [1, 99]
            assert contents()[201:204] == [0x2c, 1, 255]

            box = addr("wNumBoxItems")
            mem[box:box+2] = [0, 255]
            assert add(7, 99, "wNumBoxItems")
            assert list(mem[box:box+4]) == [1, 7, 99, 255]
        finally:
            boy.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("rom")
    parser.add_argument("sym")
    args = parser.parse_args()
    test(args.rom, args.sym)
    print("Bag storage routine tests passed")
