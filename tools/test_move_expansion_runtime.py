#!/usr/bin/env python3
"""Exercise ROM routines in PyBoy. Requires pyboy and matching ROM/symbols."""
import argparse
import csv
import re
from pathlib import Path
from pyboy import PyBoy

ROOT = Path(__file__).resolve().parents[1]


def read_symbols(path):
    result = {}
    for line in path.read_text().splitlines():
        match = re.match(r"([\da-fA-F]+):([\da-fA-F]+) (\w+)$", line)
        if match:
            result[match[3]] = (int(match[1], 16), int(match[2], 16))
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    parser.add_argument("symbols", type=Path)
    args = parser.parse_args()
    symbols = read_symbols(args.symbols)
    rom = args.rom.read_bytes()
    rows = list(csv.DictReader((ROOT/"docs/features/move-expansion/moves-reviewed.csv").open()))
    game = PyBoy(str(args.rom), window="null", sound_emulated=False)
    game.tick(1, False)
    game.memory[0xff50] = 1  # unmap the boot ROM before calling cartridge routines
    game.memory[0xffff] = 0
    game.memory[0xc000:0xc002] = [0x18, 0xfe]  # stop in a WRAM loop after return
    regs = game.register_file

    def call(label, a=0):
        bank, address = symbols[label]
        selected = bank or 1
        game.memory[0x2000] = selected
        game.memory[symbols["hLoadedROMBank"][1]] = selected
        game.memory[0xdff0:0xdff2] = [0x00, 0xc0]
        regs.A, regs.F, regs.SP, regs.PC = a, 0, 0xdff0, address
        for _ in range(20):
            game.tick(1, False)
            if regs.PC == 0xc000:
                break
        assert regs.PC == 0xc000, (label, hex(regs.PC))
        return regs.A

    def address(label):
        return symbols[label][1]

    def write(label, value):
        game.memory[address(label)] = value

    def rom_bytes(label, length):
        bank, addr = symbols[label]
        start = bank * 0x4000 + addr - (0x4000 if bank else 0)
        return rom[start:start+length]

    def decode(raw):
        chars = []
        for byte in raw:
            if byte == 0x50:
                return "".join(chars)
            if 0x80 <= byte <= 0x99:
                chars.append(chr(byte - 0x80 + ord("A")))
            elif byte == 0x7f:
                chars.append(" ")
            else:
                raise AssertionError(f"Unexpected character {byte:02x}")
        raise AssertionError("Missing terminator")

    names = re.findall(r'^\s*li "([^"]+)"', (ROOT/"data/moves/names.asm").read_text(), re.M)
    move_data = rom_bytes("Moves", 241 * 6)
    animations = rom_bytes("ExpansionMoveAnimations", 76)
    effects = {}
    index = 0
    for line in (ROOT/"constants/move_effect_constants.asm").read_text().splitlines():
        match = re.match(r"\s*const(?:\s+(\w+))?\s*(?:;|$)", line)
        if match:
            if match[1]:
                effects[match[1]] = index
            index += 1
        elif re.match(r"\s*const_skip\b", line):
            index += 1
    types = dict(zip(
        ("NORMAL", "FIGHTING", "FLYING", "POISON", "GROUND", "ROCK", "BUG",
         "GHOST", "STEEL", "FIRE", "WATER", "GRASS", "ELECTRIC", "PSYCHIC_TYPE",
         "ICE", "DRAGON", "DARK", "FAIRY"),
        (0, 1, 2, 3, 4, 5, 7, 8, 9, *range(20, 29)),
    ))
    for row in rows:
        move_id = int(row["id"])
        priority = int(row["priority"])
        actual = call("GetMovePriority", move_id)
        assert actual == (7 if priority == 1 else 0 if priority == -6 else 6), row
        game.memory[symbols["wNamedObjectIndex"][1]] = move_id
        call("GetMoveName")
        start = symbols["wNameBuffer"][1]
        assert decode(game.memory[start:start+20]) == names[move_id-1], row
        record = move_data[(move_id-1)*6:move_id*6]
        typ = types[row["type"]]
        power = int(row["power"])
        category = "status" if not power else "special" if typ >= 20 else "physical"
        assert row["category"] == category, row
        assert list(record) == [move_id, effects[row["engine_effect"]], power, typ,
                                int(row["accuracy"]) * 255 // 100, int(row["pp"])], row
        assert call("TranslateExpansionAnimation", move_id) == animations[move_id-166]
        assert 1 <= animations[move_id-166] <= 165
        for turn, prefix in ((0, "Player"), (1, "Enemy")):
            write("hWhoseTurn", turn)
            write(f"w{prefix}MoveEffect", record[1])
            write(f"w{prefix}MovePower", record[2])
            write(f"w{prefix}MoveType", record[3])
            write("wBattleMonStatus" if not turn else "wEnemyMonStatus", 0)
            write(f"w{prefix}Charged", 0)
            call("ExpansionMovePower_")
            assert regs.D == record[2], (row, turn, regs.D)

    # Facade, Charge and the weather modifiers on both sides.
    for turn, prefix in ((0, "Player"), (1, "Enemy")):
        write("hWhoseTurn", turn)
        facade = move_data[166*6:167*6]
        write(f"w{prefix}MoveEffect", facade[1])
        write(f"w{prefix}MovePower", facade[2])
        write(f"w{prefix}MoveType", facade[3])
        write("wBattleMonStatus" if not turn else "wEnemyMonStatus", 1 << 4)
        call("ExpansionMovePower_")
        assert regs.D == 140
        write("wBattleMonStatus" if not turn else "wEnemyMonStatus", 0)
        write(f"w{prefix}MoveEffect", 0)
        write(f"w{prefix}MovePower", 65)
        write(f"w{prefix}MoveType", 23)
        write(f"w{prefix}Charged", 1)
        call("ExpansionMovePower_")
        assert regs.D == 130 and game.memory[address(f"w{prefix}Charged")] == 0
        for weather, move_type, expected in ((1, 20, 50), (1, 21, 150), (0, 23, 33)):
            write("wMoveWeather", weather)
            write("wMudSportTurns", 1 if weather == 0 else 0)
            write(f"w{prefix}MoveType", move_type)
            game.memory[address("wDamage"):address("wDamage")+2] = [0, 100]
            call("ExpansionWeatherDamage_")
            actual = int.from_bytes(bytes(game.memory[address("wDamage"):address("wDamage")+2]), "big")
            assert actual == expected, (turn, weather, move_type, actual)

    # Twister doubles against Fly while the target is airborne, on either side.
    for turn, attacker, target in ((0, "Player", "Enemy"), (1, "Enemy", "Player")):
        write("hWhoseTurn", turn)
        write(f"w{attacker}MoveNum", 225)
        write(f"w{attacker}MovePower", 40)
        write(f"w{target}MoveNum", 19)  # Fly
        write(f"w{target}BattleStatus1", 1 << 6)
        call("ExpansionMovePower_")
        assert regs.D == 80, (turn, regs.D)
        write(f"w{target}MoveNum", 91)  # Dig
        call("ExpansionMovePower_")
        assert regs.D == 40, (turn, regs.D)
        write(f"w{target}MoveNum", 19)
        write(f"w{target}BattleStatus1", 0)
        call("ExpansionMovePower_")
        assert regs.D == 40, (turn, regs.D)

    # Execute the TM mapping and species tutor candidate builders.
    tms = rom_bytes("TechnicalMachines", 55)
    for slot, expected in enumerate(tms, 1):
        write("wTempTMHM", slot)
        call("TMToMove")
        assert game.memory[address("wTempTMHM")] == expected

    # Compare the actual compatibility routine with each compiled species'
    # learnset bitfield for every TM and HM.
    order = rom_bytes("PokedexOrder", 190)
    headers = rom_bytes("BaseStats", 151 * 28)
    learnset_offset = address("wMonHLearnset") - address("wMonHeader")
    seen = set()
    for species, dex in enumerate(order, 1):
        if not 1 <= dex <= 151:
            continue
        seen.add(dex)
        bits = headers[(dex - 1) * 28 + learnset_offset:]
        write("wCurPartySpecies", species)
        for slot, move in enumerate(tms):
            write("wMoveNum", move)
            call("CanLearnTM")
            expected = bool(bits[slot // 8] & (1 << (slot % 8)))
            assert bool(regs.C) == expected, (species, slot + 1, regs.C, expected)
    assert len(seen) == 151

    from move_expansion_save import species_ids
    ids = species_ids()
    tutor_source = (ROOT/"data/moves/tutor_moves.asm").read_text()
    move_ids = {r["move"]: int(r["id"]) for r in rows}
    original_ids = {}
    for line in (ROOT/"constants/move_constants.asm").read_text().splitlines():
        m = re.match(r"\s*const (\w+)\s*; ([0-9a-f]{2})$", line)
        if m:
            original_ids[m[1]] = int(m[2], 16)
    move_ids.update(original_ids)
    # Resolve every species' level-up table through the ROM's actual lookup.
    evo_source = (ROOT/"data/pokemon/evos_moves.asm").read_text()
    blocks = re.split(r"^([A-Za-z0-9_]+)EvosMoves:\s*$", evo_source, flags=re.M)
    level_tables = {}
    for species, block in zip(blocks[1::2], blocks[2::2]):
        level_tables[species.upper().replace("_", "")] = [
            (int(level), move) for level, move in re.findall(r"^\s*db (\d+), (\w+)", block, re.M)
        ]
    checked_levels = 0
    for species, sid in ids.items():
        key = species.replace("_", "")
        if key not in level_tables or not 1 <= order[sid-1] <= 151:
            continue
        write("wCurPartySpecies", sid)
        bank = symbols["GetMonLearnset"][0]
        call("GetMonLearnset")
        ptr = regs.HL
        start = bank * 0x4000 + ptr - 0x4000
        actual = []
        while rom[start]:
            actual.append((rom[start], rom[start+1]))
            start += 2
        expected = [(level, move_ids[move]) for level, move in level_tables[key]]
        assert actual == expected, species
        checked_levels += 1
    assert checked_levels == 151, checked_levels
    tutor_rows = re.findall(r"^\s*db (\w+), (.*), 0$", tutor_source, re.M)
    assert tutor_rows
    for species, moves in tutor_rows:
        expected = [move_ids[m] for m in moves.split(", ")]
        write("wRelearnerSpecies", ids[species])
        write("wRelearnerPartyIndex", 0)
        write("wRelearnerCount", 0)
        game.memory[address("wPartyMon1Moves"):address("wPartyMon1Moves")+4] = [0]*4
        call("BuildMoveTutorCandidates")
        count = game.memory[address("wRelearnerCount")]
        start = address("wRelearnerCandidates")
        assert game.memory[start:start+count] == expected, species
        game.memory[address("wPartyMon1Moves")] = expected[0]
        write("wRelearnerCount", 0)
        call("BuildMoveTutorCandidates")
        count = game.memory[address("wRelearnerCount")]
        assert game.memory[start:start+count] == expected[1:], species
    tutor_species = {ids[species] for species, _ in tutor_rows}
    for species, dex in enumerate(order, 1):
        if 1 <= dex <= 151 and species not in tutor_species:
            write("wRelearnerSpecies", species)
            write("wRelearnerCount", 0)
            call("BuildMoveTutorCandidates")
            assert game.memory[address("wRelearnerCount")] == 0, species

    # Isolate effect state changes from text drawing and accuracy randomness.
    def return_from_call(_):
        sp = regs.SP
        regs.PC = game.memory[sp] | (game.memory[sp+1] << 8)
        regs.SP = (sp + 2) & 0xffff

    def hit_test(_):
        write("wMoveMissed", 0)
        return_from_call(None)

    # Stop before the random accuracy check to verify airborne eligibility.
    symbol_text = args.symbols.read_text()
    checkpoints = {}
    for label in ("checkTurn", "moveMissed"):
        match = re.search(rf"^([0-9a-fA-F]+):([0-9a-fA-F]+) MoveHitTest[.]{label}$", symbol_text, re.M)
        assert match, label
        checkpoints[label] = tuple(int(value, 16) for value in match.groups())
    result = []
    def checkpoint(label):
        def stop(_):
            result.append(label)
            return_from_call(None)
        return stop
    for label, location in checkpoints.items():
        game.hook_register(*location, checkpoint(label), None)
    for turn, attacker, target in ((0, "Player", "Enemy"), (1, "Enemy", "Player")):
        write("hWhoseTurn", turn)
        write(f"w{attacker}MoveEffect", 0)
        write("wPlayerBattleStatus2", 0)
        write("wEnemyBattleStatus2", 0)
        write(f"w{target}BattleStatus1", 1 << 6)
        for move, target_move, expected in ((225, 19, "checkTurn"), (225, 91, "moveMissed"),
                                             (33, 19, "moveMissed")):
            write(f"w{attacker}MoveNum", move)
            write(f"w{target}MoveNum", target_move)
            result.clear()
            call("MoveHitTest")
            assert result == [expected], (turn, move, target_move, result)
    for location in checkpoints.values():
        game.hook_deregister(*location)

    game.hook_register(*symbols["PrintText"], return_from_call, None)
    game.hook_register(*symbols["PlayCurrentMoveAnimation"], return_from_call, None)
    game.hook_register(*symbols["PlayBattleAnimationGotID"], return_from_call, None)
    def guaranteed_secondary(_):
        return_from_call(None)
        regs.F |= 0x10
    game.hook_register(*symbols["RollExpansionSecondary"], guaranteed_secondary, None)
    scald = move_data[(207-1)*6:207*6]
    for turn, attacker, target_status, type_prefix in (
        (0, "Player", "wEnemyMonStatus", "wEnemyMonType"),
        (1, "Enemy", "wBattleMonStatus", "wBattleMonType"),
    ):
        write("hWhoseTurn", turn)
        write(f"w{attacker}MoveNum", 207)
        write(f"w{attacker}MoveType", scald[3])
        write(f"w{attacker}MoveEffect", scald[1])
        write("wPlayerBattleStatus2", 0)
        write("wEnemyBattleStatus2", 0)
        for target_type, expected_status in ((21, 16), (20, 0)):
            write(target_status, 0)
            write(type_prefix + "1", target_type)
            write(type_prefix + "2", target_type)
            call("FreezeBurnParalyzeEffect")
            assert game.memory[address(target_status)] == expected_status, (turn, target_type)
    game.hook_deregister(*symbols["RollExpansionSecondary"])
    game.hook_deregister(*symbols["PlayBattleAnimationGotID"])
    game.hook_register(*symbols["MoveHitTest"], hit_test, None)
    write("hWhoseTurn", 1)
    write("wPlayerUsedMove", 1)
    write("wPlayerBattleStatus2", 0)
    write("wPlayerBattleStatus3", 0)
    game.memory[address("wBattleMonMoves"):address("wBattleMonMoves")+4] = [1, 0, 0, 0]
    game.memory[address("wBattleMonPP"):address("wBattleMonPP")+4] = [20, 0, 0, 0]
    write("wPlayerMonNumber", 0)
    write("wPartyMon1PP", 20)
    call("SpiteMoveEffect")
    assert game.memory[address("wBattleMonPP")] == 16
    assert game.memory[address("wPartyMon1PP")] == 16
    call("EncoreMoveEffect")
    assert game.memory[address("wPlayerEncoreMove")] == 1
    assert game.memory[address("wPlayerEncoreTurns")] == 3

    write("hWhoseTurn", 0)
    write("wEnemyUsedMove", 1)
    write("wEnemyBattleStatus2", 0)
    game.memory[address("wEnemyMonMoves"):address("wEnemyMonMoves")+4] = [1, 0, 0, 0]
    write("wEnemyMonPP", 20)
    call("SpiteMoveEffect")
    assert game.memory[address("wEnemyMonPP")] == 16
    call("EncoreMoveEffect")
    assert game.memory[address("wEnemyEncoreMove")] == 1
    assert game.memory[address("wEnemyEncoreTurns")] == 3
    call("ExpansionSelectEnemyEncore_")
    assert regs.F & 0x10 and game.memory[address("wEnemySelectedMove")] == 1
    write("wMoveWeather", 1)
    write("wMoveWeatherTurns", 1)
    write("wMudSportTurns", 1)
    call("ExpansionEndTurn_")
    assert game.memory[address("wMoveWeather")] == 0
    assert game.memory[address("wMudSportTurns")] == 0
    assert game.memory[address("wEnemyEncoreTurns")] == 2
    game.hook_deregister(*symbols["MoveHitTest"])
    game.hook_deregister(*symbols["PrintText"])
    game.hook_deregister(*symbols["PlayCurrentMoveAnimation"])
    game.stop(save=False)
    print(f"PyBoy: {len(rows)} names, priorities, animations and powers; weather, Charge, Facade, Twister airborne checks, 55 TMs, 151 level-up tables, tutors, Spite and Encore verified")


if __name__ == "__main__":
    main()
