#!/usr/bin/env python3
"""Exercise the compiled tutor's transactional teaching routine in PyBoy."""
import argparse
from pathlib import Path
from pyboy_test_helpers import read_symbols, start_routine_test
from check_learnset_proposal import move_ids


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    parser.add_argument("symbols", type=Path)
    args = parser.parse_args()
    symbols = read_symbols(args.symbols)
    addr = lambda name: symbols[name][1]
    game, mem, regs = start_routine_test(args.rom)

    def call():
        bank, pc = symbols["SafariZoneMoveRelearner.ValidateAndTeach"]
        mem[0x2000] = bank
        mem[addr("hLoadedROMBank")] = bank
        mem[0xdff0:0xdff2] = [0, 0xc0]
        regs.A, regs.F, regs.SP, regs.PC = 0, 0, 0xdff0, pc
        for _ in range(12):
            game.tick(1, False)
            if regs.PC == 0xc000:
                return regs.A
        raise AssertionError(hex(regs.PC))

    ids = move_ids()
    party_moves = addr("wPartyMon1Moves")
    party_pp = addr("wPartyMon1PP")
    money = addr("wPlayerMoney")
    mem[addr("wPartyCount")] = 1
    mem[addr("wPartySpecies")] = 0x99  # Bulbasaur
    mem[addr("wPartyMon1Level")] = 30
    mem[addr("wRelearnerPartyIndex")] = 0
    mem[addr("wRelearnerSpecies")] = 0x99
    mem[addr("wRelearnerLevel")] = 30
    mem[addr("wRelearnerSelectedMove")] = ids["TAKE_DOWN"]
    mem[addr("wRelearnerCandidates")] = ids["TAKE_DOWN"]
    mem[addr("wRelearnerCount")] = 1
    mem[addr("wRelearnerSelectedSlot")] = 0

    def state():
        return (list(mem[party_moves:party_moves+4]), list(mem[party_pp:party_pp+4]),
                list(mem[money:money+3]))

    mem[party_moves:party_moves+4] = [ids["TACKLE"], 0, 0, 0]
    mem[party_pp:party_pp+4] = [12, 0, 0, 0]
    mem[money:money+3] = [0, 0x20, 0]
    assert call() == 0
    moves, pp, cash = state()
    assert moves[0] == ids["TAKE_DOWN"] and pp[0] == 20 and cash == [0, 0x10, 0]

    # Insufficient money, duplicate move, protected HM and stale selection.
    for old, selected, candidate, cash in [
        (ids["TACKLE"], ids["TAKE_DOWN"], ids["TAKE_DOWN"], [0, 9, 0x99]),
        (ids["TAKE_DOWN"], ids["TAKE_DOWN"], ids["TAKE_DOWN"], [0, 0x20, 0]),
        (ids["CUT"], ids["TAKE_DOWN"], ids["TAKE_DOWN"], [0, 0x20, 0]),
        (ids["TACKLE"], ids["TAKE_DOWN"], ids["GROWL"], [0, 0x20, 0]),
    ]:
        mem[party_moves:party_moves+4] = [old, 0, 0, 0]
        mem[party_pp:party_pp+4] = [0xc5, 0, 0, 0]
        mem[money:money+3] = cash
        mem[addr("wRelearnerSelectedMove")] = selected
        mem[addr("wRelearnerCandidates")] = candidate
        before = state()
        assert call() != 0
        assert state() == before
    game.stop(save=False)
    print("Tutor transaction: success, PP, ¥1000 debit and four rejection paths passed")


if __name__ == "__main__":
    main()
