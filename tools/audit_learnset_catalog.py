#!/usr/bin/env python3
"""Audit identifiers and references in the reviewed Yellow learning catalog."""
import re
import argparse
from pathlib import Path
import subprocess
from check_learnset_proposal import read, proposal


def main():
    text = read("docs/features/move-expansion/learnset-proposal.md")
    moves = dict(re.findall(r"^\s*move\s+(\w+),\s*\w+,\s*\d+,\s*(\w+),", read("data/moves/moves.asm"), re.M))
    assert len(moves) == 241
    types = {k: v.removesuffix("_TYPE").title() for k, v in moves.items()}
    tutors = {}
    for num, move, typ in re.findall(r"^\| TUT(\d+) \| .*?\(`(\w+)`\) \| (\w+) \|", text, re.M):
        assert int(num) not in tutors and types[move] == typ, (num, move)
        tutors[int(num)] = move
    assert len(tutors) == len(set(tutors.values())) == 16
    tms = {}
    for num, move, typ in re.findall(r"^\| TM(\d+) \| .*?\(`(\w+)`\) \| (\w+) \|", text.split("## 3.")[1].split("## 4.")[0], re.M):
        assert int(num) not in tms and types[move] == typ, (num, move)
        tms[int(num)] = move
    assert set(tms) == set(range(1, 68)) and len(set(tms.values())) == 67
    hm = {f"{i:02}": move for i, move in enumerate(re.findall(r"^\s*add_hm (\w+)", read("constants/item_constants.asm"), re.M), 1)}
    entries = proposal()
    for n, (_, levels, body) in entries.items():
        for _, move in levels:
            assert move in moves, (n, move)
        for method, catalog in [("TM", tms), ("Tutor", tutors)]:
            section = body.split("##### " + method)[1].split("#####")[0]
            seen = set()
            for line in section.splitlines():
                m = re.match(r"^\| (TM|HM|TUT)(\d+) \| .*?\(`(\w+)`\) \|", line)
                if not m:
                    continue
                prefix, number, move = m.groups()
                expected = hm.get(number) if prefix == "HM" else catalog[int(number)]
                assert expected == move and move not in seen, (n, line, expected)
                seen.add(move)
    variant = text.split("##### Variante de encontro — Ghost Marowak")[1].split("#### #106")[0]
    for move in re.findall(r"\(`(\w+)`\)", variant):
        assert move in moves, move
    coverage = re.findall(r"^\| .*?\(`(\w+)`\) \| (\w+) \| \d+ \| \d+ \| \d+ \| \d+ \|", text.split("## 5.")[1], re.M)
    assert len(coverage) == 241 and {m for m, _ in coverage} == set(moves)
    assert all(types[m] == typ for m, typ in coverage)
    return tms, entries


def audit_pret(root, tms, entries):
    root = root.resolve(strict=True)
    if not (root / ".git").exists():
        raise ValueError("pret-root must be a Git checkout")
    revision = subprocess.check_output(
        ["git", "-C", str(root), "rev-parse", "--verify", "HEAD"], text=True).strip()
    assert revision == "b452f2ab07185075140061c5084ab866d5e4a794", revision
    constants = (root / "constants/item_constants.asm").read_text()
    original_tms = re.findall(r"^\s*add_tm (\w+)", constants, re.M)
    assert len(original_tms) == 50
    assert original_tms == [tms[i] for i in range(1, 51)]
    from check_learnset_proposal import source
    dex = source()[0]
    count = 0
    for path in (root / "data/pokemon/base_stats").glob("*.asm"):
        text = path.read_text()
        key = re.search(r"^\s*db DEX_(\w+)\s*;\s*pokedex id", text, re.M)
        flags = re.search(r"\btmhm\b(.*?); end", text, re.S)
        if not key or not flags or key[1] not in dex:
            continue
        n = dex.index(key[1]) + 1
        original = set(re.findall(r"\b[A-Z][A-Z0-9_]+\b", flags[1]))
        proposed = set(re.findall(r"\(`(\w+)`\)", entries[n][2].split("##### TM")[1].split("##### Tutor")[0]))
        assert original <= proposed, (n, original - proposed)
        count += len(original)
    print(f"pret/pokeyellow {revision}: 50 TM mappings and {count} original flags retained")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--pret-root", type=Path)
    args = parser.parse_args()
    tms, entries = main()
    if args.pret_root:
        audit_pret(args.pret_root, tms, entries)
    print("241 move IDs/types, 153 species, 67 TMs and 16 tutor references checked")
