#!/usr/bin/env python3
"""Generate and independently validate a Yellow SRAM move-coverage fixture."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = 11
BOX = 1122
MON = 33
CAPACITY = 20
SPECIES = {
    "NORMAL": "TAUROS", "FIGHTING": "MACHAMP", "FLYING": "PIDGEOT",
    "POISON": "ARBOK", "GROUND": "MAROWAK", "ROCK": "GOLEM",
    "BUG": "BEEDRILL", "GHOST": "GENGAR", "STEEL": "MAGNETON",
    "FIRE": "CHARIZARD", "WATER": "BLASTOISE", "GRASS": "VENUSAUR",
    "ELECTRIC": "RAICHU", "PSYCHIC_TYPE": "ALAKAZAM", "ICE": "LAPRAS",
    "DRAGON": "DRAGONITE", "DARK": "MEOWTH", "FAIRY": "CLEFABLE",
}


def move_table():
    rows = []
    for line in (ROOT / "data/moves/moves.asm").read_text().splitlines():
        match = re.match(r"\s*move\s+(.+)", line)
        if match:
            fields = [s.strip() for s in match[1].split(";")[0].split(",")]
            rows.append({"id": len(rows) + 1, "name": fields[0],
                         "type": fields[3], "pp": int(fields[5])})
    return rows


def species_ids():
    result, index = {}, 0
    for line in (ROOT / "constants/pokemon_constants.asm").read_text().splitlines():
        match = re.match(r"\s*const(?:_skip)?(?:\s+([A-Z0-9_]+))?\s*(?:;|$)", line)
        if match:
            if match[1] and not line.lstrip().startswith("const_skip"):
                result[match[1]] = index
            index += 1
        if "DEF NUM_POKEMON_INDEXES" in line:
            break
    return result


def symbols(path):
    out = {}
    for line in path.read_text().splitlines():
        match = re.match(r"([0-9a-fA-F]+):([0-9a-fA-F]+) (\w+)$", line)
        if match:
            out[match[3]] = (int(match[1], 16), int(match[2], 16))
    return out


def offset(syms, name):
    bank, addr = syms[name]
    assert 0xA000 <= addr < 0xC000, name
    return bank * 0x2000 + addr - 0xA000


def checksum(data):
    return (~sum(data)) & 255


def encode_name(name):
    table = {chr(65 + i): 0x80 + i for i in range(26)}
    table.update({str(i): 0xf6 + i for i in range(10)})
    table.update({" ": 0x7F, "-": 0xE3})
    assert len(name) <= 10
    return bytes(table[c] for c in name).ljust(NAME, b"\x50")


def test_nickname(number):
    assert 1 <= number <= 99
    return f"MOVETEST{number:02d}"


def mon_data(species, sid, moves, level=90):
    path = ROOT / "data/pokemon/base_stats" / (species.lower() + ".asm")
    source = path.read_text()
    stats = re.search(r"db\s+(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)", source)
    growth = re.search(r"db\s+(GROWTH_\w+)", source)[1]
    n = level
    exp = {
        "GROWTH_MEDIUM_FAST": n**3, "GROWTH_FAST": 4*n**3//5,
        "GROWTH_SLOW": 5*n**3//4, "GROWTH_SLIGHTLY_FAST": 3*n**3//4+10*n*n-30,
        "GROWTH_SLIGHTLY_SLOW": 3*n**3//4+20*n*n-70,
        "GROWTH_MEDIUM_SLOW": 6*n**3//5-15*n*n+100*n-140,
    }[growth]
    hp = ((int(stats[1]) + 15) * 2 * level // 100) + level + 10
    data = bytearray(MON)
    data[0] = sid
    data[1:3] = hp.to_bytes(2, "big")
    data[3] = level
    types = re.search(r"db\s+(\w+),\s*(\w+)\s*; type", source)
    type_ids = dict(zip(SPECIES, list(range(6)) + [7, 8, 9] + list(range(20, 29))))
    data[5:7] = bytes(type_ids[t] for t in types.groups())
    data[7] = 45
    data[8:12] = bytes(m["id"] for m in moves).ljust(4, b"\0")
    data[14:17] = exp.to_bytes(3, "big")
    data[27:29] = b"\xff\xff"
    data[29:33] = bytes(0 if m["name"] == "STRUGGLE" else m["pp"] for m in moves).ljust(4, b"\0")
    return data


def generate(base, sym, output, manifest):
    rows = move_table()
    assert len(rows) == 241
    ids = species_ids()
    syms = symbols(sym)
    data = bytearray(base.read_bytes())
    assert len(data) == 32768
    # Preserve the canonical save's player and party. Only the test copy changes.
    main = offset(syms, "sGameData")
    end = offset(syms, "sGameDataEnd")
    assert data[end] == checksum(data[main:end]), "invalid base main checksum"
    old = [m for m in rows[:165] if m["name"] != "STRUGGLE"]
    # Struggle is selected automatically when every slot has zero PP.
    # Repeat three already-covered moves to fill the final Pokémon's slots.
    old_tail = old[:3]
    old.append(next(m for m in rows if m["name"] == "STRUGGLE"))
    groups = [rows[i:i+4] for i in range(165, 241, 4)]
    boxes = [groups]
    old_groups = [old[i:i+4] for i in range(0, len(old), 4)]
    old_groups[-1] = old_tail + old_groups[-1]
    boxes.extend(old_groups[i:i+20] for i in range(0, len(old_groups), 20))
    assert len(boxes) == 4 and len(boxes[0]) == 19
    ot = bytes(data[main:main+NAME])
    player_id = syms["wPlayerID"][1] - syms["wMainDataStart"][1] + offset(syms, "sMainData")
    otid = bytes(data[player_id:player_id+2])
    records = []
    for box_no in range(1, 13):
        box = bytearray(BOX)
        group = boxes[box_no-1] if box_no <= len(boxes) else []
        box[0] = len(group)
        box[1:22] = b"\xff" * 21
        for pos, moves in enumerate(group):
            species = SPECIES[moves[0]["type"]]
            sid = ids[species]
            box[1+pos] = sid
            mon = mon_data(species, sid, moves)
            struggle_test = any(m["name"] == "STRUGGLE" for m in moves)
            if struggle_test:
                mon[29:33] = bytes(4)
            mon[12:14] = otid
            start = 22 + pos * MON
            box[start:start+MON] = mon
            box[682+pos*NAME:682+(pos+1)*NAME] = ot
            nickname = test_nickname(len(records) + 1)
            box[902+pos*NAME:902+(pos+1)*NAME] = encode_name(nickname)
            records.append({"box": box_no, "position": pos+1, "species": species,
                            "nickname": nickname, "moves": moves, "struggle_test": struggle_test})
        start = offset(syms, f"sBox{box_no}")
        data[start:start+BOX] = box
        if box_no == 1:
            cur = offset(syms, "sCurBoxData")
            data[cur:cur+BOX] = box
    current = offset(syms, "sMainData") + syms["wCurrentBoxNum"][1] - syms["wMainDataStart"][1]
    data[current] = 0x80
    party = offset(syms, "sPartyData")
    party_count = data[party]
    assert party_count <= 6
    nick_start = party + syms["wPartyMon1Nick"][1] - syms["wPartyDataStart"][1]
    for pos in range(party_count):
        at = nick_start + pos * NAME
        data[at:at+NAME] = encode_name(test_nickname(len(records) + pos + 1))
    for bank in (2, 3):
        start = (bank-2)*6 + 1
        all_end = offset(syms, f"sBank{bank}AllBoxesChecksum")
        bank_start = offset(syms, f"sBox{start}")
        data[all_end] = checksum(data[bank_start:all_end])
        for i in range(6):
            box_start = offset(syms, f"sBox{start+i}")
            data[all_end+1+i] = checksum(data[box_start:box_start+BOX])
    data[end] = checksum(data[main:end])
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(data)
    manifest.write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n")


def verify(save, sym, manifest):
    rows = move_table()
    syms = symbols(sym)
    data = save.read_bytes()
    assert len(data) == 32768
    main, end = (offset(syms, s) for s in ("sGameData", "sGameDataEnd"))
    assert data[end] == checksum(data[main:end])
    for bank in (2, 3):
        start = (bank-2)*6 + 1
        check = offset(syms, f"sBank{bank}AllBoxesChecksum")
        assert data[check] == checksum(data[offset(syms, f"sBox{start}"):check])
        for i in range(6):
            at = offset(syms, f"sBox{start+i}")
            assert data[check+1+i] == checksum(data[at:at+BOX])
    records = json.loads(manifest.read_text())
    covered = set()
    ids = species_ids()
    nicknames = set()
    for number, r in enumerate(records, 1):
        at = offset(syms, f"sBox{r['box']}")
        pos = r["position"]-1
        assert 0 <= pos < data[at] <= 20
        assert data[at+1+pos] == ids[r["species"]]
        assert r["nickname"] == test_nickname(number)
        nick = at + 902 + pos * NAME
        assert data[nick:nick+NAME] == encode_name(r["nickname"])
        nicknames.add(r["nickname"])
        mon = data[at+22+pos*MON:at+22+(pos+1)*MON]
        assert mon[0] == ids[r["species"]] and mon[3] == 90
        expected = r["moves"]
        for slot in range(4):
            mid = mon[8+slot]
            if slot >= len(expected):
                assert mid == mon[29+slot] == 0
                continue
            assert 1 <= mid <= 241 and mid == expected[slot]["id"]
            assert expected[slot] == rows[mid-1]
            assert mon[29+slot] == (0 if r["struggle_test"] else rows[mid-1]["pp"])
            assert mid not in covered or r["struggle_test"]
            covered.add(mid)
    assert covered == set(range(1, 242))
    party = offset(syms, "sPartyData")
    party_count = data[party]
    assert party_count <= 6
    nick_start = party + syms["wPartyMon1Nick"][1] - syms["wPartyDataStart"][1]
    for pos in range(party_count):
        nickname = test_nickname(len(records) + pos + 1)
        at = nick_start + pos * NAME
        assert data[at:at+NAME] == encode_name(nickname)
        assert nickname not in nicknames
        nicknames.add(nickname)
    assert {m["id"] for r in records if r["box"] == 1 for m in r["moves"]} == set(range(166, 242))
    cur = offset(syms, "sCurBoxData")
    first = offset(syms, "sBox1")
    assert data[cur:cur+BOX] == data[first:first+BOX]
    print(f"Validated {len(covered)} moves in {len(records)} Pokémon, four boxes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    base = ROOT / "build/saves/pokeyellow.sav"
    sym = ROOT / "build/move-expansion/pokeyellow-move-expansion.sym"
    output = ROOT / "build/saves/move-expansion-test.sav"
    manifest = ROOT / "build/move-expansion/manifest.json"
    if not args.verify:
        manifest.parent.mkdir(parents=True, exist_ok=True)
        generate(base, sym, output, manifest)
    verify(output, sym, manifest)
