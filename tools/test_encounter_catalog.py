"""Check the approved encounter catalog against the Yellow ROM source tables."""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def species_name(name):
    name = name.replace("♂", "M").replace("♀", "F")
    return re.sub(r"[^A-Z0-9]", "", name.upper())


def main():
    tables = json.loads((ROOT / "docs/encounters/locations.json").read_text())["tables"]
    rods = (ROOT / "data/wild/super_rod.asm").read_text()
    checked = 0
    for table in tables:
        expected = [(s["level"], species_name(s["pokemon"])) for s in table["slots"]]
        if table["method"] == "Super Rod":
            map_id = {"route-17-super-rod": "ROUTE_17",
                      "pallet-town-any-rod": "PALLET_TOWN"}[table["id"]]
            line = re.search(rf"^\s*db {map_id}, (.+)$", rods, re.M).group(1)
            tokens = [x.strip() for x in line.split(",")]
            actual = [(int(tokens[i+1]), species_name(tokens[i]))
                      for i in range(0, len(tokens), 2)]
        else:
            source = (ROOT / table["game_source"]).read_text()
            kind = "water" if table["method"] == "Surf" else "grass"
            block = re.search(rf"def_{kind}_wildmons[^\n]*\n(.*?)end_{kind}_wildmons",
                              source, re.S).group(1)
            actual = [(int(level), species_name(mon)) for level, mon in
                      re.findall(r"^\s*db\s+(\d+),\s*(\w+)", block, re.M)]
        assert actual == expected, (table["id"], actual, expected)
        checked += 1
    print(f"{checked} encounter tables match the approved catalog")


if __name__ == "__main__":
    main()
