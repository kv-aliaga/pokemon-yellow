"""Exercise linked Yellow type routines with PyBoy 2.9.

Run after make yellow or make yellow_debug:
    python tools/test_type_effectiveness.py pokeyellow
Only temporary ROM copies are opened. The expected chart follows the official
Pokémon Brilliant Diamond/Shining Pearl type chart linked in card #47.
"""
import argparse
from pathlib import Path
import shutil
import tempfile

from pyboy import PyBoy

from test_type_matchups import CHART

TYPES = ("NORMAL FIGHTING FLYING POISON GROUND ROCK BUG GHOST "
         "FIRE WATER GRASS ELECTRIC PSYCHIC_TYPE ICE DRAGON STEEL DARK FAIRY").split()
IDS = [0, 1, 2, 3, 4, 5, 7, 8, 20, 21, 22, 23, 24, 25, 26, 9, 27, 28]


def multiplier(attack, defense):
    for names, value in zip(CHART[attack], (2, 0.5, 0)):
        if defense in names.split():
            return value
    return 1


def symbols_from(path):
    symbols = {}
    for line in path.read_text().splitlines():
        try:
            location, name = line.split()
            bank, address = location.split(":")
            symbols[name] = int(bank, 16), int(address, 16)
        except ValueError:
            continue
    return symbols


