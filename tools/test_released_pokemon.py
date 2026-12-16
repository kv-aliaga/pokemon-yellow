"""Run from the repository root after building yellow. Requires PyBoy 2.9.

Calls assembled routines with controlled WRAM and RNG in a headless Game Boy.
This covers routine integration, not menu navigation or a full playthrough.
"""
from collections import deque
from pathlib import Path
import re
import os
import shutil
import tempfile
from pyboy import PyBoy

variant = os.environ.get("YELLOW_VARIANT", "")
if variant not in ("", "debug"):
    raise ValueError("YELLOW_VARIANT must be empty or debug")
stem = "pokeyellow" + ("_debug" if variant else "")
symbols = {}
for line in Path(stem + ".sym").read_text().splitlines():
    try:
        location, name = line.split()
        bank, address = location.split(":")
        symbols[name] = int(bank, 16), int(address, 16)
    except ValueError:
        continue

def address(name):
    return symbols[name][1]

def species_ids():
    result, index = {}, 0
    for line in Path("constants/pokemon_constants.asm").read_text().splitlines():
        match = re.match(r"\s*const(?:\s+(\w+)|_skip)\s*;", line)
        if match:
            if match.group(1):
                result[match.group(1)] = index
            index += 1
    return result

ids = species_ids()
temporary = tempfile.TemporaryDirectory(prefix="yellow-card21-")
rom = Path(temporary.name) / "test.gbc"
shutil.copyfile(stem + ".gbc", rom)
boy = PyBoy(str(rom), window="null", sound_emulated=False)
boy.tick(120, render=False)
memory = boy.memory
memory[0xffff] = 0  # Keep interrupts out of isolated routine calls.
register = boy.register_file
random_values = deque()
errors = []
returned = []
def stop(_):
    returned.append((register.F, register.A, boy._cycles()))
    register.PC = 0xdf00

def random_byte(_):
    if returned:
        register.A = 0
    elif random_values:
        register.A = random_values.popleft()
    else:
        errors.append("Unexpected random call")
        register.A = 0
    sp = register.SP
    register.PC = memory[sp] | memory[(sp + 1) & 0xffff] << 8
    register.SP = (sp + 2) & 0xffff

def return_from_call(flags):
    register.F = flags
    sp = register.SP
    register.PC = memory[sp] | memory[(sp + 1) & 0xffff] << 8
    register.SP = (sp + 2) & 0xffff

def clear_collision_check(_):
    return_from_call(0)

def skip_display(_):
    return_from_call(0)

capture_decision = []
def stop_at_capture(decision):
    def callback(_):
        capture_decision.append(decision)
        returned.append((register.F, register.A, boy._cycles()))
        register.PC = 0xdf00
    return callback

boy.hook_register(0, 0x100, stop, None)
boy.hook_register(*symbols["Random"], random_byte, None)
# Isolate encounter selection from map collision checks.
boy.hook_register(*symbols["IsPlayerStandingOnDoorTileOrWarpTile"], clear_collision_check, None)
boy.hook_register(*symbols["IsPlayerJustOutsideMap"], clear_collision_check, None)
# Stop before animation and text to exercise the actual ball decision.
for label in ("PrintText", "RunDefaultPaletteCommand", "LoadScreenTilesFromBuffer1", "IsGhostBattle"):
    boy.hook_register(*symbols[label], skip_display, None)
boy.hook_register(*symbols["FishingAnim"], skip_display, None)
boy.hook_register(*symbols["InitOpponent"], stop, None)
boy.hook_register(*symbols["ItemUseBall.captured"], stop_at_capture(True), None)
boy.hook_register(*symbols["ItemUseBall.failedToCapture"], stop_at_capture(False), None)
memory[0xdf00] = 0x18
memory[0xdf01] = 0xfe

