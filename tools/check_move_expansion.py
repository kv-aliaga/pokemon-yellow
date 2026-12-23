#!/usr/bin/env python3
"""Check move table alignment, type totals and planned attributes against the design."""
from collections import Counter
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
TYPE_NAMES = dict(zip(
    ("Normal", "Lutador", "Voador", "Veneno", "Terra", "Pedra", "Inseto",
     "Fantasma", "Aço", "Fogo", "Água", "Planta", "Elétrico", "Psíquico",
     "Gelo", "Dragão", "Sombrio", "Fada"),
    ("NORMAL", "FIGHTING", "FLYING", "POISON", "GROUND", "ROCK", "BUG",
     "GHOST", "STEEL", "FIRE", "WATER", "GRASS", "ELECTRIC", "PSYCHIC_TYPE",
     "ICE", "DRAGON", "DARK", "FAIRY")))

def main():
    source = (ROOT / "data/moves/moves.asm").read_text()
    rows = re.findall(r'^\s*move\s+(\w+),\s*(\w+),\s*(\d+),\s*(\w+),\s*(\d+),\s*(\d+)', source, re.M)
    spec = (ROOT / "docs/features/move-expansion/README.md").read_text()
    planned = []
    for line in spec.splitlines():
        cells = [s.strip() for s in line.strip().strip("|").split("|")]
        if len(cells) != 6 or cells[1] not in TYPE_NAMES:
            continue
        name = re.sub(r'\[([^]]+)\]\([^)]*\)', r'\1', cells[0]).upper().replace(" ", "_")
        planned.append((name, int(cells[3]) if cells[3].isdigit() else 0,
                        TYPE_NAMES[cells[1]], int(cells[4].rstrip("%")) if cells[4] != "—" else 100, int(cells[5])))
    assert len(planned) == 76
    assert len(rows) == 241, len(rows)
    for row, (name, power, typ, accuracy, pp) in zip(rows[165:], planned):
        actual = (row[0], int(row[2]), row[3], int(row[4]), int(row[5]))
        assert actual == (name, power, typ, accuracy, pp), (actual, (name, power, typ, accuracy, pp))
    counts = Counter(row[3] for row in rows)
    assert all(counts[t] >= 8 for t in TYPE_NAMES.values()), counts
    names = re.findall(r'^\s*li "([^"]+)"', (ROOT / "data/moves/names.asm").read_text(), re.M)
    assert len(names) == len(rows)
    assert len(set(row[0] for row in rows)) == 241
    print(f"241 golpes, {len(counts)} tipos, mínimo {min(counts.values())} por tipo")

if __name__ == "__main__":
    main()
