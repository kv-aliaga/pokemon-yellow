#!/usr/bin/env python3
"""Exercise compiled story teams, starter identity, progression and stone dispatch.

Uses PyBoy. UI, sound and evolution animation are intercepted for dispatch tests.
The supplied ROM and symbol file must come from the same build.
"""
import argparse
from pathlib import Path
from pyboy_test_helpers import read_symbols, start_routine_test, run_routine


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    parser.add_argument("symbols", type=Path)
    args = parser.parse_args()
    symbols = read_symbols(args.symbols)
    rom = args.rom.read_bytes()
    game, mem, regs = start_routine_test(args.rom)
    addr = lambda name: symbols[name][1]

    def put(name, value):
        mem[addr(name)] = value

    def get(name):
        return mem[addr(name)]

    def run(name):
        run_routine(game, symbols, name, 120)
        return bool(regs.F & 0x10)

    def rom_at(bank, address, length):
        offset = address if bank == 0 else bank * 0x4000 + address - 0x4000
        return rom[offset:offset + length]

    def ret(carry=False):
        sp = regs.SP
        regs.PC = mem[sp] | mem[sp + 1] << 8
        regs.SP = (sp + 2) & 0xffff
        regs.F = (regs.F & ~0x10) | (0x10 if carry else 0)

    def skip(_):
        ret()

    try:
        # Read every table entry from the linked ROM and compare all six slots,
        # levels, moves and PP against the party actually constructed by the engine.
        bank, table = symbols["StoryTrainerTeams"]
        moves_bank, moves_addr = symbols["Moves"]
        entries = []
        while True:
            row = rom_at(bank, table, 5)
            if row[0] == 0:
                break
            entries.append((row[0], int.from_bytes(row[1:3], "little"),
                            int.from_bytes(row[3:5], "little")))
            table += 5
        cases = []
        for trainer, first, repeat in entries:
            cases.extend([(trainer, 0, first, None), (trainer, 1, repeat, None)])
        blue_bank, blue_table = symbols["StoryBlueTeams"]
        for starter in (1, 2, 3):
            pointer = int.from_bytes(rom_at(blue_bank, blue_table + (starter - 1) * 2, 2), "little")
            cases.append((0x2b, 1, pointer, starter))  # RIVAL3 in Viridian Gym
        cases.append((0x1d, 0, symbols["StoryGiovanniViridian"][1], None))
        stride = addr("wEnemyMon2") - addr("wEnemyMons")
        for trainer, league, pointer, starter in cases:
            put("wTrainerClass", trainer)
            put("wElite4Flags", league)
            put("wCurMap", 0x2d if starter or trainer == 0x1d else 0)
            if starter:
                put("wRivalStarter", starter)
            put("wEnemyPartyCount", 0)
            assert run("TryLoadStoryTrainer"), (trainer, league)
            count = rom_at(bank, pointer, 1)[0]
            assert get("wEnemyPartyCount") == count
            for i in range(count):
                record = rom_at(bank, pointer + 1 + 6 * i, 6)
                mon = addr("wEnemyMons") + stride * i
                assert mem[mon] == record[1], (trainer, league, i, "species")
                assert mem[mon + 33] == record[0], (trainer, league, i, "level")
                assert bytes(mem[mon + 8:mon + 12]) == record[2:], (trainer, league, i, "moves")
                expected_pp = bytes(rom_at(moves_bank, moves_addr + (move - 1) * 6 + 5, 1)[0]
                                    if move else 0 for move in record[2:])
                assert bytes(mem[mon + 29:mon + 33]) == expected_pp, (trainer, league, i, "PP")
        print(f"{len(cases)} story team variants: species, levels, moves and PP passed")

        # The Viridian form has its own base stats and sprite, while ordinary
        # Mewtwo continues to use its original header.
        put("wCurSpecies", 0x9c)
        run("GetMonHeader")
        header = addr("wMonHeader")
        assert list(mem[header + 1:header + 6]) == [106, 110, 180, 70, 130]
        assert list(mem[header + 6:header + 8]) == [0x18, 0x09]
        assert int.from_bytes(bytes(mem[header + 11:header + 13]), "little") == symbols["ArmoredMewtwoPic"][1]
        put("wCurPartySpecies", 0x9c)
        run("GetMonSpriteBank")
        assert regs.B == symbols["ArmoredMewtwoPic"][0]
        regs.HL = addr("wMonHFrontSprite") - header
        run("UncompressMonSprite")
        assert (get("wSpriteWidth"), get("wSpriteHeight")) == (56, 56)
        put("wCurSpecies", 0x83)  # MEWTWO
        run("GetMonHeader")
        assert list(mem[header + 1:header + 6]) == [106, 110, 90, 130, 154]
        print("Armored Mewtwo and normal Mewtwo headers passed")

        # Identity follows swaps and compaction and is cleared on removal.
        run("InitializeStarterIdentity")
        put("wPartyCount", 3)
        species = addr("wPartySpecies")
        mem[species:species + 4] = [0x54, 0x54, 0x55, 0xff]
        put("wWhichPokemon", 0)
        assert run("CheckStarterParty")
        put("wWhichPokemon", 1)
        assert not run("CheckStarterParty")
        put("wMenuItemToSwap", 1)
        put("wCurrentMenuItem", 2)
        run("SwapStarterIdentity")
        assert get("wStarterIndex") == 2
        put("wRemoveMonFromBox", 0)
        put("wWhichPokemon", 0)
        run("RemoveStarterIdentity")
        assert get("wStarterIndex") == 1
        put("wWhichPokemon", 1)
        run("RemoveStarterIdentity")
        assert get("wStarterLocation") == 0
        run("InitializeStarterIdentity")
        put("wStarterIndex", 2)
        put("wStarterBox", 3)
        run("SaveStarterIdentity")
        for name in ("wStarterLocation", "wStarterIndex", "wStarterBox"):
            put(name, 0)
        run("LoadStarterIdentity")
        assert [get(n) for n in ("wStarterLocation", "wStarterIndex", "wStarterBox")] == [1, 2, 3]

        # Execute actual deposit, withdrawal and daycare transfers.
        party = addr("wPartyMons")
        mem[party:party + 88] = [0] * 88
        mem[party] = 0x54
        mem[party + 33] = 20
        put("wPartyCount", 2)
        mem[species:species + 3] = [0x54, 0x55, 0xff]
        put("wBoxCount", 0)
        put("wCurrentBoxNum", 0)
        put("wWhichPokemon", 0)
        run("InitializeStarterIdentity")
        put("wMoveMonType", 1)  # party to box
        run("_MoveMon")
        assert (get("wStarterLocation"), get("wStarterIndex")) == (2, 0)
        put("wRemoveMonFromBox", 0)
        put("wWhichPokemon", 0)
        run("_RemovePokemon")
        put("wMoveMonType", 0)  # box to party
        put("wCurPartySpecies", 0x54)
        run("_MoveMon")
        assert (get("wStarterLocation"), get("wStarterIndex")) == (1, 1)
        put("wRemoveMonFromBox", 1)
        put("wWhichPokemon", 0)
        run("_RemovePokemon")
        put("wMoveMonType", 3)  # party to daycare
        put("wWhichPokemon", 1)
        run("_MoveMon")
        assert get("wStarterLocation") == 3
        put("wRemoveMonFromBox", 0)
        put("wWhichPokemon", 1)
        run("_RemovePokemon")
        put("wMoveMonType", 2)  # daycare to party
        run("_MoveMon")
        assert (get("wStarterLocation"), get("wStarterIndex")) == (1, 1)
        print("Compiled box and daycare transfers passed")

        # Surf follows the marked Raichu, while the Pikachu minigame stays species-specific.
        run("InitializeStarterIdentity")
        mem[species:species + 3] = [0x55, 0x54, 0xff]
        mem[party] = 0x55
        mem[party + 1:party + 3] = [0, 10]
        mem[addr("wPartyMon1Moves"):addr("wPartyMon1Moves") + 4] = [0, 0, 0, 57]  # Surf
        put("wPikachuSpawnStateFlags", 0)
        assert run("IsStarterRaichuSurfing")
        assert run("CheckStarterAliveAndSurf")
        assert get("wPikachuSpawnStateFlags") & 0x40
        assert not run("IsSurfingStarterPikachu")
        mem[party + 1:party + 3] = [0, 0]
        assert not run("IsStarterRaichuSurfing")
        mem[party + 1:party + 3] = [0, 10]
        put("wStarterIndex", 1)
        assert not run("IsStarterRaichuSurfing")
        put("wStarterIndex", 0)
        print("Raichu Surf and minigame species checks passed")

        # The reaction voice selects the evolved species cry for the marked individual.
        voices = []
        def species_cry(_):
            voices.append(("species", regs.A))
            ret()
        def sampled_cry(_):
            voices.append(("sample", regs.E))
            ret()
        game.hook_register(*symbols["PlayCry"], species_cry, None)
        game.hook_register(*symbols["PlayPikachuSoundClip"], sampled_cry, None)
        regs.E = 2
        run("PlayStarterReactionSound")
        mem[species] = 0x54
        regs.E = 2
        run("PlayStarterReactionSound")
        assert voices == [("species", 0x55), ("sample", 2)], voices
        game.hook_deregister(*symbols["PlayCry"])
        game.hook_deregister(*symbols["PlayPikachuSoundClip"])
        print("Reaction cry selection passed")

        # Legacy recovery must distinguish one candidate from two with the same OT.
        event = addr("wEventFlags")
        mem[event:event + 0x140] = [255] * 0x140
        put("wCurrentBoxNum", 0)
        put("wBoxCount", 0)
        put("wDayCareInUse", 0)
        put("wPartyCount", 2)
        name = [0x80, 0x81, 0x50] + [0x50] * 8
        mem[addr("wPlayerName"):addr("wPlayerName") + 11] = name
        mem[addr("wPlayerID"):addr("wPlayerID") + 2] = [0x12, 0x34]
        for i in range(2):
            mon = addr("wPartyMons") + i * (addr("wPartyMon2") - addr("wPartyMons"))
            mem[mon] = 0x54 if i == 0 else 0x55
            mem[mon + 12:mon + 14] = [0x12, 0x34 if i == 0 else 0x35]
            ot = addr("wPartyMonOT") + i * 11
            mem[ot:ot + 11] = name
        put("wStarterLocation", 0)
        run("RecoverStarterIdentity")
        assert get("wStarterLocation") == 1 and get("wStarterIndex") == 0
        mon = addr("wPartyMon2")
        mem[mon + 12:mon + 14] = [0x12, 0x34]
        put("wStarterLocation", 0)
        run("RecoverStarterIdentity")
        assert get("wStarterLocation") == 0
        print("Identity, swap, removal, SRAM roundtrip and legacy ambiguity passed")

        # Run the actual Hall of Fame flag logic up to the subsequent rearm work.
        for label in ("Delay3", "HallOfFamePC"):
            game.hook_register(*symbols[label], skip, None)
        def stop(_):
            regs.PC = 0xc000
        game.hook_register(*symbols["HallOfFameRearmUncaughtLegendaries"], stop, None)
        for league, mask, unlocked in [(0, 0, False), (1, 0x7f, False),
                                       (1, 0xff, True), (1, 0, True)]:
            base = event + 0x9f2 // 8
            mem[base:base + 3] = [0, 0, 0]
            for i in range(8):
                if mask & (1 << i):
                    bit = 0x9f2 + i
                    pos = event + bit // 8
                    mem[pos] = mem[pos] | (1 << (bit % 8))
            # Preserve an already-unlocked state on the final pass.
            if mask == 0 and league and unlocked:
                bit = 0x9fb
                pos = event + bit // 8
                mem[pos] = mem[pos] | (1 << (bit % 8))
            put("wElite4Flags", league)
            run("HallOfFameResetEventsAndSaveScript")
            bit = 0x9fb
            assert bool(mem[event + bit // 8] & (1 << (bit % 8))) == unlocked
            if league:
                for bit in range(0x9f2, 0x9fa):
                    assert not mem[event + bit // 8] & (1 << (bit % 8))
            assert get("wElite4Flags") & 1
        print("First League, partial/full cycle and permanent unlock passed")

        # Exercise the real stone dispatcher with menu, sound and evolution UI stubbed.
        events = []
        selection = {}
        def menu(_):
            put("wCurPartySpecies", selection["species"])
            put("wWhichPokemon", selection["slot"])
            ret(selection["cancel"])
        def choice(_):
            put("wCurrentMenuItem", selection["answer"])
            ret()
        def mark(label):
            def callback(_):
                events.append(label)
                ret()
            return callback
        for label in ("PrintText", "PlayPikachuSoundClip", "PlaySoundWaitForCurrent",
                      "WaitForSoundToFinish"):
            game.hook_register(*symbols[label], skip, None)
        game.hook_register(*symbols["DisplayPartyMenu"], menu, None)
        game.hook_register(*symbols["YesNoChoice"], choice, None)
        for label in ("TryEvolvingMon", "RemoveItemFromInventory", "ItemUseNoEffect"):
            game.hook_register(*symbols[label], mark(label), None)
        mem[species:species + 3] = [0x54, 0x54, 0xff]
        put("wStarterLocation", 1)
        put("wStarterIndex", 0)
        for label, slot, answer, cancel, item, expected in [
            ("accept", 0, 0, False, 0x32, ["TryEvolvingMon", "RemoveItemFromInventory"]),
            ("refuse", 0, 1, False, 0x32, []),
            ("other", 1, 0, False, 0x32, ["ItemUseNoEffect"]),
            ("cancel", 0, 0, True, 0x32, []),
            ("Thunder starter", 0, 0, False, 0x21, []),
            ("Thunder other", 1, 0, False, 0x21, ["TryEvolvingMon", "RemoveItemFromInventory"]),
        ]:
            selection.update(species=0x54, slot=slot, answer=answer, cancel=cancel)
            events.clear()
            put("wCurItem", item)
            put("wIsInBattle", 0)
            put("wForceEvolution", 0)
            run("ItemUseEvoStone")
            assert events == expected, (label, events)
        print("Stone accept, refusal, invalid target, cancel and Thunder Stone dispatch passed")
        game.hook_deregister(*symbols["TryEvolvingMon"])
        def cancel_animation(_):
            events.append("TryEvolvingMon")
            put("wEvoCancelled", 1)
            ret()
        game.hook_register(*symbols["TryEvolvingMon"], cancel_animation, None)
        selection.update(species=0x54, slot=0, answer=0, cancel=False)
        events.clear()
        put("wCurItem", 0x32)
        run("ItemUseEvoStone")
        assert events == ["TryEvolvingMon"], events
        put("wEvoCancelled", 0)
        print("Cancelling the evolution animation preserves the stone")
        # The lost-battle branch must leave both victory and reward unset.
        for bit in (0x9fa, 0x9fc):
            pos = event + bit // 8
            mem[pos] = mem[pos] & ~(1 << (bit % 8))
        put("wIsInBattle", 0xff)  # LOST_BATTLE
        run("IndigoPlateauKavhsaoEndBattle")
        for bit in (0x9fa, 0x9fc):
            assert not mem[event + bit // 8] & (1 << (bit % 8))
        put("wIsInBattle", 0)
        print("Kavhsao loss leaves victory and reward available for retry")
        # Reward delivery can be retried after a full bag and is issued once.
        received_bit = 0x9fc
        received_byte = event + received_bit // 8
        received_mask = 1 << (received_bit % 8)
        mem[received_byte] = mem[received_byte] & ~received_mask
        attempts = []
        capacity = [False]
        def give_item(_):
            attempts.append((regs.B, regs.C))
            ret(capacity[0])
        game.hook_register(*symbols["GiveItem"], give_item, None)
        run("IndigoPlateauGiveStone")
        assert not mem[received_byte] & received_mask
        capacity[0] = True
        run("IndigoPlateauGiveStone")
        assert mem[received_byte] & received_mask
        run("IndigoPlateauGiveStone")
        assert attempts == [(0x32, 1), (0x32, 1)]
        game.hook_deregister(*symbols["GiveItem"])
        print("Kavhsao full-bag retry and single reward delivery passed")

        # Run the actual evolution engine with only presentation intercepted.
        for label in ("TryEvolvingMon", "RemoveItemFromInventory", "ItemUseNoEffect"):
            game.hook_deregister(*symbols[label])
        put("wEnemyPartyCount", 0)
        put("wMonDataLocation", 1)
        put("wCurPartySpecies", 0x54)
        put("wCurEnemyLevel", 20)
        run("AddPartyMon")
        mem[party:party + 44] = mem[addr("wEnemyMons"):addr("wEnemyMons") + 44]
        mem[species:species + 2] = [0x54, 0xff]
        put("wPartyCount", 1)
        nick = addr("wPartyMonNicks")
        mem[nick:nick + 11] = [0x80, 0x50] + [0x50] * 9
        original = bytes(mem[party + 12:party + 14]) + bytes(mem[party + 27:party + 29])
        for label in ("EvolveMon", "PrintText_NoCreatingTextBox", "ClearScreenArea",
                      "ClearSprites", "ClearScreen", "RenameEvolvedMon",
                      "Evolution_ReloadTilesetTilePatterns", "PlayDefaultMusic", "DelayFrames"):
            game.hook_register(*symbols[label], skip, None)
        learned = []
        def learn(_):
            learned.append(True)
            ret()
        game.hook_register(*symbols["LearnMoveFromLevelUp"], learn, None)
        run("InitializeStarterIdentity")
        put("wCurItem", 0x32)
        put("wWhichPokemon", 0)
        put("wForceEvolution", 1)
        put("wIsInBattle", 0)
        run("TryEvolvingMon")
        assert get("wPartySpecies") == 0x55 and mem[party] == 0x55
        assert bytes(mem[party + 12:party + 14]) + bytes(mem[party + 27:party + 29]) == original
        assert learned == [True] and get("wStarterLocation") == 1
        print("Evolution engine updated species and invoked learning; OT and DVs preserved")
    finally:
        game.stop(save=False)


if __name__ == "__main__":
    main()
