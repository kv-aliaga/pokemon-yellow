#!/usr/bin/env python3
"""Exercise the compiled purchase commit and money comparison with simulated UI."""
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
    stopped = []
    def ret(_):
        sp = regs.SP
        regs.PC = mem[sp] | (mem[sp+1] << 8)
        regs.SP = (sp+2) & 0xffff
    def stop(reason):
        def hook(_):
            stopped.append(reason)
            regs.PC = 0xc000
        return hook
    game.hook_register(*symbols["DisplayTextBoxID"], ret, None)
    game.hook_register(*symbols["PlaySoundWaitForCurrent"], stop("paid"), None)
    game.hook_register(*symbols["DisplayPokemartDialogue_.bagFull"], stop("full"), None)
    def run(label, returning=True):
        bank, pc = symbols[label]
        mem[0x2000] = bank
        mem[addr("hLoadedROMBank")] = bank
        mem[0xdff0:0xdff2] = [0, 0xc0]
        regs.A, regs.F, regs.SP, regs.PC = 0, 0, 0xdff0, pc
        for _ in range(60):
            game.tick(1, False)
            if regs.PC == 0xc000:
                return
        raise AssertionError(("purchase stalled", hex(regs.PC)))
    run("BagInitialize")
    counts, cash, price = (addr(x) for x in ("wExpandedTMCounts", "wPlayerMoney", "hMoney"))
    mem[counts:counts+17] = [0]*17
    mem[addr("wCurItem")] = 0x62
    mem[addr("wItemQuantity")] = 2
    mem[cash:cash+3] = [0, 0x50, 0]
    mem[price:price+3] = [0, 0x20, 0]
    run("DisplayPokemartDialogue_.isThereEnoughMoney")
    assert not regs.F & 0x10
    run("DisplayPokemartDialogue_.buyExpandedTM")
    assert stopped == ["paid"]
    assert mem[counts] == 2 and list(mem[cash:cash+3]) == [0, 0x30, 0]
    mem[0] = 0x0a
    mem[0x6000] = 1
    mem[0x4000] = 0
    # The working bag lives in SRAM bank 0 in this build.
    assert mem[addr("sBagWorking")] == 1
    assert mem[addr("sBagWorking") + 1] == 0x2c
    mem[addr("wCurItem")] = 0x62
    mem[addr("wItemQuantity")] = 1
    mem[price:price+3] = [0, 0x10, 0]
    run("DisplayPokemartDialogue_.buyExpandedTM")
    assert stopped == ["paid", "paid"] and mem[counts] == 3
    assert list(mem[cash:cash+3]) == [0, 0x20, 0]
    mem[price:price+3] = [0, 0x20, 1]
    run("DisplayPokemartDialogue_.isThereEnoughMoney")
    assert regs.F & 0x10 and mem[counts] == 3
    # Check the actual shop gates and appended stock in the compiled ROM.
    maps = {name: i for i, name in enumerate(re.findall(
        r"^\s*map_const (\w+),", Path("constants/map_constants.asm").read_text(), re.M))}
    badges, current_map, items = (addr(x) for x in ("wObtainedBadges", "wCurMap", "wItemList"))
    pointer = addr("wItemListPointer")
    clerk = addr("CeladonMart2FClerk2Text") + 1
    def stock(map_name, badge, expected):
        mem[current_map], mem[badges] = maps[map_name], badge
        mem[pointer:pointer+2] = [clerk & 255, clerk >> 8]
        mem[items:items+2] = [0, 255]
        run("AddShopTMs")
        assert [mem[items+1+i] for i in range(mem[items])] == expected, map_name
    stock("PEWTER_MART", 0, [])
    stock("PEWTER_MART", 1, list(range(0xc9, 0xd1)) + list(range(0x62, 0x66)))
    stock("CERULEAN_MART", 0, [])
    stock("CERULEAN_MART", 2, list(range(0xd1, 0xd9)) + list(range(0x66, 0x6a)))
    stock("VERMILION_MART", 2, [])
    # Give the bag Cut, then check both sides of the Cascade gate.
    mem[0] = 0x0a
    mem[0x6000] = 1
    mem[0x4000] = 0
    bag = addr("sBagWorking")
    mem[bag:bag+5] = [1, 0xc4, 1, 255, 0]
    mem[addr("wNumBagItems")] = 1
    stock("VERMILION_MART", 0, [])
    stock("VERMILION_MART", 2, list(range(0xd9, 0xe1)) + list(range(0x6a, 0x6e)))
    stock("CELADON_MART_2F", 0, list(range(0xe1, 0xe9)) + list(range(0x6e, 0x73)))
    stock("INDIGO_PLATEAU_LOBBY", 254, [])
    stock("INDIGO_PLATEAU_LOBBY", 255, list(range(0xe9, 0xfb)))
    # A full bag containing the starting case does not block virtual TMs.
    mem[0] = 0x0a
    mem[0x6000] = 1
    mem[0x4000] = 0
    bag = addr("sBagWorking")
    mem[bag] = 101
    mem[bag+1:bag+205] = [0x2c, 1] + [1, 99]*100 + [0xff, 0]
    mem[addr("wNumBagItems")] = 101
    mem[addr("wCurItem")] = 0x63
    mem[addr("wItemQuantity")] = 1
    mem[price:price+3] = [0, 0x10, 0]
    run("DisplayPokemartDialogue_.buyExpandedTM")
    assert stopped[-1] == "paid" and mem[counts+1] == 1
    assert list(mem[cash:cash+3]) == [0, 0x10, 0]
    assert mem[bag] == 101 and mem[bag+1] == 0x2c
    game.stop(save=False)
    print("TM purchase: starting case, repeated purchase, debit, insufficient funds and full bag passed with simulated UI")


if __name__ == "__main__":
    main()
