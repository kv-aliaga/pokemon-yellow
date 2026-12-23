#!/usr/bin/env python3
"""Generate the current move inventory from the Yellow learnset proposal."""
import argparse
import csv
import io
import re
from pathlib import Path

from check_learnset_proposal import ROOT, move_ids, proposal, read


def inventory():
    text = read("docs/features/move-expansion/learnset-proposal.md")
    entries = proposal()
    ids = move_ids()
    catalog = {}
    coverage = text.split("## 5.")[1].split("## 6.")[0]
    for name, move, typ, total, level, tm, tutor in re.findall(
        r"^\| (.*?) \(`(\w+)`\) \| (\w+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|",
        coverage, re.M
    ):
        catalog[move] = dict(name=name, type=typ, coverage=(int(total), int(level), int(tm), int(tutor)))
    assert len(catalog) == 241
    tm_catalog = {move: prefix + number for prefix, number, move in re.findall(
        r"^\| (TM|HM)(\d+) \| .*?\(`(\w+)`\)", text.split("## 3.")[1].split("## 4.")[0], re.M)}
    hm_moves = re.findall(r"^\s*add_hm (\w+)", read("constants/item_constants.asm"), re.M)
    assert len(hm_moves) == 5
    tm_catalog.update({move: f"HM{i:02}" for i, move in enumerate(hm_moves, 1)})
    tutor_catalog = {move: "TUT" + number for number, move in re.findall(
        r"^\| TUT(\d+) \| .*?\(`(\w+)`\)", text, re.M)}
    assert not set(tm_catalog).intersection(tutor_catalog)
    families = {move: [set(), set(), set()] for move in catalog}

    def add(root, body, levels):
        for _, move in levels:
            families[move][0].add(root)
        for prefix, number, move in re.findall(
            r"^\| (TM|HM)(\d+) \| .*?\(`(\w+)`\)", body.split("##### TM")[1].split("##### Tutor")[0], re.M
        ):
            families[move][1].add(root)
        for move in re.findall(r"^\| .*?\(`(\w+)`\) \| \w+ \| TUT\d+ \|",
                               body.split("##### Tutor")[1].split("#####")[0], re.M):
            families[move][2].add(root)

    for _, (_, levels, body) in entries.items():
        body = body.split("##### Variante de encontro")[0]
        root = re.search(r"\*\*Linhagem\*\* — ([^\n]+)", body)[1].split(" → ")[0].strip()
        add(root, body, levels)
    ghost = text.split("##### Variante de encontro — Ghost Marowak")[1].split("#### #106")[0]
    ghost_levels = [(int(n), move) for n, move in re.findall(r"^\| (\d+) \| .*?\(`(\w+)`\)", ghost.split("Level up")[1].split("TM")[0], re.M)]
    add("Cubone", ghost, ghost_levels)

    rows = []
    for move in sorted(catalog, key=ids.__getitem__):
        item = catalog[move]
        level, tm, tutor = families[move]
        # The proposal's TM column includes HMs and its union includes the ghost form.
        calculated = (len(level | tm | tutor), len(level), len(tm), len(tutor))
        assert calculated == item["coverage"], (move, calculated, item["coverage"])
        tm_id = tm_catalog.get(move, "")
        rows.append({
            "id": ids[move], "move": move, "nome": item["name"], "tipo": item["type"],
            "TM": tm_id if tm_id.startswith("TM") else "",
            "HM": tm_id if tm_id.startswith("HM") else "",
            "tutor": tutor_catalog.get(move, ""),
            "linhagens_level_up": len(level),
            "linhagens_level_up_nomes": " | ".join(sorted(level)),
        })
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Verify the generated files are current")
    args = parser.parse_args()
    rows = inventory()
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    csv_text = buffer.getvalue()
    md = ["# Inventário de golpes", "",
          "Gerado por `python3 tools/inventory_moves.py` a partir da proposta atual. Cada linhagem conta uma vez por golpe, incluindo golpes iniciais de nível 1. Ghost Marowak pertence à linhagem de Cubone. A coluna TM indica a máquina que oferece o golpe, mesmo quando a compatibilidade é restrita. As espécies compatíveis com cada método constam na proposta.",
          "", "| ID | Golpe | Tipo | TM | HM | Tutor | Linhagens por nível |",
          "|---:|---|---|---|---|---|---:|"]
    for r in rows:
        md.append(f"| {r['id']} | {r['nome']} (`{r['move']}`) | {r['tipo']} | {r['TM'] or '—'} | {r['HM'] or '—'} | {r['tutor'] or '—'} | {r['linhagens_level_up']} |")
    outputs = {
        ROOT / "docs/features/move-expansion/move-inventory.csv": csv_text,
        ROOT / "docs/features/move-expansion/move-inventory.md": "\n".join(md) + "\n",
    }
    for path, content in outputs.items():
        encoded = content.encode()
        if args.check:
            assert path.read_bytes() == encoded, f"Outdated: {path}"
        else:
            path.write_bytes(encoded)
    print(f"{len(rows)} moves, {sum(bool(r['TM']) for r in rows)} TMs, "
          f"{sum(bool(r['HM']) for r in rows)} HMs, {sum(bool(r['tutor']) for r in rows)} tutors")


if __name__ == "__main__":
    main()
