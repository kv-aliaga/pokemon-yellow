#!/usr/bin/env python3
"""Check that every planned move is reachable by level, TM, or tutor."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text()


def main():
    spec = read("docs/features/move-expansion/README.md")
    rows = re.findall(
        r"^\| (.*?) \| (?:Normal|Lutador|Voador|Veneno|Terra|Pedra|Inseto|Fantasma|Aço|Fogo|Água|Planta|Elétrico|Psíquico|Gelo|Dragão|Sombrio|Fada) \|",
        spec, re.M,
    )
    planned = {
        re.sub(r"[^A-Z0-9]+", "_", re.sub(r"\[([^]]+)\].*", r"\1", row).upper()).strip("_")
        for row in rows
    }
    assert len(planned) == 76
    levels = set(re.findall(r"^\s*db \d+, (\w+)", read("data/pokemon/evos_moves.asm"), re.M))
    slots = dict(re.findall(r"DEF (\w+)_TMNUM EQU (\d+)", read("constants/item_constants.asm")))
    stats = [p.read_text() for p in (ROOT / "data/pokemon/base_stats").glob("*.asm")]
    tms = set()
    for stat in stats:
        match = re.search(r"\btmhm\b(.*?); end", stat, re.S)
        if match:
            tms.update(token for token in re.findall(r"\b[A-Z][A-Z_0-9]+\b", match[1]) if token in slots)
    tutors = set()
    species = set()
    tutor_sets = {}
    for line in read("data/moves/tutor_moves.asm").splitlines():
        match = re.match(r"\s*db (\w+), (.*), 0$", line)
        if match:
            assert match[1] not in species, match[1]
            species.add(match[1])
            moves = match[2].split(", ")
            assert len(moves) == len(set(moves)), line
            tutors.update(moves)
            tutor_sets[match[1].replace("_", "")] = set(moves)
    blocks = re.split(r"^([A-Za-z0-9_]+)EvosMoves:\s*$", read("data/pokemon/evos_moves.asm"), flags=re.M)
    capacity = int(re.search(r"DEF RELEARNER_CAPACITY EQU (\d+)", read("constants/ram_constants.asm"))[1])
    for name, block in zip(blocks[1::2], blocks[2::2]):
        learned = set(re.findall(r"^\s*db \d+, (\w+)", block, re.M))
        assert len(learned | tutor_sets.get(name.upper().replace("_", ""), set())) <= capacity, name
    missing = planned - levels - tms - tutors
    assert not missing, f"Moves without a learning method: {sorted(missing)}"
    assert all(move in tms for move, slot in slots.items() if move in planned), "Unused TM"
    print(f"76 planned moves covered; level {len(planned & levels)}, TM {len(planned & tms)}, tutor {len(planned & tutors)}")


if __name__ == "__main__":
    main()