def test(stem):
    symbols = symbols_from(Path(stem + ".sym"))
    with tempfile.TemporaryDirectory(prefix="yellow-types-") as directory:
        rom = Path(directory) / "test.gbc"
        shutil.copyfile(stem + ".gbc", rom)
        boy = PyBoy(str(rom), window="null", sound_emulated=False)
        try:
            boy.set_emulation_speed(0)
            boy.tick(120, render=False)
            memory, registers = boy.memory, boy.register_file

            def addr(name):
                return symbols[name][1]

            def put(name, value):
                memory[addr(name)] = value

            printed = []

            def capture_text(_):
                printed.append(registers.HL)
                sp = registers.SP
                registers.PC = memory[sp] | memory[sp + 1] << 8
                registers.SP = sp + 2

            boy.hook_register(*symbols["PrintText"], capture_text, None)

            def run(name, frames=2):
                bank, pc = symbols[name]
                memory[0xffff] = 0
                memory[0xff0f] = 0
                memory[0x2000] = bank
                memory[addr("hLoadedROMBank")] = bank
                memory[0xcafe:0xcb01] = [0xc3, 0xfe, 0xca]
                registers.SP = 0xcfe0
                memory[0xcfe0:0xcfe2] = [0xfe, 0xca]
                registers.PC = pc
                boy.tick(frames, render=False)
                assert registers.PC == 0xcafe, (name, hex(registers.PC))

            ids = dict(zip(TYPES, IDS))

            def damage(attack, first, second, turn, stab=False, base=1000):
                attacker = attack if stab else ("NORMAL" if attack != "NORMAL" else "FIRE")
                put("hWhoseTurn", turn)
                put("wPlayerMoveType", ids[attack])
                put("wEnemyMoveType", ids[attack])
                own = "wBattleMonType" if turn == 0 else "wEnemyMonType"
                target = "wEnemyMonType" if turn == 0 else "wBattleMonType"
                memory[addr(own):addr(own) + 2] = [ids[attacker], ids[attacker]]
                memory[addr(target):addr(target) + 2] = [ids[first], ids[second]]
                memory[addr("wDamage"):addr("wDamage") + 2] = [base >> 8, base & 255]
                put("wDamageMultipliers", 10)
                put("wMoveMissed", 0)
                run("AdjustDamageForMoveType")
                return (memory[addr("wDamage")] << 8) | memory[addr("wDamage") + 1]

            count = 0
            for attack in TYPES:
                for defense in TYPES:
                    expected = int(1000 * multiplier(attack, defense))
                    for turn in (0, 1):
                        actual = damage(attack, defense, defense, turn)
                        assert actual == expected, (attack, defense, turn, actual, expected)
                        count += 1
            for attack, first, second, expected in (
                ("FIRE", "GRASS", "BUG", 4000),
                ("FIRE", "WATER", "DRAGON", 250),
                ("FIRE", "GRASS", "WATER", 1000),
                ("GROUND", "FLYING", "STEEL", 0),
            ):
                for turn in (0, 1):
                    actual = damage(attack, first, second, turn)
                    assert actual == expected, (attack, first, second, turn, actual, expected)
                    count += 1
            for turn in (0, 1):
                assert damage("DARK", "PSYCHIC_TYPE", "PSYCHIC_TYPE", turn, True) == 3000
                assert damage("FIRE", "WATER", "DRAGON", turn, base=1) == 1
                assert memory[addr("wMoveMissed")] == 0
                count += 1

            fixed_count = 0
            for attack in TYPES:
                for defense in TYPES:
                    for turn in (0, 1):
                        put("hWhoseTurn", turn)
                        put("wPlayerMoveType", ids[attack])
                        put("wEnemyMoveType", ids[attack])
                        target = "wEnemyMonType" if turn == 0 else "wBattleMonType"
                        memory[addr(target):addr(target) + 2] = [ids[defense], ids[defense]]
                        put("wMoveMissed", 0)
                        put("wDamageMultipliers", 10)
                        run("CheckFixedDamageTypeImmunity")
                        immune = multiplier(attack, defense) == 0
                        assert bool(memory[addr("wMoveMissed")]) == immune, (attack, defense, turn)
                        fixed_count += 1

            ai_count = 0
            put("wTrainerClass", 0)
            for attack in TYPES:
                for i, first in enumerate(TYPES):
                    for second in TYPES[i:]:
                        put("wEnemyMoveType", ids[attack])
                        memory[addr("wBattleMonType"):addr("wBattleMonType") + 2] = [
                            ids[first], ids[second]]
                        expected = multiplier(attack, first)
                        if first != second:
                            expected *= multiplier(attack, second)
                        run("AIGetTypeEffectiveness")
                        # The engine represents 0.25× as QUARTER_EFFECTIVE = 2.
                        encoded = 2 if expected == 0.25 else int(expected * 10)
                        actual = memory[addr("wTypeEffectiveness")]
                        assert actual == encoded, (attack, first, second, actual, encoded)
                        ai_count += 1

            for value, label in (
                (40, "MegaEffectiveText"), (20, "SuperEffectiveText"),
                (10, None), (5, "NotVeryEffectiveText"), (2, "BarelyEffectiveText"),
                (0, None),
            ):
                for stab in (0, 128):
                    put("wDamageMultipliers", value | stab)
                    printed.clear()
                    run("DisplayEffectiveness")
                    expected = [] if label is None else [addr(label)]
                    assert printed == expected, (value, stab, printed, expected)

            def return_from_call(_):
                sp = registers.SP
                registers.PC = memory[sp] | memory[sp + 1] << 8
                registers.SP = sp + 2

            def zero_random(context):
                return_from_call(context)
                registers.A = 0

            # Exercise the status routine through its normal entry point.
            # Suppress presentation and force the secondary-effect chance.
            boy.hook_register(*symbols["BattleRandom"], zero_random, None)
            boy.hook_register(*symbols["PlayBattleAnimation2"], return_from_call, None)
            for turn in (0, 1):
                for first, second in (("STEEL", "STEEL"), ("WATER", "STEEL"),
                                      ("POISON", "WATER"), ("WATER", "WATER")):
                    put("hWhoseTurn", turn)
                    target = "wEnemyMonStatus" if turn == 0 else "wBattleMonStatus"
                    status2 = "wEnemyBattleStatus2" if turn == 0 else "wPlayerBattleStatus2"
                    effect = "wPlayerMoveEffect" if turn == 0 else "wEnemyMoveEffect"
                    put(status2, 0)
                    memory[addr(target):addr(target) + 3] = [0, ids[first], ids[second]]
                    put(effect, 2)  # POISON_SIDE_EFFECT1
                    run("PoisonEffect")
                    poisoned = bool(memory[addr(target)] & 8)  # PSN
                    assert poisoned == ("STEEL" not in (first, second)
                                        and "POISON" not in (first, second)), (turn, first, second)

            # WriteMonMoves uses the saved predef registers during capture.
            for level in (30, 100):
                dest = addr("wLoadedMon") + 8  # MON_MOVES
                memory[dest:dest + 4] = [0x21, 0x2c, 0, 0]  # Tackle, Bite
                memory[addr("wPredefDE"):addr("wPredefDE") + 2] = [dest >> 8, dest & 255]
                put("wCurPartySpecies", 0x20)  # MissingNo.
                put("wCurEnemyLevel", level)
                put("wLearningMovesFromDayCare", 0)
                run("WriteMonMoves")
                assert 0x2c in memory[dest:dest + 4], (level, memory[dest:dest + 4])

            # The evolution path refreshes party types from the species header.
            for species, first, second in (
                (0x20, "DARK", "DARK"), (0xad, "ELECTRIC", "STEEL"),
                (0x36, "ELECTRIC", "STEEL"), (0x04, "FAIRY", "FAIRY"),
                (0x8e, "FAIRY", "FAIRY"), (0x64, "NORMAL", "FAIRY"),
                (0x65, "NORMAL", "FAIRY"), (0x2a, "PSYCHIC_TYPE", "FAIRY"),
            ):
                dest = addr("wLoadedMon")
                memory[addr("wPredefHL"):addr("wPredefHL") + 2] = [dest >> 8, dest & 255]
                put("wPokedexNum", species)
                run("SetPartyMonTypes")
                assert memory[dest + 5:dest + 7] == [ids[first], ids[second]], species

            # Deposit and withdraw each new type through the PC transfer
            # routine, including the level/stat reconstruction on withdrawal.
            party = addr("wPartyMons")
            box = addr("wBoxMons")
            for species, first, second, move in (
                (0xad, "ELECTRIC", "STEEL", 0x0b),
                (0x04, "FAIRY", "FAIRY", 0x03),
                (0x20, "DARK", "DARK", 0x2c),
            ):
                types = [ids[first], ids[second]]
                memory[party:party + 44] = [0] * 44
                memory[party:party + 8] = [species, 0, 80, 30, 0, *types, 190]
                memory[party + 8:party + 12] = [move, 0, 0, 0]
                memory[party + 14:party + 17] = [0, 0x69, 0x78]
                memory[party + 33] = 30
                put("wPartyCount", 1)
                put("wBoxCount", 0)
                put("wCurPartySpecies", species)
                put("wWhichPokemon", 0)
                put("wMoveMonType", 1)  # PARTY_TO_BOX
                run("_MoveMon", 20)
                assert memory[box + 5:box + 7] == types
                assert memory[box + 8] == move
                put("wPartyCount", 0)  # The menu removes the source after transfer.
                put("wMoveMonType", 0)  # BOX_TO_PARTY
                run("_MoveMon", 20)
                assert memory[party + 5:party + 7] == types
                assert memory[party + 8] == move

            # Check the strings written by the move and species type displays.
            dest = addr("wTileMap") + 42
            memory[addr("wPredefHL"):addr("wPredefHL") + 2] = [dest >> 8, dest & 255]

            def encoded(name):
                return [0x80 + ord(char) - ord("A") for char in name]

            for name in ("STEEL", "DARK", "FAIRY"):
                put("wPlayerMoveType", ids[name])
                run("PrintMoveType")
                assert memory[dest:dest + len(name)] == encoded(name)
            for species, first, second in (
                (0xad, "ELECTRIC", "STEEL"), (0x20, "DARK", "DARK"),
                (0x2a, "PSYCHIC", "FAIRY"),
            ):
                put("wCurSpecies", species)
                run("PrintMonType")
                assert memory[dest:dest + len(first)] == encoded(first)
                if first != second:
                    assert memory[dest + 40:dest + 40 + len(second)] == encoded(second)
            print(f"PASS: {count} linked damage cases, {fixed_count} fixed-damage immunity cases, "
                  f"{ai_count} AI cases, 12 message cases, 8 poison cases, "
                  "2 learnset cases, 8 species type refreshes, 3 PC transfers, 6 type displays")
        finally:
            boy.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stem", nargs="?", default="pokeyellow")
    test(parser.parse_args().stem)
