#!/usr/bin/env python3
"""Verify starting case and migration of full version-1 bags in the compiled ROM."""
import argparse
from pathlib import Path
import re
from pyboy import PyBoy


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    parser.add_argument("symbols", type=Path)
    args = parser.parse_args()
    symbols = {}
    for line in args.symbols.read_text().splitlines():
        m = re.match(r"([\da-fA-F]+):([\da-fA-F]+) ([\w.]+)$", line)
        if m:
            symbols[m[3]] = (int(m[1], 16), int(m[2], 16))
    addr = lambda name: symbols[name][1]
    game = PyBoy(str(args.rom), window="null", sound_emulated=False)
    game.tick(1, False)
    mem, regs = game.memory, game.register_file
    mem[0xff50] = 1
    mem[0xffff] = 0
    mem[0xc000:0xc002] = [0x18, 0xfe]
    def run(label, hl=0):
        bank, pc = symbols[label]
        mem[0x2000] = bank
        mem[addr("hLoadedROMBank")] = bank
        mem[0xdff0:0xdff2] = [0, 0xc0]
        regs.HL = hl
        regs.A, regs.F, regs.SP, regs.PC = 0, 0, 0xdff0, pc
        for _ in range(60):
            game.tick(1, False)
            if regs.PC == 0xc000:
                return bool(regs.F & 0x10)
        raise AssertionError((label, hex(regs.PC)))
    def select(bank):
        mem[0] = 0x0a
        mem[0x6000] = 1
        mem[0x4000] = bank
    bag, header, legacy = (addr(n) for n in ("sBagWorking", "sBagSaveHeader", "sBagSavedLegacy"))
    run("BagInitialize")
    select(0)
    assert list(mem[bag:bag+4]) == [1, 0x2c, 1, 255]
    assert mem[addr("wNumBagItems")] == 1
    run("BagSave")
    assert not run("BagLoad")
    select(0)
    assert list(mem[bag:bag+4]) == [1, 0x2c, 1, 255]

    # Physical TM awards and purchases go directly into the case.
    for item in (0xfa, 0xc9, 0xe1):
        mem[addr("wCurItem")] = item
        mem[addr("wItemQuantity")] = 1
        assert run("AddItemToInventory_", addr("wNumBagItems"))
    select(0)
    counts = addr("sOriginalTMWorking")
    assert [mem[counts+i] for i in (0, 24, 49)] == [1, 1, 1]
    expanded = addr("wExpandedTMCounts")
    mem[expanded] = 2
    mem[expanded+16] = 1
    run("BuildTMCaseList")
    select(0)
    listing = addr("sTMCaseList")
    assert list(mem[listing:listing+12]) == [5, 0xc9, 1, 0xe1, 1, 0xfa, 1, 0x62, 2, 0x72, 1, 255]
    run("BagSave")
    assert not run("BagLoad")
    select(0)
    assert [mem[counts+i] for i in (0, 24, 49)] == [1, 1, 1]
    run("BagInitialize")

    # All 67 entries are displayed in number order, regardless of acquisition order.
    run("BagInitialize")
    for item in reversed(range(0xc9, 0xfb)):
        mem[addr("wCurItem")] = item
        mem[addr("wItemQuantity")] = 1
        assert run("AddItemToInventory_", addr("wNumBagItems"))
    mem[expanded:expanded+17] = [1]*17
    run("BuildTMCaseList")
    select(0)
    entries = list(mem[listing:listing+136])
    expected = list(range(0xc9, 0xfb)) + list(range(0x62, 0x73))
    assert entries[0] == 67 and entries[1:135:2] == expected
    assert entries[2:135:2] == [1]*67 and entries[135] == 255
    # The menu's banked reader can access its last entry.
    pointer = addr("wListPointer")
    mem[pointer:pointer+2] = [listing & 255, listing >> 8]
    bank, pc = symbols["BagReadListByte"]
    mem[0x2000] = bank
    mem[addr("hLoadedROMBank")] = bank
    mem[0xdff0:0xdff2] = [0, 0xc0]
    regs.D, regs.E, regs.SP, regs.PC = (listing+133) >> 8, (listing+133) & 255, 0xdff0, pc
    for _ in range(20):
        game.tick(1, False)
        if regs.PC == 0xc000:
            break
    assert regs.PC == 0xc000 and regs.A == 0x72
    run("BagInitialize")

    # Old physical TMs move out of the bag and into the matching case slots.
    select(1)
    old = [3, 0xc9, 2, 1, 4, 0xfa, 1, 255] + [0]*194
    mem[legacy:legacy+202] = old
    mem[header:header+4] = [0x42, 0x47, 1, sum(old) & 255]
    # This version of the save has no original-TM extension.
    original_header = addr("sOriginalTMHeader")
    mem[original_header:original_header+3] = [0, 0, 0]
    assert not run("BagLoad")
    select(0)
    assert list(mem[bag:bag+6]) == [2, 1, 4, 0x2c, 1, 255]
    assert mem[counts] == 2 and mem[counts+49] == 1
    run("BagInitialize")

    # Version 1 could contain 100 items. The extra slot preserves them all.
    base = [i for i in range(1, 84) if i != 0x2c] + list(range(196, 201))
    items = base + base[:100-len(base)]
    assert len(items) == 100
    old = [100] + sum(([item, 1] for item in items), []) + [255]
    select(1)
    mem[legacy:legacy+202] = old
    mem[header:header+4] = [0x42, 0x47, 1, sum(old) & 255]
    assert not run("BagLoad")
    select(0)
    assert mem[bag] == 101
    assert list(mem[bag+1:bag+201]) == old[1:201]
    assert list(mem[bag+201:bag+204]) == [0x2c, 1, 255]
    run("BagSave")
    assert not run("BagLoad")
    select(0)
    assert list(mem[bag+201:bag+204]) == [0x2c, 1, 255]
    # Loading again must not duplicate the case.
    assert not run("BagLoad")
    select(0)
    assert mem[bag] == 101
    game.stop(save=False)
    print("Starting TM CASE, v1 full-bag migration and v2 save/reload passed")


if __name__ == "__main__":
    main()
