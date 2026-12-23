# Route 1

<a id="route-1"></a>
## Route 1

Mapa — [Objetos e entradas](../../../../../data/maps/objects/Route1.asm). · [Cabeçalho](../../../../../data/maps/headers/Route1.asm) · [Script do mapa](../../../../../scripts/Route1.asm)

### Acessos

- Norte — [Viridian City](../viridian-city.md#viridian-city).
- Sul — [Pallet Town](../pallet-town.md#pallet-town).

### NPCs e objetos

<a id="route-1-route1youngster1text"></a>
#### [Jovem treinador](../../../../../data/maps/objects/Route1.asm#L2)

- Sprite — [Jovem treinador](../../../../../data/maps/objects/Route1.asm#L14).
- Posição — (5, 24).
- Movimento — Vertical.
- Diálogo — *“Hi! I work at a Pokémon MART. It's a convenient shop, so please visit us in VIRIDIAN CITY. I know, I'll give you a sample! Here you go!”* · [Texto](../../../../../text/Route1.asm#L1)
- Ao receber — *“&lt;PLAYER&gt; got [wStringBuffer] !”* · [Texto](../../../../../text/Route1.asm#L15)
- Ao receber — *“We also carry Poké Balls for catching Pokémon!”* · [Texto](../../../../../text/Route1.asm#L22)
- Sem espaço na mochila — *“You have too much stuff with you!”* · [Texto](../../../../../text/Route1.asm#L28)
- Rotina — [Interação](../../../../../scripts/Route1.asm#L11).

<a id="route-1-route1youngster2text"></a>
#### [Jovem treinador](../../../../../data/maps/objects/Route1.asm#L3)

- Sprite — [Jovem treinador](../../../../../data/maps/objects/Route1.asm#L15).
- Posição — (15, 13).
- Movimento — Horizontal.
- Diálogo — *“See those ledges along the road? It's a bit scary, but you can jump from them. You can get back to PALLET TOWN quicker that way.”* · [Texto](../../../../../text/Route1.asm#L33)
- Rotina — [Interação](../../../../../scripts/Route1.asm#L16).

### Placas e cenário

<a id="route-1-route1signtext"></a>
#### [Placa](../../../../../data/maps/objects/Route1.asm#L11)

- Posição — (9, 27).
- Diálogo — *“ROUTE 1 PALLET TOWN - VIRIDIAN CITY”* · [Texto](../../../../../text/Route1.asm#L46)
- Rotina — [Interação](../../../../../scripts/Route1.asm#L21).

### Encontros selvagens

#### Andando
Taxa de encontro — 25/256 por verificação.
[Tabela](../../../../../data/wild/maps/Route1.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Pidgey | 2–7 | 179/256 (69,92%) |
| Rattata | 2–4 | 77/256 (30,08%) |

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Primeiros passos e confiança.
**Eventos de referência** — Yellow: ligação Pallet–Viridian e degraus de mão única. Hack: partida com Pikachu.
**Conhecimento local** — Treinadores conhecem a estrada e seus parceiros.
**Continuidade** — Pallet apresenta o vínculo; Viridian amplia a jornada.

- [Jovem treinador](../../../../../data/maps/objects/Route1.asm#L14) · Interação existente · [Texto](../../../../../text/Route1.asm#L1) · [Rotina](../../../../../scripts/Route1.asm#L11). “Se andar junto do seu Pokémon, ele aprende a acompanhar seu ritmo.”

- [Jovem treinador](../../../../../data/maps/objects/Route1.asm#L15) · Interação existente · [Texto](../../../../../text/Route1.asm#L33) · [Rotina](../../../../../scripts/Route1.asm#L16). “Esses degraus ajudam na volta a Pallet. Só dá para saltar deste lado.”

**Exibição** — Usar a interação existente. Se a fala mencionar um acontecimento ainda não ocorrido, manter uma versão neutra até sua conclusão; confirmar a flag disponível antes de implementar a variante.
