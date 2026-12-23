#!/usr/bin/env python3
"""Compare Yellow learnsets against the versioned proposal."""
from pathlib import Path
import argparse
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text()


def move_ids():
    result = {}
    value = 0
    for line in read("constants/move_constants.asm").splitlines():
        reset = re.match(r"\s*const_def(?: \$([0-9a-fA-F]+))?", line)
        const = re.match(r"\s*const (\w+)", line)
        if reset:
            value = int(reset[1], 16) if reset[1] else 0
        elif const:
            result[const[1]] = value
            value += 1
        elif re.match(r"\s*const_skip", line):
            value += 1
    return result


def proposal():
    text = read("docs/features/move-expansion/learnset-proposal.md")
    result = {}
    for m in re.finditer(r"^#### #(\d{3}) — ([^\n]+)\n(.*?)(?=^#### #|^## |\Z)", text, re.M | re.S):
        levels = m[3].split("##### Level up")[1].split("##### TM")[0]
        rows = [(int(a), b) for a, b in re.findall(r"^\| (\d+) \| .*?\(`([A-Z0-9_]+)`\)", levels, re.M)]
        assert rows and rows == sorted(rows, key=lambda r: r[0]), m[1]
        assert len({move for _, move in rows}) == len(rows), m[1]
        result[int(m[1])] = (m[2], rows, m[3])
    assert set(result) == set(range(1, 154))
    return result


def source():
    dex = re.findall(r"const DEX_(\w+)", read("constants/pokedex_constants.asm")) + ["MISSINGNO"]
    order = re.findall(r"^\s*db (DEX_\w+|0)", read("data/pokemon/dex_order.asm"), re.M)
    order = [x.removeprefix("DEX_") for x in order]
    asm = read("data/pokemon/evos_moves.asm")
    ptrs = re.findall(r"^\s*dw (\w+)EvosMoves", asm.split("EvosMovesPointerTable:")[1].split("assert_table_length")[0], re.M)
    assert len(order) == len(ptrs)
    mapping = {}
    for key, label in zip(order, ptrs):
        if key in dex:
            mapping.setdefault(key, label)
    mapping["MISSINGNO"] = "MissingNo20"
    stats = {}
    for path in (ROOT / "data/pokemon/base_stats").glob("*.asm"):
        t = path.read_text()
        m = re.search(r"^\s*db DEX_(\w+)\s*;\s*pokedex id", t, re.M)
        if m:
            stats[m[1]] = t
    stats["HO_OH"] = read("data/pokemon/base_stats/ho_oh.asm")
    stats["MISSINGNO"] = read("data/pokemon/base_stats.asm").split("MissingNoBaseStats::")[1]
    return dex, mapping, stats, asm


def check(first, last, audit_only, baseline_ref=None):
    entries = proposal()
    dex, mapping, stats, asm = source()
    baseline = None
    if baseline_ref:
        if not re.fullmatch(r"[0-9a-fA-F]{7,40}(?:[~^][0-9]*)*", baseline_ref):
            raise ValueError("baseline-ref must be a commit hash with optional ancestry suffixes")
        baseline = subprocess.check_output(
            ["git", "show", "--end-of-options", f"{baseline_ref}:data/pokemon/evos_moves.asm"], text=True)
    for n in range(first, last + 1):
        name, rows, _ = entries[n]
        key = dex[n - 1]
        label = mapping[key]
        block = re.search(r"^" + label + r"EvosMoves:\n(.*?)(?=^\w+EvosMoves:|\Z)", asm, re.M | re.S)[1]
        old = [(int(a), b) for a, b in re.findall(r"^\s*db (\d+), (\w+)", block, re.M)]
        assert {m for _, m in old} <= {m for _, m in rows}, name
        if baseline:
            prior = re.search(r"^" + label + r"EvosMoves:\n(.*?)(?=^\w+EvosMoves:|\Z)", baseline, re.M | re.S)
            assert prior, (name, label)
            original = {move for _, move in re.findall(r"^\s*db (\d+), (\w+)", prior[1], re.M)}
            assert original <= {move for _, move in rows}, (name, original - {move for _, move in rows})
        if audit_only:
            continue
        m = re.search(r"^\s*db ([A-Z0-9_, ]+) ; level 1 learnset", stats[key], re.M)
        if key == "MISSINGNO":
            initial = re.findall(r"^\s*db ([A-Z_0-9, ]+)\n", stats[key], re.M)
            initial = next(x for x in initial if "TACKLE" in x)
        else:
            initial = m[1]
        initial = [x.strip() for x in initial.split(",") if x.strip() != "NO_MOVE"]
        assert initial == [move for lv, move in rows if lv == 1], (name, initial)
        assert [(lv, move) for lv, move in old if lv != 1] == [(lv, move) for lv, move in rows if lv != 1], name
    print(f"Yellow learnsets #{first:03}–#{last:03}: {'original moves retained' if audit_only else 'match proposal'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--first", type=int, default=1)
    parser.add_argument("--last", type=int, default=153)
    parser.add_argument("--audit-original", action="store_true")
    parser.add_argument("--baseline-ref", help="Git revision containing the original level tables")
    args = parser.parse_args()
    check(args.first, args.last, args.audit_original, args.baseline_ref)
