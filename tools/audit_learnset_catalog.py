#!/usr/bin/env python3
"""Audit identifiers and references in the reviewed Yellow learning catalog."""
import re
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
    assert set(tutors) == set(range(1, 49)) and len(set(tutors.values())) == 48
    assert len(set(re.findall(r"^\| TUT\d+ \| .*? \| .*? \| .*? \| ([^|]+) \|", text, re.M))) > 0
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
    print("241 move IDs/types, 153 species, 67 TMs and 48 tutor references checked")


if __name__ == "__main__":
    main()
