#!/usr/bin/env python3
"""Check tutor offers, compatibility and map coordinates against the proposal."""
from pathlib import Path
import re
import json
from collections import deque
import render_map

ROOT = Path(__file__).resolve().parents[1]

def read(path):
    return (ROOT / path).read_text()

def main():
    proposal = read("docs/features/move-expansion/learnset-proposal.md")
    moves = {int(i): m for i, m in re.findall(r"^\| TUT(\d+) \| .*?\(`(\w+)`\)", proposal, re.M)}
    assert set(moves) == {18, 19, 21, 22, 23, 26, 28, 29, 30, 33, 34, 36, 37, 40, 42, 47}
    assert len(set(moves.values())) == len(moves)
    tm_moves = set(re.findall(r"^\| TM\d+ \| .*?\(`(\w+)`\)", proposal, re.M))
    assert not tm_moves.intersection(moves.values()), tm_moves.intersection(moves.values())
    files = re.findall(r'INCLUDE "data/pokemon/base_stats/(\w+)\.asm"', read("data/pokemon/base_stats.asm"))
    names = [f.upper() for f in files]
    names = [{"NIDORANF":"NIDORAN_F", "NIDORANM":"NIDORAN_M", "MRMIME":"MR_MIME"}.get(n, n) for n in names]
    names.append("MISSINGNO")
    assert len(names) == 153
    blocks = re.split(r"^#### #(\d+) — .*$", proposal, flags=re.M)
    expected = {}
    for number, block in zip(blocks[1::2], blocks[2::2]):
        n = int(number)
        if n > 153:
            continue
        ids = [int(i) for i in re.findall(r"\| TUT(\d+) \|", block.split("##### Tutor", 1)[1].split("\n####", 1)[0])]
        if ids:
            expected[names[n - 1]] = {moves[i] for i in ids}
    ghost = proposal.split("##### Variante de encontro — Ghost Marowak", 1)[1].split("#### #106", 1)[0]
    expected["GHOST_MAROWAK"] = {moves[int(i)] for i in re.findall(r"\| TUT(\d+) \|", ghost.split("##### Tutor", 1)[1])}
    actual = {}
    for line in read("data/moves/tutor_moves.asm").splitlines():
        m = re.fullmatch(r"\s*db (\w+), (.*), 0", line)
        if m:
            values = m[2].split(", ")
            assert m[1] not in actual and len(values) == len(set(values)), line
            actual[m[1]] = set(values)
    assert actual == expected, [(n, actual.get(n), expected.get(n)) for n in actual.keys() | expected.keys() if actual.get(n) != expected.get(n)]
    catalog = {m["label"]: m for m in render_map.read_map_catalog()}
    report = json.loads(read("docs/features/move-expansion/tutor-map-inspection.json"))
    assert len(report) == len({r["map"] for r in report}) == len(moves)
    assert {r["id"] for r in report} == set(moves)
    event_maps = {p.stem for p in (ROOT / "data/maps/objects").glob("*.asm")
                  if re.search(r"object_event[^\n]*_MOVE_TUTOR\b", p.read_text())}
    assert event_maps == {r["map"] for r in report}, event_maps
    collision = {}
    pending = []
    for line in read("data/tilesets/collision_tile_ids.asm").splitlines():
        m = re.match(r"(\w+)_Coll::", line)
        if m:
            pending.append(m[1])
        m = re.match(r"\s*coll_tiles(.*)", line)
        if m:
            for name in pending:
                collision[name] = {int(x, 16) for x in re.findall(r"\$([\da-f]+)", m[1])}
            pending = []
    pairs = {}
    for line in read("data/tilesets/pair_collision_tile_ids.asm").split("TilePairCollisionsWater::")[0].splitlines():
        m = re.search(r"db (\w+), \$([\da-f]+), \$([\da-f]+)", line)
        if m:
            pairs.setdefault(m[1], set()).add(frozenset((int(m[2], 16), int(m[3], 16))))
    sprite_source = read("data/maps/sprite_sets.asm")
    map_sets = {c: s for s, c in re.findall(r"db (\w+)\s*; ([A-Z_0-9]+)\s*$", sprite_source, re.M)}
    sets = {name: set(re.findall(r"db (SPRITE_\w+)", body))
            for name, body in re.findall(r"; (SPRITESET_\w+)\n((?:\s*db SPRITE_\w+\n)+)", sprite_source)}
    splits = {key: (direction, int(pos), a, b)
              for direction, pos, a, b, key in re.findall(
                  r"db (EAST_WEST|NORTH_SOUTH),\s*(\d+),\s*(SPRITESET_\w+),\s*(SPRITESET_\w+)\s*; (SPLITSET_\w+)", sprite_source)}
    for row in report:
        name = row["map"]
        info = catalog[name]
        objects = read(info["objects"])
        script = read(f"scripts/{name}.asm")
        textid = f"TEXT_{name.upper()}_MOVE_TUTOR"
        x, y = row["x"], row["y"]
        sprite_set = map_sets.get(info["constant"])
        if sprite_set == "SPLITSET_ROUTE_20":
            sprite_set = ("SPRITESET_PALLET_VIRIDIAN" if x < 43 or
                          (x < 55 and y >= 13) or (x < 62 and y >= 8)
                          else "SPRITESET_FUCHSIA")
        elif sprite_set in splits:
            direction, pos, first, second = splits[sprite_set]
            sprite_set = first if (x if direction == "EAST_WEST" else y) < pos else second
        if sprite_set:
            assert row["sprite"] in sets[sprite_set], (name, row["sprite"], sprite_set)
        event = re.search(rf"object_event\s+{x},\s*{y},\s*{row['sprite']}, STAY, {row['face']}, {textid}\b", objects)
        assert event, name
        assert len(re.findall(rf"\b{textid}\b", objects)) == 1, name
        assert re.search(rf"dw_const {name}MoveTutorText,\s*{textid}\b", script), name
        assert re.search(rf"{name}MoveTutorText:\s*text_asm\s*ld a, {moves[row['id']]}\s*ld \[wRelearnerTutorMove\], a\s*farcall MoveTutor\s*jp TextScriptEnd", script), name
        width = info["width_blocks"]
        layout = (ROOT / info["layout"]).read_bytes()
        blocks = (ROOT / info["blockset"]).read_bytes()
        def tile(a, b):
            return blocks[layout[(b // 2) * info["width_blocks"] + a // 2] * 16 + (b % 2 * 2 + 1) * 4 + a % 2 * 2]
        ax, ay = row["approach"]
        delta = {"DOWN":(0,1), "UP":(0,-1), "LEFT":(-1,0), "RIGHT":(1,0)}[row["face"]]
        assert (ax, ay) == (x + delta[0], y + delta[1]), name
        assert tile(x,y) == row["tile"] and tile(ax,ay) == row["approach_tile"], name
        if row.get("water_approach"):
            assert tile(x,y) == tile(ax,ay) == 0x14, name
        else:
            assert tile(x,y) in collision[info["tileset_name"]], name
            assert tile(ax,ay) in collision[info["tileset_name"]], name
        height = len(layout) // width * 2
        width *= 2
        events, _ = render_map.read_events(ROOT / info["objects"])
        blocked = {(e["x"], e["y"]) for e in events["objects"]}
        warps = {(e["x"], e["y"]) for e in events["warps"]}
        allowed = collision[info["tileset_name"]]
        if row.get("water_approach"):
            allowed = allowed | {0x14}
        forbidden = pairs.get(info["tileset_constant"], set())
        def valid(a, b):
            return (0 <= a < width and 0 <= b < height
                    and (a,b) not in blocked and (a,b) not in warps
                    and tile(a,b) in allowed)
        steps = ((0,1),(0,-1),(1,0),(-1,0))
        starts = {(a+dx,b+dy) for a,b in warps for dx,dy in steps if valid(a+dx,b+dy)}
        connections = set(re.findall(r"connection (north|south|east|west),", read(info["header"])))
        starts |= {(a,b) for a in range(width) for b in range(height)
                   if (("west" in connections and a == 0)
                       or ("east" in connections and a == width-1)
                       or ("north" in connections and b == 0)
                       or ("south" in connections and b == height-1)) and valid(a,b)}
        queue = deque(starts)
        seen = set(starts)
        while queue:
            a,b = queue.popleft()
            for dx,dy in steps:
                dest = a+dx,b+dy
                if dest in seen or not valid(*dest):
                    continue
                if frozenset((tile(a,b),tile(*dest))) in forbidden:
                    continue
                seen.add(dest)
                queue.append(dest)
        assert (ax,ay) in seen, (name, "unreachable approach")
    print(f"Validated {len(actual)} tutor compatibility rows, {len(moves)} unique offers and map coordinates.")
    print("Map checks cover block tiles and event coordinates; gameplay and full collision paths remain pending.")

if __name__ == "__main__":
    main()
