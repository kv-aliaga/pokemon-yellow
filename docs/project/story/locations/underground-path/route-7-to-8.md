# Underground Path — rotas 7 e 8

<a id="underground-path-route-7"></a>
## Underground Path Route 7

Mapa — [Objetos e entradas](../../../../../data/maps/objects/UndergroundPathRoute7Copy.asm). · [Cabeçalho](../../../../../data/maps/headers/UndergroundPathRoute7Copy.asm) · [Script do mapa](../../../../../scripts/UndergroundPathRoute7Copy.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 6.
- (4, 7) → mapa de origem · entrada 6.
- (4, 4) → [Underground Path West East](route-7-to-8.md#underground-path-west-east) · entrada 1.

### NPCs e objetos

<a id="underground-path-route-7-undergroundpathroute7copyunusedgirltext"></a>
#### [Garota](../../../../../data/maps/objects/UndergroundPathRoute7Copy.asm#L2)

- Sprite — [Garota](../../../../../data/maps/objects/UndergroundPathRoute7Copy.asm#L16).
- Posição — (3, 2).
- Diálogo — *“I want to shop at the dept. store in CELADON but... There are so many rough looking people there.”* · [Texto](../../../../../text/UndergroundPathRoute7Copy.asm#L1)
- Rotina — [Interação](../../../../../scripts/UndergroundPathRoute7Copy.asm#L11).

<a id="underground-path-route-7-undergroundpathroute7copyunusedmiddleagedmantext"></a>
#### [Homem de meia-idade](../../../../../data/maps/objects/UndergroundPathRoute7Copy.asm#L3)

- Sprite — [Homem de meia-idade](../../../../../data/maps/objects/UndergroundPathRoute7Copy.asm#L17).
- Posição — (2, 4).
- Diálogo — *“You're here to shop in CELADON? Just step outside and head west!”* · [Texto](../../../../../text/UndergroundPathRoute7Copy.asm#L17)
- Rotina — [Interação](../../../../../scripts/UndergroundPathRoute7Copy.asm#L19).

### Cenas e interações adicionais

<a id="underground-path-route-7-undergroundpathroute7copyunusedteamrockethadahideouttext"></a>
#### Unused Team Rocket Had A Hideout

- Diálogo — *“TEAM ROCKET had a secret hideout in CELADON CITY?”* · [Texto](../../../../../text/UndergroundPathRoute7Copy.asm#L11)
- Rotina — [Interação](../../../../../scripts/UndergroundPathRoute7Copy.asm#L15).

<a id="underground-path-route-7-undergroundpathroute7copyunusedgoesundersaffrontext"></a>
#### Unused Goes Under Saffron

- Diálogo — *“The UNDERGROUND PATH goes beneath SAFFRON and leads to LAVENDER. If you're heading to CERULEAN, go to the building across the road.”* · [Texto](../../../../../text/UndergroundPathRoute7Copy.asm#L25)
- Rotina — [Interação](../../../../../scripts/UndergroundPathRoute7Copy.asm#L23).

<a id="underground-path-route-8"></a>
## Underground Path Route 8

Mapa — [Objetos e entradas](../../../../../data/maps/objects/UndergroundPathRoute8.asm). · [Cabeçalho](../../../../../data/maps/headers/UndergroundPathRoute8.asm) · [Script do mapa](../../../../../scripts/UndergroundPathRoute8.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 5.
- (4, 7) → mapa de origem · entrada 5.
- (4, 4) → [Underground Path West East](route-7-to-8.md#underground-path-west-east) · entrada 2.

### NPCs e objetos

<a id="underground-path-route-8-undergroundpathroute8girltext"></a>
#### [Garota](../../../../../data/maps/objects/UndergroundPathRoute8.asm#L2)

- Sprite — [Garota](../../../../../data/maps/objects/UndergroundPathRoute8.asm#L15).
- Posição — (3, 4).
- Diálogo — *“The dept. store in CELADON has a great selection!”* · [Texto](../../../../../text/UndergroundPathRoute8.asm#L1)
- Rotina — [Interação](../../../../../scripts/UndergroundPathRoute8.asm#L10).

<a id="underground-path-west-east"></a>
## Underground Path West East

Mapa — [Objetos e entradas](../../../../../data/maps/objects/UndergroundPathWestEast.asm). · [Cabeçalho](../../../../../data/maps/headers/UndergroundPathWestEast.asm) · [Script do mapa](../../../../../scripts/UndergroundPathWestEast.asm)

### Acessos

- (2, 5) → [Underground Path Route 7](route-7-to-8.md#underground-path-route-7) · entrada 3.
- (47, 2) → [Underground Path Route 8](route-7-to-8.md#underground-path-route-8) · entrada 3.

### Interações ocultas e cenário

#### Item oculto — Nugget

- Posição — (12, 2).
- [Declaração](../../../../../data/events/hidden_events.asm#L195).
- Ação — Pode ser recolhido ao interagir com o cenário.

#### Item oculto — Elixer

- Posição — (21, 5).
- [Declaração](../../../../../data/events/hidden_events.asm#L196).
- Ação — Pode ser recolhido ao interagir com o cenário.

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Circulação comercial.
**Eventos de referência** — Yellow: túnel entre Routes 7 e 8. Hack: sem cena própria definida.
**Conhecimento local** — Viajantes conhecem o desvio e o movimento de compras.
**Continuidade** — A passagem liga Celadon à região de Lavender.

- [Garota](../../../../../data/maps/objects/UndergroundPathRoute7Copy.asm#L16) · Interação existente · [Texto](../../../../../text/UndergroundPathRoute7Copy.asm#L1) · [Rotina](../../../../../scripts/UndergroundPathRoute7Copy.asm#L11). “Encontro gente voltando de Celadon com sacolas até os braços.”

- [Homem de meia-idade](../../../../../data/maps/objects/UndergroundPathRoute7Copy.asm#L17) · Interação existente · [Texto](../../../../../text/UndergroundPathRoute7Copy.asm#L17) · [Rotina](../../../../../scripts/UndergroundPathRoute7Copy.asm#L19). “Esta passagem economiza a volta por Saffron.”

**Exibição** — Usar a interação existente. Se a fala mencionar um acontecimento ainda não ocorrido, manter uma versão neutra até sua conclusão; confirmar a flag disponível antes de implementar a variante.
