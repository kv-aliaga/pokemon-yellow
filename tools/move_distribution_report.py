#!/usr/bin/env python3
"""Generate the Yellow move inventory and charts from the assembly tables."""
from pathlib import Path
from collections import Counter
import re
import html

ROOT = Path(__file__).resolve().parents[1]
TYPES = {
    "NORMAL": "Normal", "FIGHTING": "Lutador", "FLYING": "Voador",
    "POISON": "Veneno", "GROUND": "Terra", "ROCK": "Pedra",
    "BUG": "Inseto", "GHOST": "Fantasma", "STEEL": "Aço",
    "FIRE": "Fogo", "WATER": "Água", "GRASS": "Planta",
    "ELECTRIC": "Elétrico", "PSYCHIC_TYPE": "Psíquico", "ICE": "Gelo",
    "DRAGON": "Dragão", "DARK": "Sombrio", "FAIRY": "Fada",
}
SPECIAL = {"FIRE", "WATER", "GRASS", "ELECTRIC", "PSYCHIC_TYPE", "ICE", "DRAGON", "DARK", "FAIRY"}
COLORS = {"Físico": "#3976ce", "Especial": "#a34fc4", "Status": "#cf7828"}

def main():
    source = (ROOT / "data/moves/moves.asm").read_text()
    rows = re.findall(r'^\s*move\s+(\w+),\s*(\w+),\s*(\d+),\s*(\w+),\s*(\d+),\s*(\d+)', source, re.M)
    names = re.findall(r'^\s*li "([^"]+)"', (ROOT / "data/moves/names.asm").read_text(), re.M)
    constants = (ROOT / "constants/move_constants.asm").read_text()
    original = constants.split("; Moves do double duty")[0]
    expansion = constants.split("const_def $a6", 1)[1].split("DEF NUM_ATTACKS", 1)[0] if "const_def $a6" in constants else ""
    ids = re.findall(r'^\s*const (\w+)', original + "\n" + expansion, re.M)
    assert len(rows) == len(names) == len(ids) - 1
    assert [r[0] for r in rows] == ids[1:]
    categories = Counter()
    types = Counter()
    table = []
    for (move, effect, power, typ, accuracy, pp), name in zip(rows, names):
        category = "Status" if int(power) == 0 else "Especial" if typ in SPECIAL else "Físico"
        categories[category] += 1
        types[typ] += 1
        cells = [name, TYPES[typ], category, power, accuracy + "%", pp, effect]
        table.append("<tr>" + "".join("<td>" + html.escape(c) + "</td>" for c in cells) + "</tr>")
    total = len(rows)
    stops = []
    angle = 0
    legend = []
    for category, color in COLORS.items():
        count = categories[category]
        end = angle + count / total * 360
        stops.append(f"{color} {angle:.5f}deg {end:.5f}deg")
        angle = end
        legend.append(f'<li><i style="background:{color}"></i>{category} — {count} ({count/total:.1%})</li>')
    bars = []
    for typ, count in types.most_common():
        bars.append(f'<div class="barrow"><span>{TYPES[typ]}</span><div class="track"><div class="bar" style="width:{count/max(types.values())*100:.2f}%"></div></div><b>{count}</b></div>')
    page = """<!doctype html><html lang="pt-BR"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Golpes de Pokémon Yellow</title><style>
*{box-sizing:border-box}body{margin:0;background:#101827;color:#e8edf5;font:16px system-ui,sans-serif}main{max-width:1060px;margin:auto;padding:28px 18px}h1,h2{line-height:1.2}p{color:#bdc9db;line-height:1.55}section{background:#1b2638;border:1px solid #344257;border-radius:16px;padding:22px;margin:20px 0}.pie{width:210px;aspect-ratio:1;border-radius:50%;background:conic-gradient(STOPS)}.flex{display:flex;align-items:center;gap:32px;flex-wrap:wrap}ul{list-style:none;padding:0;line-height:2.2}i{display:inline-block;width:13px;height:13px;border-radius:3px;margin-right:9px}.barrow{display:grid;grid-template-columns:85px 1fr 35px;gap:10px;align-items:center;margin:9px 0;font-size:14px}.track{background:#29364c;border-radius:6px;overflow:hidden}.bar{height:17px;background:#52b8aa;border-radius:6px}.scroll{overflow:auto}table{border-collapse:collapse;width:100%;font-size:14px;white-space:nowrap}td,th{text-align:left;padding:9px;border-bottom:1px solid #344257}th{color:#9edbd2}input,select{background:#101827;color:inherit;border:1px solid #52627b;border-radius:8px;padding:10px;margin:0 8px 14px 0}small{color:#aebbd0}
</style><main><h1>Mapa de golpes</h1><p>TOTAL golpes cadastrados na versão local de Pokémon Yellow.</p>
<section><h2>Categoria</h2><div class="flex"><div class="pie" role="img" aria-label="Distribuição por categoria"></div><ul>LEGEND</ul></div>
<p>Potência zero é contada como status. Para os demais golpes, a categoria segue o tipo conforme o limite SPECIAL do motor. Golpes de dano fixo entram na categoria do tipo para esta contagem, embora possam usar regras próprias de dano.</p></section>
<section><h2>Quantidade de golpes por tipo</h2>BARS<p>Cada golpe conta uma vez pelo tipo registrado na tabela. Tipos sem golpes foram omitidos.</p></section>
<section><h2>Inventário</h2><input id="search" placeholder="Buscar golpe, tipo ou efeito" aria-label="Buscar"><select id="category" aria-label="Categoria"><option value="">Todas as categorias</option><option>Físico</option><option>Especial</option><option>Status</option></select><div class="scroll"><table><thead><tr><th>Golpe</th><th>Tipo</th><th>Categoria</th><th>Potência</th><th>Precisão</th><th>PP</th><th>Efeito</th></tr></thead><tbody>ROWS</tbody></table></div></section>
<small>Fontes: data/moves/moves.asm, data/moves/names.asm, constants/type_constants.asm e engine/battle/core.asm. Precisão exibida conforme a tabela.</small></main>
<script>const filter=()=>{let q=document.querySelector('#search').value.toLowerCase(),c=document.querySelector('#category').value;document.querySelectorAll('tbody tr').forEach(r=>r.hidden=!(r.textContent.toLowerCase().includes(q)&&(!c||r.cells[2].textContent===c)))};document.querySelector('#search').oninput=filter;document.querySelector('#category').onchange=filter;</script></html>"""
    page = page.replace("STOPS", ",".join(stops)).replace("TOTAL", str(total)).replace("LEGEND", "".join(legend)).replace("BARS", "".join(bars)).replace("ROWS", "".join(table))
    output = ROOT / "docs/analysis/move-distribution.html"
    output.write_text(page)
    print(f"{output}: {total} golpes; {dict(categories)}; {len(types)} tipos")

if __name__ == "__main__":
    main()