def run(name, values=(), destination=None, registers=None, mapped_bank=None):
    random_values.clear()
    random_values.extend(values)
    returned.clear()
    errors.clear()
    bank, pc = symbols[name]
    if mapped_bank is not None:
        bank = mapped_bank
    memory[0x2000] = bank
    memory[address("hLoadedROMBank")] = bank
    register.SP = 0xdff0
    memory[0xdff0], memory[0xdff1] = 0, 1
    if destination is not None:
        register.D, register.E = destination >> 8, destination & 255
    for key, value in (registers or {}).items():
        setattr(register, key, value)
    register.PC = pc
    start_cycles = boy._cycles()
    boy.tick(30, render=False)
    assert not errors, errors
    assert returned, f"{name} did not return, PC={register.PC:04x}"
    assert not random_values, (name, random_values)
    run.last_cycles = returned[0][2] - start_cycles
    return bool(returned[0][0] & 0x10)

def put(name, value):
    memory[address(name)] = value

def get(name):
    return memory[address(name)]

def write_bytes(start, values):
    for i, value in enumerate(values):
        memory[start + i] = value

class SRAMRecords:
    """Access bank 1 working records without changing the emulated save file."""
    def access(self, index, value=None):
        start = address("sReleasedWorkingRecords")
        memory[0x0000] = 0x0a
        memory[0x4000] = 1
        try:
            if isinstance(index, slice):
                return [memory[start + i] for i in range(*index.indices(1400))]
            if value is None:
                return memory[start + index]
            memory[start + index] = value
        finally:
            memory[0x0000] = 0

    def __getitem__(self, index):
        return self.access(index)

    def __setitem__(self, index, value):
        self.access(index, value)

records = SRAMRecords()

def release(species, level, gain, trade=None, nickname=0x80):
    put("wCurMap", 0x29)  # Viridian Pokecenter
    put("wWhichPokemon", 0)
    put("wBoxSpecies", ids[species])
    put("wBoxMons", ids[species])
    memory[address("wBoxMons") + 3] = level
    name = nickname if isinstance(nickname, list) else [nickname, 0x50] + [0x50] * 9
    write_bytes(address("wBoxMonNicks"), name)
    values = ([] if gain is None else [gain]) + ([] if trade is None else [trade])
    return run("ReleasedRegister", values)

