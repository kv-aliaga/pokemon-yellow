# Route 7

<a id="route-7"></a>
## Route 7

Mapa — [Objetos e entradas](../../../../../data/maps/objects/Route7.asm). · [Cabeçalho](../../../../../data/maps/headers/Route7.asm) · [Script do mapa](../../../../../scripts/Route7.asm)

### Acessos

- Oeste — [Celadon City](../celadon-city.md#celadon-city).
- Leste — [Saffron City](../saffron-city.md#saffron-city).
- (18, 9) → [Route 7 Gate](route-07.md#route-7-gate) · entrada 3.
- (18, 10) → [Route 7 Gate](route-07.md#route-7-gate) · entrada 3.
- (11, 9) → [Route 7 Gate](route-07.md#route-7-gate) · entrada 1.
- (11, 10) → [Route 7 Gate](route-07.md#route-7-gate) · entrada 1.
- (5, 13) → [Underground Path Route 7](../underground-path/route-7-to-8.md#underground-path-route-7) · entrada 1.

### Placas e cenário

<a id="route-7-route7undergroundpathsigntext"></a>
#### [Placa — Path](../../../../../data/maps/objects/Route7.asm#L12)

- Posição — (3, 13).
- Diálogo — *“UNDERGROUND PATH CELADON CITY - LAVENDER TOWN”* · [Texto](../../../../../text/Route7.asm#L1)
- Rotina — [Interação](../../../../../scripts/Route7.asm#L9).

### Encontros selvagens

#### Andando
Taxa de encontro — 15/256 por verificação.
[Tabela](../../../../../data/wild/maps/Route7.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Pidgey | 20, 22 | 87/256 (33,98%) |
| Abra | 15 | 51/256 (19,92%) |
| Rattata | 20 | 39/256 (15,23%) |
| Jigglypuff | 19 | 25/256 (9,77%) |
| Vulpix | 20 | 25/256 (9,77%) |
| Pidgeotto | 24 | 16/256 (6,25%) |
| Porygon | 20 | 13/256 (5,08%) |

<a id="route-7-gate"></a>
## Route 7 Gate

Mapa — [Objetos e entradas](../../../../../data/maps/objects/Route7Gate.asm). · [Cabeçalho](../../../../../data/maps/headers/Route7Gate.asm) · [Script do mapa](../../../../../scripts/Route7Gate.asm)

### Acessos

- (0, 3) → mapa de origem · entrada 4.
- (0, 4) → mapa de origem · entrada 4.
- (5, 3) → mapa de origem · entrada 2.
- (5, 4) → mapa de origem · entrada 2.

### NPCs e objetos

<a id="route-7-gate-saffrongateguardtext"></a>
<a id="route-7-gate-saffrongateguardgeeimthirstytext"></a>
<a id="route-7-gate-saffrongateguardgivedrinktext"></a>
#### [Guarda](../../../../../data/maps/objects/Route7Gate.asm#L2)

- Sprite — [Guarda](../../../../../data/maps/objects/Route7Gate.asm#L16).
- Posição — (3, 1).
- Diálogo — *“I'm on guard duty. Gee, I'm thirsty, though! Oh, wait there, the road's closed.”* · [Texto](../../../../../text/SaffronGates.asm#L1)
- Diálogo — *“Whoa, boy! I'm parched! ... Huh? I can have this drink? Gee, thanks!”* · [Texto](../../../../../text/SaffronGates.asm#L10)
- Diálogo — *“... Glug, glug... ... Gulp... If you want to go to SAFFRON CITY... ... You can go on through. I'll share this with the other guards!”* · [Texto](../../../../../text/SaffronGates.asm#L19)
- Diálogo — *“Hi, thanks for the cool drinks!”* · [Texto](../../../../../text/SaffronGates.asm#L35)
- Rotina — [Interação](../../../../../scripts/Route5Gate.asm#L70).

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Entrada no comércio.
**Eventos de referência** — Yellow: portão de Saffron e passagem para a Route 8. Hack: ocupação da cidade.
**Conhecimento local** — O guarda conhece as regras de acesso.
**Continuidade** — Celadon atrai visitantes enquanto Saffron permanece bloqueada.

- [Guarda](../../../../../data/maps/objects/Route7Gate.asm#L16) · Interação existente · [Texto](../../../../../text/SaffronGates.asm#L1) · [Rotina](../../../../../scripts/Route5Gate.asm#L70). “A passagem subterrânea liga este lado à Route 8. A entrada fica perto de Celadon.”

- Complemento da fala anterior — “O pessoal de Celadon não deixa de vir às compras por causa do portão.”

**Exibição** — Usar a interação existente. Se a fala mencionar um acontecimento ainda não ocorrido, manter uma versão neutra até sua conclusão; confirmar a flag disponível antes de implementar a variante.
