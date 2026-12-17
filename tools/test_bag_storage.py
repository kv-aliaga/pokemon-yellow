"""Exercise linked Bag routines in PyBoy. Requires pyboy (Python 3.12 supported).

Run after make yellow yellow_debug:
    python tools/test_bag_storage.py pokeyellow.gbc pokeyellow.sym
Only temporary ROM/save copies are used.
"""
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

    def address(name):
        return symbols[name][1]

    with tempfile.TemporaryDirectory() as directory:
        copy = Path(directory) / "test.gbc"
        shutil.copy(rom, copy)
        boy = PyBoy(str(copy), window="null", sound_emulated=False)
        try:
            boy.tick(120, False)
            memory, registers = boy.memory, boy.register_file

            def run(name, **values):
                bank, pc = symbols[name]
                memory[0xFFFF] = 0
                memory[0xFF0F] = 0
                memory[0x2000] = bank
                memory[address("hLoadedROMBank")] = bank
                # A self-loop in WRAM catches the routine's return.
                memory[0xCAFE:0xCB01] = [0xC3, 0xFE, 0xCA]
                registers.SP = 0xCFE0
                memory[0xCFE0:0xCFE2] = [0xFE, 0xCA]
                for key, value in values.items():
                    setattr(registers, key, value)
                registers.PC = pc
                boy.tick(2, False)
                assert registers.PC == 0xCAFE, (name, hex(registers.PC))
                return registers.A, bool(registers.F & 0x10)

            def bag():
                start = address("sBagWorking")
                return memory[0, start:start + 202]

            def add(item, quantity, inventory="wNumBagItems"):
                memory[address("wCurItem")] = item
                memory[address("wItemQuantity")] = quantity
                return run("AddItemToInventory_", HL=address(inventory))[1]

            def remove(index, quantity, inventory="wNumBagItems"):
                memory[address("wWhichPokemon")] = index
                memory[address("wItemQuantity")] = quantity
                run("RemoveItemFromInventory_", HL=address(inventory))

            run("BagInitialize")
            memory[address("wNumBagItems")] = 0
            assert bag()[:2] == [0, 255]
            assert add(1, 98)
            assert add(1, 3)
            assert bag()[:6] == [2, 1, 99, 1, 2, 255]
            remove(0, 99)
            assert bag()[:4] == [1, 1, 2, 255]
            run("BagSave")
            assert add(2, 7)
            run("BagLoad")
            assert bag()[:4] == [1, 1, 2, 255]
            assert memory[address("wNumBagItems")] == 1

            # Corruption must be rejected without replacing the working list.
            header = address("sBagSaveHeader")
            memory[1, header + 3] ^= 1
            before = bag()
            assert run("BagLoad")[1]
            assert bag() == before

            # Recover a checksum-verified legacy save with an erased
            # extension. Invalid entries are skipped; a missing terminator
            # rejects the list.
            memory[1, header:header + 4] = [255] * 4
            legacy = address("wNumBagItems")
            memory[legacy:legacy + 6] = [2, 1, 98, 4, 3, 255]
            assert not run("BagLoad")[1]
            assert bag()[:6] == [2, 1, 98, 4, 3, 255]
            before = bag()
            memory[legacy + 2] = 0
            assert not run("BagLoad")[1]
            assert bag()[:4] == [1, 4, 3, 255]
            before = bag()
            memory[legacy + 5] = 0
            assert run("BagLoad")[1]
            assert bag() == before

            # Intermediate list sizes and removal at both ends.
            ids_for_test = list(range(1, 84)) + list(range(196, 213))
            for size in (20, 99):
                run("BagInitialize")
                memory[address("wNumBagItems")] = 0
                for item in ids_for_test[:size]:
                    assert add(item, 1)
                assert bag()[0] == size
                remove(0, 1)
                remove(size - 2, 1)
                assert bag()[0] == size - 2

            run("BagInitialize")
            memory[address("wNumBagItems")] = 0
            ids = ids_for_test
            for item in ids:
                assert add(item, 1), item
            assert bag()[0] == 100 and bag()[201] == 255
            before = bag()
            assert not add(101, 1)
            assert bag() == before
            assert add(ids[-1], 98)
            assert bag()[200] == 99
            before = bag()
            assert not add(ids[-1], 1)
            assert bag() == before

            # Virtual list reads and swapping include the final slot.
            handle = address("wNumBagItems")
            memory[address("wListPointer"):address("wListPointer") + 2] = [
                handle & 255, handle >> 8
            ]
            virtual = handle + 1 + 2 * 99
            assert run("BagReadListByte", D=virtual >> 8, E=virtual & 255)[0] == ids[-1]
            memory[address("wMenuItemToSwap")] = 0
            memory[address("wCurrentMenuItem")] = 0
            memory[address("wListScrollOffset")] = 0
            run("BagHandleSwap")
            memory[address("wListScrollOffset")] = 99
            run("BagHandleSwap")
            assert bag()[1:3] == [ids[-1], 99]
            assert bag()[199:202] == [1, 1, 255]
            remove(99, 1)
            assert bag()[0] == 99 and bag()[199] == 255
            run("BagSave")
            before = bag()
            remove(0, 99)
            run("BagLoad")
            assert bag() == before

            # Full lists can distribute additions across duplicate stacks.
            run("BagInitialize")
            memory[address("wNumBagItems")] = 0
            assert add(1, 98)
            assert add(1, 99)
            for item in ids[1:99]:
                assert add(item, 1)
            assert bag()[0] == 100
            # Set the first stack to 98 and the second to 98.
            start = address("sBagWorking")
            memory[0, start + 2] = 98
            memory[0, start + 4] = 98
            assert add(1, 2)
            assert bag()[1:5] == [1, 99, 1, 99]
            before = bag()
            assert not add(1, 1)
            assert bag() == before

            # Combining two stacks through the menu removes one slot.
            memory[address("wMenuItemToSwap")] = 1
            memory[address("wCurrentMenuItem")] = 1
            memory[address("wListScrollOffset")] = 0
            memory[0, start + 2] = 20
            memory[0, start + 4] = 30
            run("BagHandleSwap")
            assert bag()[0:3] == [99, 1, 50]

            # PC operations still use their own WRAM list.
            box = address("wNumBoxItems")
            memory[box:box + 2] = [0, 255]
            assert add(7, 99, "wNumBoxItems")
            assert memory[box:box + 4] == [1, 7, 99, 255]
            remove(0, 99, "wNumBoxItems")
            assert memory[box:box + 2] == [0, 255]

            # A full PC must refuse a deposit without changing the Bag.
            memory[box:box + 102] = [50] + sum(
                ([item, 99] for item in range(1, 51)), []
            ) + [255]
            before = bag()
            pc_before = memory[box:box + 102]
            assert not add(100, 1, "wNumBoxItems")
            assert memory[box:box + 102] == pc_before
            assert bag() == before

            # Repel selection must find the strongest item beyond slot 20.
            run("BagInitialize")
            memory[address("wNumBagItems")] = 0
            for item in range(1, 25):
                assert add(item, 1)
            assert add(0x38, 1)
            assert add(0x39, 1)
            assert run("GetStrongestRepelInBag")[0] == 0x39

            # The Pikachu tutorial uses a list in the battle engine's ROM
            # bank. Reading it from the Bag code bank must restore the bank.
            list_bank, list_address = symbols["SimulatedInputBattleItemList"]
            pointer = address("wListPointer")
            memory[pointer:pointer + 2] = [list_address & 255, list_address >> 8]
            memory[address("wListROMBank")] = list_bank
            for offset, expected in ((1, 4), (2, 1), (3, 255)):
                target = list_address + offset
                value, _ = run("BagReadListByte", D=target >> 8, E=target & 255)
                assert value == expected, (offset, value)
        finally:
            boy.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("rom")
    parser.add_argument("sym")
    args = parser.parse_args()
    test(args.rom, args.sym)
    print("Bag storage routine tests passed")