try:
    run("ReleasedInitializeNewGame")
    assert release("CATERPIE", 5, 5) is False
    record = 0
    assert list(records[record:record + 3]) == [0x0c, ids["BUTTERFREE"], 0x80 | 10]
    assert records[record + 3] == 0x80
    assert release("CLEFAIRY", 97, 5, nickname=0x81) is False
    assert list(records[record + 14:record + 17]) == [0x0c, ids["CLEFAIRY"], 0x80 | 100]
    assert release("KADABRA", 100, 0, trade=63, nickname=0x82) is False
    assert list(records[record + 28:record + 31]) == [0x0c, ids["ALAKAZAM"], 0x80 | 100]
    for i in range(97):
        assert release("PIKACHU", 50, 0, nickname=0x83) is False
    assert release("PIKACHU", 50, None) is True  # 101st is refused
    put("wCurMap", 0x0c)
    for ordinal in range(100):
        put("wReleasedBattleIndex", 0)
        run("ReleasedSelectEncounter", [0, ordinal])
        assert get("wReleasedBattleIndex") == ordinal + 1
    print("100-slot selection, last slot cycles:", run.last_cycles)
    put("wReleasedBattleIndex", 0)
    run("ReleasedSelectEncounter", [25])
    assert get("wReleasedBattleIndex") == 0
    run("ReleasedClearBattle")
    run("SaveGameData")
    print("SaveGameData, 100 records cycles:", run.last_cycles)
    # Changes in the working copy must roll back on a reload without saving.
    put("wReleasedBattleIndex", 100)
    run("ReleasedConsumeRecord")
    assert records[99 * 14] == 0
    assert run("LoadMainData") is False
    assert records[99 * 14] == 0x0c
    records[14] = 0
    assert release("PIKACHU", 50, 0, nickname=0x84) is False
    assert records[14 + 3] == 0x84
    assert run("LoadMainData") is False
    assert records[14 + 3] == 0x81
    # Sparse routes and rejection sampling must still reach the last slot.
    records[14] = 0
    records[28] = 0x0d
    put("wReleasedBattleIndex", 0)
    run("ReleasedSelectEncounter", [0, 127, 97])
    assert get("wReleasedBattleIndex") == 100
    put("wCurMap", 0x0d)
    put("wReleasedBattleIndex", 0)
    run("ReleasedSelectEncounter", [0, 0])
    assert get("wReleasedBattleIndex") == 3
    assert run("LoadMainData") is False
    print("100-record save/load, rollback, sparse routes and slot reuse passed")
    # Free the extra slots for the original three-individual scenarios.
    for i in range(3, 100):
        records[i * 14] = 0
    saved = list(records[0:42])
    run("SaveGameData")
    run("ReleasedInitializeNewGame")
    assert run("LoadMainData") is False
    assert list(records[0:42]) == saved
    put("wCurMap", 0x0c)
    run("ReleasedClearBattle")
    run("ReleasedSelectEncounter", [0, 0])
    assert get("wReleasedBattleIndex") == 1
    assert get("wEnemyMonSpecies2") == ids["BUTTERFREE"]
    assert get("wCurEnemyLevel") == 10
    put("wLinkState", 0)
    put("wIsInBattle", 1)
    put("wEnemyBattleStatus3", 0)
    run("LoadEnemyMonData", [0, 0])
    assert memory[address("wEnemyMonNick")] == 0x80
    assert get("wEnemyMonActualCatchRate") == 22
    run("LoadEnemyMonData", [0, 0])
    assert get("wEnemyMonActualCatchRate") == 22
    put("wEnemyBattleStatus3", 1 << 3)  # TRANSFORMED
    put("wEnemyMonSpecies", ids["DITTO"])
    run("LoadEnemyMonData")
    assert get("wEnemyMonSpecies") == ids["BUTTERFREE"]
    assert memory[address("wEnemyMonNick")] == 0x80
    assert get("wEnemyMonActualCatchRate") == 22
    put("wEnemyBattleStatus3", 0)
    put("wPartyCount", 0)
    put("wMonDataLocation", 0)
    put("wCurPartySpecies", ids["BUTTERFREE"])
    run("_AddPartyMon")
    assert get("wPartyCount") == 1
    assert memory[address("wPartyMonNicks")] == 0x80
    put("wBoxCount", 0)
    put("wBoxSpecies", 0xff)
    put("wCurPartySpecies", ids["BUTTERFREE"])
    run("SendNewMonToBox")
    assert get("wBoxCount") == 1
    assert memory[address("wBoxMonNicks")] == 0x80
    run("ReleasedCopyNickname", destination=0xc200)
    assert memory[0xc200] == 0x80
    put("wEnemyMonActualCatchRate", 100)
    run("ReleasedApplyCatchRate")
    assert get("wEnemyMonActualCatchRate") == 50
    run("ReleasedConsumeRecord")
    assert records[record] == 0 and records[record + 14] == 0x0c
    run("ReleasedClearBattle")
    put("wCurMap", 0x0d)
    run("ReleasedSelectEncounter")
    assert get("wReleasedBattleIndex") == 0
    records[record + 14] = 0xff
    run("ReleasedValidateRecords")
    assert records[record + 14] == 0
    run("ReleasedInitializeNewGame")
    assert release("KADABRA", 20, 0, trade=64) is False
    assert records[record + 1] == ids["KADABRA"]
    for gain in range(6):
        run("ReleasedInitializeNewGame")
        assert release("CATERPIE", 5, gain) is False
        assert records[record + 2] == (0x80 | (5 + gain))
        expected = "BUTTERFREE" if gain == 5 else "METAPOD" if gain >= 2 else "CATERPIE"
        assert records[record + 1] == ids[expected]
    put("wCurMap", 0xdd)  # Safari rest house, entered from Safari Center
    put("wLastMap", 0xdc)
    assert run("ReleasedFindRoute") is False
    assert returned[0][1] == 0x1a  # Route 15, associated with Fuchsia
    for number, target in enumerate([1, 2, 2, 4, 5, 11, 7, 8, 10, 10, 11, 8, 15, 15, 15, 15, 15, 15, 15, 21, 21, 1, 23, 24, 24], 1):
        put("wCurMap", 0x0b + number)
        assert run("ReleasedFindRoute") is False
        assert returned[0][1] == 0x0b + target
    put("wCurMap", 0xff)
    put("wLastMap", 0xff)
    assert run("ReleasedFindRoute") is True
    run("ReleasedInitializeNewGame")
    assert release("PIKACHU", 20, 0, nickname=0x80) is False
    assert release("PIKACHU", 20, 0, nickname=0x81) is False
    put("wCurMap", 0x0c)
    run("ReleasedClearBattle")
    run("ReleasedSelectEncounter", [0, 1])
    assert get("wReleasedBattleIndex") == 2
    run("ReleasedCopyNickname", destination=0xc200)
    assert memory[0xc200] == 0x81
    run("ReleasedConsumeRecord")
    assert records[record] == 0x0c and records[record + 14] == 0
    put("wEnemyMonActualCatchRate", 1)
    put("wReleasedBattleIndex", 1)
    run("ReleasedApplyCatchRate")
    assert get("wEnemyMonActualCatchRate") == 1
    run("ReleasedInitializeNewGame")
    assert all(records[record + i] == 0 for i in range(42))
    assert get("wReleasedBattleIndex") == 0
    put("wCurMap", 0x0c)
    put("wNPCMovementScriptPointerTableNum", 0)
    put("wMovementFlags", 0)
    put("wGrassTile", 0x80)
    put("wGrassRate", 255)
    memory[address("wTileMap") + 9 * 20 + 8] = 0x80
    memory[address("wGrassMons")] = 5
    memory[address("wGrassMons") + 1] = ids["PIDGEY"]
    put("hRandomAdd", 0)
    put("hRandomSub", 0)
    put("wRepelRemainingSteps", 2)
    run("TryDoWildEncounter")
    assert not (returned[0][0] & 0x80)
    assert get("wRepelRemainingSteps") == 1
    run("TryDoWildEncounter")
    assert not (returned[0][0] & 0x80)
    assert get("wRepelRemainingSteps") == 255  # Pending expiry notice
    put("wRepelRemainingSteps", 0)
    put("hRandomAdd", 0)
    put("hRandomSub", 0)
    run("TryDoWildEncounter")
    assert returned[0][0] & 0x80
    assert get("wEnemyMonSpecies2") == ids["PIDGEY"]
    assert release("PIKACHU", 20, 0) is False
    put("wCurMap", 0x0c)
    put("wRepelRemainingSteps", 2)
    put("hRandomAdd", 0)
    put("hRandomSub", 0)
    run("TryDoWildEncounter", [0, 0])
    assert not (returned[0][0] & 0x80)
    assert records[record] == 0x0c  # Repel does not consume the record
    put("wIsInBattle", 1)
    put("wBattleType", 0)
    put("wPartyCount", 0)
    put("wEnemyMonStatus", 0)
    write_bytes(address("wEnemyMonHP"), [0, 10])
    write_bytes(address("wEnemyMonMaxHP"), [0, 10])
    put("wEnemyMonActualCatchRate", 22)
    for ball, rolls, expected in [(4, [255], False), (4, [0, 0], True), (1, [255], True)]:
        put("wCurItem", ball)
        capture_decision.clear()
        run("ItemUseBall", rolls)
        assert capture_decision == [expected]
    put("wEnemyMonActualCatchRate", 1)
    put("wReleasedBattleIndex", 1)
    for rolls, expected in [([0, 1], False), ([0, 0, 0], True)]:
        put("wCurItem", 4)
        capture_decision.clear()
        run("ItemUseBall", rolls)
        assert capture_decision == [expected]
    put("wReleasedBattleIndex", 0)
    put("wCurItem", 4)
    capture_decision.clear()
    run("ItemUseBall", [0, 0])
    assert capture_decision == [True]
    # Surf uses the same selector, while a full party and box must retain the record.
    run("ReleasedInitializeNewGame")
    assert release("PIKACHU", 20, 0) is False
    put("wCurMap", 0x0c)
    put("wRepelRemainingSteps", 0)
    put("wWaterRate", 255)
    put("hRandomAdd", 0)
    put("hRandomSub", 0)
    memory[address("wTileMap") + 9 * 20 + 8] = 0x14
    memory[address("wWaterMons")] = 5
    memory[address("wWaterMons") + 1] = ids["TENTACOOL"]
    run("TryDoWildEncounter", [0, 0])
    assert get("wReleasedBattleIndex") == 1
    assert get("wEnemyMonSpecies2") == ids["PIKACHU"]
    put("wIsInBattle", 1)
    put("wBattleType", 0)
    put("wPartyCount", 6)
    put("wBoxCount", 20)
    put("wCurItem", 4)
    run("ItemUseBall")
    assert records[0] == 0x0c and get("wReleasedBattleIndex") == 1
    run("ReleasedClearBattle")
    put("wRepelRemainingSteps", 0)
    run("RodResponse", registers={"A": 1, "B": 5, "C": ids["MAGIKARP"]})
    assert get("wCurOpponent") == ids["MAGIKARP"]
    assert get("wReleasedBattleIndex") == 0 and records[0] == 0x0c
    put("wReleasedBattleIndex", 1)
    put("wCurOpponent", ids["PIDGEY"])
    run("InitBattle")
    assert get("wReleasedBattleIndex") == 0
    print("Surf, full-box guard, fishing and scripted battle marker checks passed")
    # The PC protects the starter and cancellation never registers a release.
    put("wWhichPokemon", 0)
    memory[address("wBoxMon1")] = ids["PIKACHU"]
    write_bytes(address("wPlayerID"), [0x12, 0x34])
    write_bytes(address("wBoxMon1OTID"), [0x12, 0x34])
    write_bytes(address("wPlayerName"), [0x80] * 5)
    write_bytes(address("wBoxMonOT"), [0x80] * 5)
    assert run("IsThisBoxMonStarterPikachu") is True
    memory[address("wBoxMon1OTID")] ^= 1
    assert run("IsThisBoxMonStarterPikachu") is False
    memory[address("wBoxMon1")] = ids["PIDGEY"]
    put("wBoxCount", 1)
    put("wRemoveMonFromBox", 0)
    before_cancel = records[0:1400]
    menu_calls = []
    def menu_choice(_):
        menu_calls.append(1)
        return_from_call(0 if len(menu_calls) == 1 else 0x10)
    def cancel_release(_):
        put("wCurrentMenuItem", 1)
        return_from_call(0)
    temporary_hooks = [("DisplayMonListMenu", menu_choice),
                       ("YesNoChoice", cancel_release), ("BillsPCMenu", stop)]
    for name, callback in temporary_hooks:
        boy.hook_register(*symbols[name], callback, None)
    try:
        run("BillsPCRelease")
        assert len(menu_calls) == 2 and get("wRemoveMonFromBox") == 0
        assert records[0:1400] == before_cancel
    finally:
        for name, _ in temporary_hooks:
            boy.hook_deregister(*symbols[name])
    print("Starter protection and PC cancellation passed")
    # The existing Hall of Fame and box banks remain independent of the extension.
    before = records[0:1400]
    sprite_bank, sprite_ptr = symbols["PikachuPicFront"]
    write_bytes(address("wSpriteInputPtr"), [sprite_ptr & 255, sprite_ptr >> 8])
    run("UncompressSpriteData", registers={"A": sprite_bank})
    assert records[0:1400] == before
    print("Sprite decompression preserves the working records")
    put("wNumHoFTeams", 1)
    put("wHoFTeamIndex", 0)
    hof = address("wHallOfFame")
    pattern = [(i * 7 + 3) & 255 for i in range(96)]
    write_bytes(hof, pattern)
    run("SaveHallOfFameTeams")
    write_bytes(hof, [0] * 96)
    run("LoadHallOfFameTeams")
    assert [memory[hof + i] for i in range(96)] == pattern
    assert records[0:1400] == before
    box = address("wBoxDataStart")
    saved_box = address("sBox1")
    write_bytes(box, [1, ids["PIKACHU"], 0xff])
    run("CopyBoxToOrFromSRAM", destination=saved_box,
        registers={"HL": box, "B": 2})
    assert memory[box] == 0
    run("CopyBoxToOrFromSRAM", destination=box,
        registers={"HL": saved_box, "B": 2})
    assert memory[box] == 1 and memory[box + 1] == ids["PIKACHU"]
    assert records[0:1400] == before
    print("Hall of Fame and box SRAM transfers preserve the working records")
    # Default names remain unnamed even when the released species evolves.
    name_bank, name_addr = symbols["MonsterNames"]
    rom_bytes = Path(stem + ".gbc").read_bytes()
    offset = name_bank * 0x4000 + name_addr - 0x4000 + (ids["CATERPIE"] - 1) * 10
    default_name = list(rom_bytes[offset:offset + 10]) + [0x50]
    run("ReleasedInitializeNewGame")
    assert release("CATERPIE", 5, 5, nickname=default_name) is False
    assert records[1] == ids["BUTTERFREE"] and records[2] == 10
    put("wReleasedBattleIndex", 1)
    run("ReleasedEncounterHasNickname")
    assert returned[0][0] & 0x80  # Z means default name.
    assert release("PIKACHU", 20, 0, nickname=0x80) is False
    put("wReleasedBattleIndex", 2)
    run("ReleasedEncounterHasNickname")
    assert not (returned[0][0] & 0x80)
    # Convert a version 2 snapshot with plain levels to the current format.
    run("SaveGameData")
    memory[0x0000] = 0x0a
    memory[0x4000] = 1
    header = address("sReleasedSnapshotHeader")
    snap = address("sReleasedSnapshotRecords")
    memory[header + 3] = 2
    memory[snap + 14 + 2] &= 0x7f
    checksum = sum(memory[snap + i] for i in range(1400)) & 0xffff
    memory[header + 8] = checksum & 255
    memory[header + 9] = checksum >> 8
    memory[0x0000] = 0
    memory[address("wReleasedSignature") + 3] = 2
    run("SaveMainData")
    assert run("LoadMainData") is False
    assert records[16] & 0x80
    print("Nickname detection and version 2 migration passed")
    # A trade evolution retains its species at release through save and capture.
    run("ReleasedInitializeNewGame")
    assert release("MACHOKE", 100, 0, trade=0, nickname=0x81) is False
    assert records[1] == ids["MACHAMP"]
    put("wReleasedBattleIndex", 1)
    run("ReleasedGetOriginalSpecies")
    assert get("wReleasedOriginalSpecies") == ids["MACHOKE"]
    run("SaveGameData")
    run("ReleasedConsumeRecord")
    assert run("LoadMainData") is False
    put("wReleasedBattleIndex", 1)
    run("ReleasedGetOriginalSpecies")
    assert get("wReleasedOriginalSpecies") == ids["MACHOKE"]
    # A version 3 save has no original species, so it falls back to the final one.
    memory[0x0000] = 0x0a
    memory[0x4000] = 1
    header = address("sReleasedSnapshotHeader")
    snap = address("sReleasedSnapshotRecords")
    memory[header + 3] = 3
    checksum = sum(memory[snap + i] for i in range(1400)) & 0xffff
    memory[header + 8] = checksum & 255
    memory[header + 9] = checksum >> 8
    memory[0x0000] = 0
    memory[address("wReleasedSignature") + 3] = 3
    run("SaveMainData")
    assert run("LoadMainData") is False
    put("wReleasedBattleIndex", 1)
    run("ReleasedGetOriginalSpecies")
    assert get("wReleasedOriginalSpecies") == ids["MACHAMP"]
    print("Original species persistence and version 3 fallback passed")
    # Battle introduction selects and renders the two former-Pokémon messages.
    run("ReleasedInitializeNewGame")
    assert release("PIKACHU", 20, 0, nickname=0x80) is False
    assert release("PIKACHU", 20, 0, nickname=
                   list(rom_bytes[name_bank * 0x4000 + name_addr - 0x4000 +
                                  (ids["PIKACHU"] - 1) * 10:
                                  name_bank * 0x4000 + name_addr - 0x4000 +
                                  (ids["PIKACHU"] - 1) * 10 + 10]) + [0x50]) is False
    put("wIsInBattle", 1)
    put("wBattleType", 0)
    put("wCurMap", 0x0c)
    put("wMoveMissed", 0)
    put("wEnemyMonSpecies2", ids["PIKACHU"])
    write_bytes(address("wEnemyMonNick"), [0x80, 0x50])
    text_calls = []
    def capture_text(_):
        text_calls.append(register.HL)
        return_from_call(0)
    boy.hook_deregister(*symbols["PrintText"])
    boy.hook_register(*symbols["PrintText"], capture_text, None)
    for name in ("PlayCry", "DrawAllPokeballs"):
        boy.hook_register(*symbols[name], skip_display, None)
    try:
        for index, expected in [(1, "FormerNicknamedMonText"), (2, "FormerMonText")]:
            put("wReleasedBattleIndex", index)
            text_calls.clear()
            run("PrintBeginningBattleText")
            assert text_calls == [address("WildMonAppearedText"), address(expected)]
        assert release("MACHOKE", 100, 0, trade=0, nickname=0x81) is False
        put("wCurMap", 0x0c)
        put("wReleasedBattleIndex", 3)
        put("wEnemyMonSpecies2", ids["MACHAMP"])
        text_calls.clear()
        run("PrintBeginningBattleText")
        assert text_calls[-1] == address("FormerNicknamedMonText")
        offset = name_bank * 0x4000 + name_addr - 0x4000 + (ids["MACHOKE"] - 1) * 10
        assert [memory[address("wNameBuffer") + i] for i in range(10)] == list(rom_bytes[offset:offset + 10])
    finally:
        boy.hook_deregister(*symbols["PrintText"])
        boy.hook_register(*symbols["PrintText"], skip_display, None)
        for name in ("PlayCry", "DrawAllPokeballs"):
            boy.hook_deregister(*symbols[name])
    # Execute text commands, including scrolling for the three-line named message.
    def finish_prompt(_):
        register.PC = address("DoneText")
    def before_scroll(_):
        pages.append([memory[dest + i] for i in range(18)])
    boy.hook_register(*symbols["PromptText"], finish_prompt, None)
    for name in ("ManualTextScroll", "ProtectedDelay3", "DelayFrame"):
        boy.hook_register(*symbols[name], skip_display, None)
    boy.hook_register(*symbols["ContText"], before_scroll, None)
    put("wStatusFlags5", get("wStatusFlags5") | 0x40)
    write_bytes(address("wEnemyMonNick"), [0x81, 0x94, 0x83, 0x83, 0x98, 0x50])
    put("wNamedObjectIndex", ids["PIKACHU"])
    run("GetMonName")
    def encoded(value):
        result = []
        while value:
            if value.startswith("'s"):
                result.append(0xbd)
                value = value[2:]
                continue
            c, value = value[0], value[1:]
            result.append(0x80 + ord(c) - ord("A") if "A" <= c <= "Z" else
                          0xa0 + ord(c) - ord("a") if "a" <= c <= "z" else
                          {" ": 0x7f, "'": 0xe0, "!": 0xe7}[c])
        return result
    dest = address("wTileMap") + 14 * 20 + 1
    pages = []
    try:
        for label, first, second in [
                ("_FormerNicknamedMonText", "Your former", "PIKACHU!"),
                ("_FormerMonText", "It's your former", "PIKACHU!")]:
            pages.clear()
            write_bytes(address("wTileMap"), [0x7f] * 360)
            run("TextCommandProcessor", mapped_bank=symbols[label][0],
                registers={"HL": address(label), "B": dest >> 8, "C": dest & 255})
            for location, expected in [(dest, first), (dest + 40, second)]:
                assert [memory[location + i] for i in range(len(encoded(expected)))] == encoded(expected), label
            if label == "_FormerNicknamedMonText":
                assert pages and pages[0][:len(encoded("It's BUDDY!"))] == encoded("It's BUDDY!")
    finally:
        boy.hook_deregister(*symbols["PromptText"])
        boy.hook_deregister(*symbols["ContText"])
        for name in ("ManualTextScroll", "ProtectedDelay3", "DelayFrame"):
            boy.hook_deregister(*symbols[name])
    print("Battle message selection and text tile rendering passed")
    # Legacy card 21 save: write the original 3-slot format into Main Data.
    run("ReleasedInitializeNewGame")
    put("wReleasedSignature", 0x52)
    memory[address("wReleasedSignature") + 1] = 0x45
    memory[address("wReleasedSignature") + 2] = 0x4c
    memory[address("wReleasedSignature") + 3] = 1
    legacy = address("wReleasedLegacyRecords")
    write_bytes(legacy, [0x0c, ids["PIKACHU"], 20, 0x80, 0x50] + [0x50] * 9)
    write_bytes(legacy + 14, [0xff, ids["PIKACHU"], 20] + [0x50] * 11)
    run("SaveMainData")
    assert run("LoadMainData") is False
    assert records[0:4] == [0x0c, ids["PIKACHU"], 0x80 | 20, 0x80]
    assert records[14] == 0  # Invalid legacy record discarded.
    run("SaveGameData")
    assert run("LoadMainData") is False
    assert records[0:4] == [0x0c, ids["PIKACHU"], 0x80 | 20, 0x80]
    # A snapshot from a different save generation must not be accepted.
    memory[0x0000] = 0x0a
    memory[0x4000] = 1
    tag_address = address("sReleasedSnapshotHeader") + 4
    memory[tag_address] ^= 1
    memory[0x0000] = 0
    assert run("LoadMainData") is False
    assert records[0] == 0
    assert release("PIKACHU", 20, 0, nickname=0x80) is False
    run("SaveGameData")
    # Corrupt the extension while keeping the original main checksum valid.
    memory[0x0000] = 0x0a
    memory[0x4000] = 1
    memory[address("sReleasedSnapshotRecords") + 3] ^= 1
    memory[0x0000] = 0
    assert run("LoadMainData") is False
    assert records[0] == 0
    assert run("LoadMainData") is False
    assert records[0] == 0  # No resurrection from legacy records.
    # Pre-card save has no signature.
    write_bytes(address("wReleasedSignature"), [0, 0, 0, 0])
    run("SaveMainData")
    assert run("LoadMainData") is False
    assert records[0] == 0
    # Load the user's existing save into the emulator only. The file is read-only.
    original = Path("pokeyellow.sav").read_bytes()
    assert len(original) == 0x8000
    for bank in range(4):
        memory[0x0000] = 0x0a
        memory[0x4000] = bank
        for offset in range(0x2000):
            memory[0xa000 + offset] = original[bank * 0x2000 + offset]
    memory[0x0000] = 0
    assert run("LoadMainData") is False
    assert run("LoadCurrentBoxData") is False
    assert run("LoadPartyAndDexData") is False
    assert get("wPartyCount") == 6
    if original[0x2000:0x2003] == b"RLS":
        assert records[0:2] == list(original[0x200a:0x200c])
        assert records[2] & 0x7f == original[0x200c] & 0x7f
    assert Path("pokeyellow.sav").read_bytes() == original
    print("Existing 32 KiB save loaded with six party members; file unchanged")
    print("PASS: 100 slots, uniform ordinal coverage, save migration, rollback, corruption, release, evolution, encounters, capture and consumption")
except Exception:
    raise
finally:
    boy.stop(save=False)
    temporary.cleanup()
