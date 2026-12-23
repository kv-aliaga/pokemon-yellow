# Route 2

<a id="route-2"></a>
## Route 2

Mapa — [Objetos e entradas](../../../../../data/maps/objects/Route2.asm). · [Cabeçalho](../../../../../data/maps/headers/Route2.asm) · [Script do mapa](../../../../../scripts/Route2.asm)

### Acessos

- Norte — [Pewter City](../pewter-city.md#pewter-city).
- Sul — [Viridian City](../viridian-city.md#viridian-city).
- (12, 9) → [Digletts Cave Route 2](route-02.md#digletts-cave-route-2) · entrada 1.
- (3, 11) → [Viridian Forest North Gate](../viridian-forest.md#viridian-forest-north-gate) · entrada 2.
- (15, 19) → [Route 2 Trade House](route-02.md#route-2-trade-house) · entrada 1.
- (16, 35) → [Route 2 Gate](route-02.md#route-2-gate) · entrada 2.
- (15, 39) → [Route 2 Gate](route-02.md#route-2-gate) · entrada 3.
- (3, 43) → [Viridian Forest South Gate](../viridian-forest.md#viridian-forest-south-gate) · entrada 3.
- (17, 35) → [Route 2 Gate](route-02.md#route-2-gate) · entrada 2.

### NPCs e objetos

#### [Item no chão](../../../../../data/maps/objects/Route2.asm#L2)

- Sprite — [Poké Ball](../../../../../data/maps/objects/Route2.asm#L22).
- Posição — (13, 54).
- Estado inicial — visível em [objetos alternáveis](../../../../../data/maps/toggleable_objects.asm).
- Item — Moon Stone.
- Interação — [PickUpItemText](../shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../../data/maps/objects/Route2.asm#L3)

- Sprite — [Poké Ball](../../../../../data/maps/objects/Route2.asm#L23).
- Posição — (13, 45).
- Estado inicial — visível em [objetos alternáveis](../../../../../data/maps/toggleable_objects.asm).
- Item — HP Up.
- Interação — [PickUpItemText](../shared-interactions.md#compartilhada-pickupitemtext)..

### Placas e cenário

<a id="route-2-route2signtext"></a>
#### [Placa](../../../../../data/maps/objects/Route2.asm#L18)

- Posição — (5, 65).
- Diálogo — *“ROUTE 2 VIRIDIAN CITY - PEWTER CITY”* · [Texto](../../../../../text/Route2.asm#L1)
- Rotina — [Interação](../../../../../scripts/Route2.asm#L11).

<a id="route-2-route2diglettscavesigntext"></a>
#### [Placa — Cave](../../../../../data/maps/objects/Route2.asm#L19)

- Posição — (11, 11).
- Diálogo — *“DIGLETT's CAVE”* · [Texto](../../../../../text/Route2.asm#L7)
- Rotina — [Interação](../../../../../scripts/Route2.asm#L15).

### Encontros selvagens

#### Andando
Taxa de encontro — 25/256 por verificação.
[Tabela](../../../../../data/wild/maps/Route2.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Rattata | 3–4 | 87/256 (33,98%) |
| Pidgey | 3, 5, 7 | 79/256 (30,86%) |
| Nidoran_M | 4 | 39/256 (15,23%) |
| Nidoran_F | 4, 6 | 38/256 (14,84%) |
| Mr_Mime | 5 | 13/256 (5,08%) |

<a id="digletts-cave-route-2"></a>
## Digletts Cave Route 2

Mapa — [Objetos e entradas](../../../../../data/maps/objects/DiglettsCaveRoute2.asm). · [Cabeçalho](../../../../../data/maps/headers/DiglettsCaveRoute2.asm) · [Script do mapa](../../../../../scripts/DiglettsCaveRoute2.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 1.
- (3, 7) → mapa de origem · entrada 1.
- (4, 4) → [Digletts Cave](../digletts-cave.md#digletts-cave) · entrada 1.

### NPCs e objetos

<a id="digletts-cave-route-2-diglettscaveroute2fishinggurutext"></a>
#### [Mestre da pesca](../../../../../data/maps/objects/DiglettsCaveRoute2.asm#L2)

- Sprite — [Mestre da pesca](../../../../../data/maps/objects/DiglettsCaveRoute2.asm#L15).
- Posição — (3, 3).
- Diálogo — *“I went to ROCK TUNNEL, but it's dark and scary. If a Pokémon's FLASH could light it up...”* · [Texto](../../../../../text/DiglettsCaveRoute2.asm#L1)
- Rotina — [Interação](../../../../../scripts/DiglettsCaveRoute2.asm#L10).

<a id="route-2-trade-house"></a>
## Route 2 Trade House

Mapa — [Objetos e entradas](../../../../../data/maps/objects/Route2TradeHouse.asm). · [Cabeçalho](../../../../../data/maps/headers/Route2TradeHouse.asm) · [Script do mapa](../../../../../scripts/Route2TradeHouse.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 3.
- (3, 7) → mapa de origem · entrada 3.

### NPCs e objetos

<a id="route-2-trade-house-route2tradehousescientisttext"></a>
#### [Cientista](../../../../../data/maps/objects/Route2TradeHouse.asm#L2)

- Sprite — [Cientista](../../../../../data/maps/objects/Route2TradeHouse.asm#L15).
- Posição — (2, 4).
- Diálogo — *“A fainted Pokémon can't fight. But, it can still use moves like CUT!”* · [Texto](../../../../../text/Route2TradeHouse.asm#L1)
- Rotina — [Interação](../../../../../scripts/Route2TradeHouse.asm#L9).

<a id="route-2-trade-house-route2tradehousegameboykidtext"></a>
#### [Gameboy Kid](../../../../../data/maps/objects/Route2TradeHouse.asm#L3)

- Sprite — [Gameboy Kid](../../../../../data/maps/objects/Route2TradeHouse.asm#L16).
- Posição — (4, 1).
- Recebe do jogador **CLEFAIRY** e entrega **MR_MIME** (apelido MILES). [Diálogos](../shared-interactions.md#servico-trocas) · [Dados](../../../../../data/events/trades.asm).
- Rotina — [Interação](../../../../../scripts/Route2TradeHouse.asm#L13).

<a id="route-2-gate"></a>
## Route 2 Gate

Mapa — [Objetos e entradas](../../../../../data/maps/objects/Route2Gate.asm). · [Cabeçalho](../../../../../data/maps/headers/Route2Gate.asm) · [Script do mapa](../../../../../scripts/Route2Gate.asm)

### Acessos

- (4, 0) → mapa de origem · entrada 4.
- (5, 0) → mapa de origem · entrada 4.
- (4, 7) → mapa de origem · entrada 5.
- (5, 7) → mapa de origem · entrada 5.

### NPCs e objetos

<a id="route-2-gate-route2gateoaksaidetext"></a>
#### [Cientista](../../../../../data/maps/objects/Route2Gate.asm#L2)

- Sprite — [Cientista](../../../../../data/maps/objects/Route2Gate.asm#L17).
- Posição — (1, 4).
- Após receber o item — *“The HM FLASH lights even the darkest dungeons.”* · [Texto](../../../../../text/Route2Gate.asm#L1)
- Rotina — [Interação](../../../../../scripts/Route2Gate.asm#L9).

<a id="route-2-gate-route2gateyoungstertext"></a>
#### [Jovem treinador](../../../../../data/maps/objects/Route2Gate.asm#L3)

- Sprite — [Jovem treinador](../../../../../data/maps/objects/Route2Gate.asm#L18).
- Posição — (5, 4).
- Movimento — Horizontal.
- Diálogo — *“Once a Pokémon learns FLASH, you can get through ROCK TUNNEL.”* · [Texto](../../../../../text/Route2Gate.asm#L7)
- Rotina — [Interação](../../../../../scripts/Route2Gate.asm#L38).

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Passagem entre cidade e mata.
**Eventos de referência** — Yellow: acesso à floresta e à Diglett’s Cave. Hack: sem cena própria definida.
**Conhecimento local** — Viajantes conhecem os acessos; pesquisadores observam Pokémon locais.
**Continuidade** — Viridian fica para trás e a floresta prepara Pewter.

- [Cientista](../../../../../data/maps/objects/Route2Gate.asm#L17) · Interação existente · [Texto](../../../../../text/Route2Gate.asm#L1) · [Rotina](../../../../../scripts/Route2Gate.asm#L9). “Os Pokémon da mata deixam sinais nas folhas. Repare antes de entrar.”

- [Jovem treinador](../../../../../data/maps/objects/Route2Gate.asm#L18) · Interação existente · [Texto](../../../../../text/Route2Gate.asm#L7) · [Rotina](../../../../../scripts/Route2Gate.asm#L38). “Os Diglett cavaram uma passagem até perto de Vermilion.”

**Exibição** — Usar a interação existente. Se a fala mencionar um acontecimento ainda não ocorrido, manter uma versão neutra até sua conclusão; confirmar a flag disponível antes de implementar a variante.

### Expansão de diálogos

Propostas adicionais para objetos existentes. Preservar as ações, condições e informações funcionais da rotina original. O trecho proposto substitui a fala de ambientação ou pode ser inserido no ponto indicado após a preservação das mensagens obrigatórias.

- [Mestre da pesca](../../../../../data/maps/objects/DiglettsCaveRoute2.asm#L15) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../../text/DiglettsCaveRoute2.asm#L1) · [Rotina](../../../../../scripts/DiglettsCaveRoute2.asm#L10). “No túnel escuro, uma luz faz diferença. Ouvi dizer que certos Pokémon conseguem iluminar a passagem.”
  - Original catalogado — `I went to ROCK TUNNEL, but it's dark and scary. If a Pokémon's FLASH could light it up...`.
  - Exibição — Interação existente em DiglettsCaveRoute2. Manter as condições originais; conferir o ponto de inserção na rotina.
