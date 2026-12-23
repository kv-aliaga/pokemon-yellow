#!/usr/bin/env python3
"""Check the compiled-source TM matrix and move mappings against the proposal."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def main():
    proposal = (ROOT / "docs/features/move-expansion/learnset-proposal.md").read_text()
    sections = re.split(r"^#### #(\d+) — (.*)$", proposal, flags=re.M)
    rows = {}
    for number, name, section in zip(sections[1::3], sections[2::3], sections[3::3]):
        table = section.split("##### TM\n")[1].split("##### Tutor")[0]
        rows[int(number)] = (name, re.findall(r"^\| (TM|HM)(\d+) \|", table, re.M))
    ghost = proposal.split("##### Variante de encontro — Ghost Marowak")[1]
    ghost = ghost.split("###### TM\n")[1].split("###### Tutor")[0]
    ghost = re.findall(r"^\| (TM|HM)(\d+) \|", ghost, re.M)
    matrix = (ROOT / "data/moves/tm_compatibility.asm").read_text()
    encoded = re.findall(r"^\s*db ((?:\$[\da-f]{2}, ){8}\$[\da-f]{2})(?: ;.*)?$", matrix, re.M)
    assert set(rows) == set(range(1, 154))
    assert len(encoded) == 154
    for i, entries in enumerate([rows[n][1] for n in range(1, 154)] + [ghost]):
        assert len(entries) == len(set(entries)), i
        bits = 0
        for kind, number in entries:
            n = int(number)
            assert 1 <= n <= (67 if kind == "TM" else 5), (i, kind, n)
            bit = n - 1 if kind == "TM" and n <= 50 else 50 + n - 1 if kind == "HM" else 55 + n - 51
            bits |= 1 << bit
        actual = bytes(int(b[1:], 16) for b in encoded[i].split(", "))
        assert actual == bits.to_bytes(9, "little"), (i + 1, entries, actual.hex())

    constants = (ROOT / "constants/item_constants.asm").read_text()
    old = re.findall(r"^\s*add_tm (\w+)", constants, re.M)
    assert len(old) == 50
    catalog = proposal.split("## 3. TMs e localização")[1].split("## 4.")[0]
    mappings = re.findall(r"^\| TM(\d+) \| .*?\(`(\w+)`\)", catalog, re.M)
    assert [int(n) for n, _ in mappings] == list(range(1, 68))
    assert [move for _, move in mappings[:50]] == old
    expanded = (ROOT / "data/moves/tmhm_moves.asm").read_text()
    expanded = expanded.split("ExpandedTMMoves::")[1].split("ExpandedTMMovesEnd::")[0]
    moves = re.findall(r"\b[A-Z][A-Z_0-9]+\b", "\n".join(l for l in expanded.splitlines() if "db " in l))
    assert moves == [move for _, move in mappings[50:]], moves
    assert len(ghost) == 29
    print("154 TM/HM rows, 50 original and 17 expanded mappings match the proposal")


if __name__ == "__main__":
    main()
