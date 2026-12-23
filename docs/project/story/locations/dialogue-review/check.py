"""Verifica as propostas de fala e gera o relatório de revisão editorial."""
from pathlib import Path
from difflib import SequenceMatcher
from itertools import combinations
import argparse
import hashlib
import json
import re
import sys
import unicodedata

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MARKER = "## Worldbuilding — proposta de diálogos"
STOP = set("a o as os de da do das dos e em no na nos nas um uma que por para com eu se meu minha seu sua ao os ele ela".split())


def normalize(text):
    text = unicodedata.normalize("NFKD", text.lower())
    return " ".join(re.findall(r"[a-z0-9]+", "".join(c for c in text if not unicodedata.combining(c))))


def words(text):
    return set(normalize(text).split()) - STOP


def collect():
    result = {}
    for path in sorted(ROOT.rglob("*.md")):
        if HERE in path.parents:
            continue
        text = path.read_text()
        if MARKER not in text:
            continue
        section = text.split(MARKER, 1)[1]
        key = path.relative_to(ROOT).with_suffix("").as_posix()
        for index, quote in enumerate(re.findall(r"“([^”]+)”", section), 1):
            result[f"{key}:{index}"] = quote
    return result


def fingerprint(text):
    return hashlib.sha256(text.encode()).hexdigest()


def pair_key(a, b):
    return " | ".join(sorted((a, b)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", action="store_true")
    parser.add_argument("--candidates", action="store_true")
    args = parser.parse_args()
    texts = collect()
    reviews = json.loads((HERE / "reviews.json").read_text())
    decisions = json.loads((HERE / "decisions.json").read_text())
    errors = []
    for key in sorted(texts.keys() | reviews.keys()):
        if key not in texts or key not in reviews:
            errors.append(f"{key}: fala ou revisão ausente")
        elif reviews[key]["sha256"] != fingerprint(texts[key]):
            errors.append(f"{key}: fala alterada; revisar contribuição e comparações")
        elif not all(reviews[key].get(field) for field in ("family", "contribution", "review", "knowledge", "perspective")) or reviews[key]["review"] != "distinta":
            errors.append(f"{key}: revisão incompleta")
    related = {key: set() for key in texts}
    candidates = {}
    for a, b in combinations(texts, 2):
        x, y = texts[a], texts[b]
        na, nb = normalize(x), normalize(y)
        wa, wb = words(x), words(y)
        overlap = len(wa & wb) / max(1, len(wa | wb))
        ratio = SequenceMatcher(None, na, nb).ratio()
        same_family = a in reviews and b in reviews and reviews[a]["family"] == reviews[b]["family"]
        if same_family:
            if reviews[a]["contribution"] == reviews[b]["contribution"]:
                errors.append(f"{a} | {b}: contribuição repetida na mesma família")
            related[a].add(b)
            related[b].add(a)
        if na == nb or ratio >= .70 or (overlap >= .45 and len(wa & wb) >= 3):
            pair = pair_key(a, b)
            candidates[pair] = (round(ratio, 2), round(overlap, 2))
            related[a].add(b)
            related[b].add(a)
            if na == nb:
                errors.append(f"{pair}: duplicação literal normalizada")
            elif not decisions.get(pair):
                errors.append(f"{pair}: comparação pendente")
    if args.candidates:
        for pair, score in candidates.items():
            a, b = pair.split(" | ")
            print(pair, score, decisions.get(pair, "PENDENTE"))
            print(" ", texts[a], "\n ", texts[b])
    if args.report:
        lines = ["# Revisão dos diálogos", "",
                 "Gerado por `python3 check.py --report`. Cada entrada corresponde a uma fala proposta, incluindo variantes. A contribuição é a distinção editorial registrada em reviews.json.", "",
                 "A comparação cobre todos os pares. A família identifica assuntos próximos; as referências mostram as contribuições a confrontar. Os pares com semelhança textual alta exigem uma decisão em decisions.json. A análise semântica depende da revisão humana.", ""]
        for key, text in texts.items():
            review = reviews.get(key, {})
            path = key.rsplit(":", 1)[0] + ".md"
            lines += [f"### [{key}](../{path})", "", f"> {text}", "",
                      f"- Contribuição — {review.get('contribution', 'pendente')}",
                      f"- Família — {review.get('family', 'pendente')}",
                      f"- Fonte de conhecimento — {review.get('knowledge', 'pendente')}",
                      f"- Perspectiva — {review.get('perspective', 'pendente')}",
                      f"- Revisão — {review.get('review', 'pendente')}"]
            if related[key]:
                for other in sorted(related[key]):
                    detail = reviews.get(other, {}).get("contribution", "pendente")
                    decision = decisions.get(pair_key(key, other), "Assuntos próximos, contribuições distintas na revisão editorial.")
                    lines.append(f"- Comparar com `{other}` ({detail}) — {decision}")
            else:
                lines.append("- Nenhuma aproximação textual ou família compartilhada registrada.")
            lines.append("")
        (HERE / "report.md").write_text("\n".join(lines))
    print(f"{len(texts)} falas, {len(candidates)} pares textuais, {len(errors)} pendências")
    if errors:
        print("\n".join(errors))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
