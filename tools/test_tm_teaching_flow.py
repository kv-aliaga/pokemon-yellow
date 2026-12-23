#!/usr/bin/env python3
"""Run the real TM teaching code with UI choices supplied by PyBoy hooks."""
import argparse
from pathlib import Path
import re
from pyboy import PyBoy
from check_learnset_proposal import move_ids, source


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
    choices = []
    party_cancel = False
    species = 0
    ids = move_ids()
    dex, mapping, _, asm = source()
    ptrs = re.findall(r"^\s*dw (\w+)EvosMoves", asm.split("EvosMovesPointerTable:")[1].split("assert_table_length")[0], re.M)
    rattata = ptrs.index(mapping[dex[18]]) + 1
    bulbasaur = ptrs.index(mapping[dex[0]]) + 1

    def ret():
        sp = regs.SP
        regs.PC = mem[sp] | (mem[sp+1] << 8)
        regs.SP = (sp + 2) & 0xffff

    def skip_text(_):
        ret()

    def choice(_):
        mem[addr("wCurrentMenuItem")] = choices.pop(0) if choices else 0
        regs.F = 0
        ret()

    def party(_):
        mem[addr("wWhichPokemon")] = 0
        mem[addr("wCurPartySpecies")] = species
        regs.F = 0x10 if party_cancel else 0
        ret()

    for label, callback in [("PrintText", skip_text), ("DisplayTextBoxID", choice),
                            ("DisplayPartyMenu", party), ("DelayFrame", skip_text), ("PlaySoundWaitForCurrent", skip_text)]:
        game.hook_register(*symbols[label], callback, None)

    def run():
        bank, pc = symbols["ItemUseTMHM"]
        mem[0x2000] = bank
        mem[addr("hLoadedROMBank")] = bank
        mem[0xdff0:0xdff2] = [0, 0xc0]
        regs.A, regs.F, regs.SP, regs.PC = 0, 0, 0xdff0, pc
        for _ in range(90):
            game.tick(1, False)
            if regs.PC == 0xc000:
                return
        raise AssertionError(("TM flow stalled", hex(regs.PC)))

    moves, pp, counts = (addr(n) for n in ("wPartyMon1Moves", "wPartyMon1PP", "wExpandedTMCounts"))
    mem[addr("wIsInBattle")] = 0
    mem[addr("wPartyCount")] = 1
    mem[addr("wCurItem")] = 0x62
    mem[counts:counts+17] = [2] + [0]*16
    mem[moves:moves+4] = [ids["TACKLE"], 0, 0, 0]
    mem[pp:pp+4] = [12, 0, 0, 0]
    species = rattata
    mem[addr("wPartySpecies")] = species
    run()
    assert list(mem[moves:moves+4]) == [ids["TACKLE"], ids["CRUSH_CLAW"], 0, 0]
    assert mem[pp+1] == 10 and mem[counts] == 1, (mem[pp+1], mem[counts])

    # Original TM01 remains in the bag and teaches its original move.
    species = ptrs.index(mapping[dex[3]]) + 1  # Charmander
    mem[addr("wPartySpecies")] = species
    mem[addr("wCurItem")] = 0xc9
    mem[moves:moves+4] = [ids["TACKLE"], 0, 0, 0]
    mem[pp:pp+4] = [12, 0, 0, 0]
    run()
    assert list(mem[moves:moves+4]) == [ids["TACKLE"], ids["MEGA_PUNCH"], 0, 0]
    assert mem[pp+1] == 20 and mem[counts] == 1

    # Decline the initial offer, then cancel the party selection.
    for cancel, answer in [(False, 1), (True, 0)]:
        mem[addr("wCurItem")] = 0x62
        mem[moves:moves+4] = [ids["TACKLE"], 0, 0, 0]
        mem[pp:pp+4] = [12, 0, 0, 0]
        party_cancel = cancel
        choices[:] = [answer]
        run()
        assert list(mem[moves:moves+4]) == [ids["TACKLE"], 0, 0, 0]
        assert list(mem[pp:pp+4]) == [12, 0, 0, 0] and mem[counts] == 1
    # An incompatible Pokémon returns to selection; cancel that selection.
    species = bulbasaur
    mem[addr("wPartySpecies")] = species
    mem[addr("wCurItem")] = 0x62
    calls = [0]
    original_party = party
    game.hook_deregister(*symbols["DisplayPartyMenu"])
    def incompatible_then_cancel(ctx):
        calls[0] += 1
        nonlocal party_cancel
        party_cancel = calls[0] > 1
        original_party(ctx)
    game.hook_register(*symbols["DisplayPartyMenu"], incompatible_then_cancel, None)
    choices[:] = [0]
    run()
    assert calls[0] == 2 and mem[counts] == 1
    assert list(mem[moves:moves+4]) == [ids["TACKLE"], 0, 0, 0]
    game.stop(save=False)
    print("TM teaching, PP, consumption, refusal, party cancel and incompatibility passed with simulated UI")


if __name__ == "__main__":
    main()
