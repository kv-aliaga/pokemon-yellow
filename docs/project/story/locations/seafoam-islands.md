# Seafoam Islands

## Descrição

Ilhas com cavernas e áreas aquáticas entre as rotas 19 e 20.

<a id="seafoam-islands-b1f"></a>
## Seafoam Islands B1F

Mapa — [Objetos e entradas](../../../../data/maps/objects/SeafoamIslandsB1F.asm). · [Cabeçalho](../../../../data/maps/headers/SeafoamIslandsB1F.asm) · [Script do mapa](../../../../scripts/SeafoamIslandsB1F.asm)

### Acessos

- (4, 2) → [Seafoam Islands B2F](seafoam-islands.md#seafoam-islands-b2f) · entrada 1.
- (7, 5) → [Seafoam Islands 1F](seafoam-islands.md#seafoam-islands-1f) · entrada 5.
- (13, 7) → [Seafoam Islands B2F](seafoam-islands.md#seafoam-islands-b2f) · entrada 3.
- (19, 15) → [Seafoam Islands B2F](seafoam-islands.md#seafoam-islands-b2f) · entrada 4.
- (23, 15) → [Seafoam Islands 1F](seafoam-islands.md#seafoam-islands-1f) · entrada 7.
- (25, 11) → [Seafoam Islands B2F](seafoam-islands.md#seafoam-islands-b2f) · entrada 6.
- (25, 3) → [Seafoam Islands 1F](seafoam-islands.md#seafoam-islands-1f) · entrada 6.

### NPCs e objetos

#### [Pedra](../../../../data/maps/objects/SeafoamIslandsB1F.asm#L2)

- Sprite — [Pedra](../../../../data/maps/objects/SeafoamIslandsB1F.asm#L20).
- Posição — (17, 6).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

#### [Pedra](../../../../data/maps/objects/SeafoamIslandsB1F.asm#L3)

- Sprite — [Pedra](../../../../data/maps/objects/SeafoamIslandsB1F.asm#L21).
- Posição — (22, 6).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/SeafoamIslands1F.asm#L1).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

### Encontros selvagens

#### Andando
Taxa de encontro — 10/256 por verificação.
[Tabela](../../../../data/wild/maps/SeafoamIslandsB1F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Zubat | 18, 27, 36 | 103/256 (40,23%) |
| Krabby | 26, 28 | 76/256 (29,69%) |
| Golbat | 27 | 25/256 (9,77%) |
| Slowpoke | 29 | 25/256 (9,77%) |
| Kingler | 28 | 13/256 (5,08%) |
| Seel | 22, 26 | 14/256 (5,47%) |

<a id="seafoam-islands-b2f"></a>
## Seafoam Islands B2F

Mapa — [Objetos e entradas](../../../../data/maps/objects/SeafoamIslandsB2F.asm). · [Cabeçalho](../../../../data/maps/headers/SeafoamIslandsB2F.asm) · [Script do mapa](../../../../scripts/SeafoamIslandsB2F.asm)

### Acessos

- (5, 3) → [Seafoam Islands B1F](seafoam-islands.md#seafoam-islands-b1f) · entrada 1.
- (5, 13) → [Seafoam Islands B3F](seafoam-islands.md#seafoam-islands-b3f) · entrada 1.
- (13, 7) → [Seafoam Islands B1F](seafoam-islands.md#seafoam-islands-b1f) · entrada 3.
- (19, 15) → [Seafoam Islands B1F](seafoam-islands.md#seafoam-islands-b1f) · entrada 4.
- (25, 3) → [Seafoam Islands B3F](seafoam-islands.md#seafoam-islands-b3f) · entrada 4.
- (25, 11) → [Seafoam Islands B1F](seafoam-islands.md#seafoam-islands-b1f) · entrada 6.
- (25, 14) → [Seafoam Islands B3F](seafoam-islands.md#seafoam-islands-b3f) · entrada 5.

### NPCs e objetos

#### [Pedra](../../../../data/maps/objects/SeafoamIslandsB2F.asm#L2)

- Sprite — [Pedra](../../../../data/maps/objects/SeafoamIslandsB2F.asm#L20).
- Posição — (18, 6).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

#### [Pedra](../../../../data/maps/objects/SeafoamIslandsB2F.asm#L3)

- Sprite — [Pedra](../../../../data/maps/objects/SeafoamIslandsB2F.asm#L21).
- Posição — (23, 6).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/SeafoamIslandsB1F.asm#L1).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..


### Interações ocultas e cenário

#### Item oculto — Nugget

- Posição — (15, 15).
- [Declaração](../../../../data/events/hidden_events.asm#L158).
- Ação — Pode ser recolhido ao interagir com o cenário.

### Encontros selvagens

#### Andando
Taxa de encontro — 10/256 por verificação.
[Tabela](../../../../data/wild/maps/SeafoamIslandsB2F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Zubat | 27, 36 | 90/256 (35,16%) |
| Krabby | 27, 29 | 64/256 (25,00%) |
| Golbat | 27, 36 | 38/256 (14,84%) |
| Kingler | 28 | 25/256 (9,77%) |
| Seel | 24 | 25/256 (9,77%) |
| Slowpoke | 31 | 11/256 (4,30%) |
| Slowbro | 31 | 3/256 (1,17%) |

<a id="seafoam-islands-b3f"></a>
## Seafoam Islands B3F

Mapa — [Objetos e entradas](../../../../data/maps/objects/SeafoamIslandsB3F.asm). · [Cabeçalho](../../../../data/maps/headers/SeafoamIslandsB3F.asm) · [Script do mapa](../../../../scripts/SeafoamIslandsB3F.asm)

### Acessos

- (5, 12) → [Seafoam Islands B2F](seafoam-islands.md#seafoam-islands-b2f) · entrada 2.
- (8, 6) → [Seafoam Islands B4F](seafoam-islands.md#seafoam-islands-b4f) · entrada 3.
- (25, 4) → [Seafoam Islands B4F](seafoam-islands.md#seafoam-islands-b4f) · entrada 4.
- (25, 3) → [Seafoam Islands B2F](seafoam-islands.md#seafoam-islands-b2f) · entrada 5.
- (25, 14) → [Seafoam Islands B2F](seafoam-islands.md#seafoam-islands-b2f) · entrada 7.
- (20, 17) → [Seafoam Islands B4F](seafoam-islands.md#seafoam-islands-b4f) · entrada 1.
- (21, 17) → [Seafoam Islands B4F](seafoam-islands.md#seafoam-islands-b4f) · entrada 2.

### NPCs e objetos

#### [Pedra](../../../../data/maps/objects/SeafoamIslandsB3F.asm#L2)

- Sprite — [Pedra](../../../../data/maps/objects/SeafoamIslandsB3F.asm#L24).
- Posição — (5, 14).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

#### [Pedra](../../../../data/maps/objects/SeafoamIslandsB3F.asm#L3)

- Sprite — [Pedra](../../../../data/maps/objects/SeafoamIslandsB3F.asm#L25).
- Posição — (3, 15).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

#### [Pedra](../../../../data/maps/objects/SeafoamIslandsB3F.asm#L4)

- Sprite — [Pedra](../../../../data/maps/objects/SeafoamIslandsB3F.asm#L26).
- Posição — (8, 14).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

#### [Pedra](../../../../data/maps/objects/SeafoamIslandsB3F.asm#L5)

- Sprite — [Pedra](../../../../data/maps/objects/SeafoamIslandsB3F.asm#L27).
- Posição — (9, 14).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

#### [Pedra](../../../../data/maps/objects/SeafoamIslandsB3F.asm#L6)

- Sprite — [Pedra](../../../../data/maps/objects/SeafoamIslandsB3F.asm#L28).
- Posição — (18, 6).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

#### [Pedra](../../../../data/maps/objects/SeafoamIslandsB3F.asm#L7)

- Sprite — [Pedra](../../../../data/maps/objects/SeafoamIslandsB3F.asm#L29).
- Posição — (19, 6).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/SeafoamIslandsB2F.asm#L1).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..


### Interações ocultas e cenário

#### Item oculto — Max Elixer

- Posição — (9, 16).
- [Declaração](../../../../data/events/hidden_events.asm#L162).
- Ação — Pode ser recolhido ao interagir com o cenário.

### Encontros selvagens

#### Andando
Taxa de encontro — 10/256 por verificação.
[Tabela](../../../../data/wild/maps/SeafoamIslandsB3F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Zubat | 27, 36 | 64/256 (25,00%) |
| Krabby | 29 | 51/256 (19,92%) |
| Golbat | 27 | 42/256 (16,41%) |
| Seel | 26, 30 | 38/256 (14,84%) |
| Kingler | 30 | 25/256 (9,77%) |
| Dewgong | 28 | 25/256 (9,77%) |
| Jynx | 30 | 11/256 (4,30%) |

#### Surf
Taxa de encontro — 5/256 por verificação.
[Tabela](../../../../data/wild/maps/SeafoamIslandsB3F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Tentacool | 20, 25, 30, 35, 40 | 179/256 (69,92%) |
| Staryu | 30 | 77/256 (30,08%) |

#### Super Rod
Distribuição após a fisgada.
[Tabela](../../../../data/wild/super_rod.asm) · [Seleção](../../../../engine/items/super_rod.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Krabby | 25 | 102/256 (39,84%) |
| Staryu | 20, 40 | 103/256 (40,23%) |
| Kingler | 35 | 51/256 (19,92%) |

<a id="seafoam-islands-b4f"></a>
## Seafoam Islands B4F

Mapa — [Objetos e entradas](../../../../data/maps/objects/SeafoamIslandsB4F.asm). · [Cabeçalho](../../../../data/maps/headers/SeafoamIslandsB4F.asm) · [Script do mapa](../../../../scripts/SeafoamIslandsB4F.asm)

### Acessos

- (20, 17) → [Seafoam Islands B3F](seafoam-islands.md#seafoam-islands-b3f) · entrada 6.
- (21, 17) → [Seafoam Islands B3F](seafoam-islands.md#seafoam-islands-b3f) · entrada 7.
- (11, 7) → [Seafoam Islands B3F](seafoam-islands.md#seafoam-islands-b3f) · entrada 2.
- (25, 4) → [Seafoam Islands B3F](seafoam-islands.md#seafoam-islands-b3f) · entrada 3.

### NPCs e objetos

#### [Pedra](../../../../data/maps/objects/SeafoamIslandsB4F.asm#L2)

- Sprite — [Pedra](../../../../data/maps/objects/SeafoamIslandsB4F.asm#L20).
- Posição — (4, 15).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

#### [Pedra](../../../../data/maps/objects/SeafoamIslandsB4F.asm#L3)

- Sprite — [Pedra](../../../../data/maps/objects/SeafoamIslandsB4F.asm#L21).
- Posição — (5, 15).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/SeafoamIslandsB3F.asm#L1).
- Presença — Aparece durante [esta cena](../../../../scripts/Route20.asm#L12).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

<a id="seafoam-islands-b4f-seafoamislandsb4farticunotext"></a>
<a id="seafoam-islands-b4f-seafoamislandsb4farticunobattletext"></a>
#### [Bird](../../../../data/maps/objects/SeafoamIslandsB4F.asm#L4)

- Sprite — [Bird](../../../../data/maps/objects/SeafoamIslandsB4F.asm#L22).
- Posição — (6, 1).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Aparece durante [esta cena](../../../../scripts/HallOfFame.asm#L115).
- Antes da batalha — *“Gyaoo!”* · [Texto](../../../../text/SeafoamIslandsB4F.asm#L1)
- Rotina — [Interação](../../../../scripts/SeafoamIslandsB4F.asm#L152).

### Placas e cenário

<a id="seafoam-islands-b4f-seafoamislandsb4fboulderssigntext"></a>
#### [Placa — Boulders](../../../../data/maps/objects/SeafoamIslandsB4F.asm#L16)

- Posição — (9, 15).
- Diálogo — *“Boulders might change the flow of water!”* · [Texto](../../../../text/SeafoamIslandsB4F.asm#L5)
- Rotina — [Interação](../../../../scripts/SeafoamIslandsB4F.asm#L168).

<a id="seafoam-islands-b4f-seafoamislandsb4fdangersigntext"></a>
#### [Placa — Danger](../../../../data/maps/objects/SeafoamIslandsB4F.asm#L17)

- Posição — (23, 1).
- Diálogo — *“DANGER Fast current!”* · [Texto](../../../../text/SeafoamIslandsB4F.asm#L11)
- Rotina — [Interação](../../../../scripts/SeafoamIslandsB4F.asm#L172).


### Interações ocultas e cenário

#### Item oculto — Ultra Ball

- Posição — (25, 17).
- [Declaração](../../../../data/events/hidden_events.asm#L166).
- Ação — Pode ser recolhido ao interagir com o cenário.

### Encontros selvagens

#### Andando
Taxa de encontro — 10/256 por verificação.
[Tabela](../../../../data/wild/maps/SeafoamIslandsB4F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Golbat | 27, 36 | 64/256 (25,00%) |
| Zubat | 36, 45 | 54/256 (21,09%) |
| Seel | 28 | 39/256 (15,23%) |
| Krabby | 30 | 38/256 (14,84%) |
| Kingler | 32 | 25/256 (9,77%) |
| Dewgong | 30 | 25/256 (9,77%) |
| Jynx | 32 | 11/256 (4,30%) |

#### Surf
Taxa de encontro — 5/256 por verificação.
[Tabela](../../../../data/wild/maps/SeafoamIslandsB4F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Tentacool | 20, 25, 30, 35, 40 | 179/256 (69,92%) |
| Staryu | 30 | 77/256 (30,08%) |

#### Super Rod
Distribuição após a fisgada.
[Tabela](../../../../data/wild/super_rod.asm) · [Seleção](../../../../engine/items/super_rod.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Krabby | 25 | 102/256 (39,84%) |
| Staryu | 20, 40 | 103/256 (40,23%) |
| Kingler | 35 | 51/256 (19,92%) |

<a id="seafoam-islands-1f"></a>
## Seafoam Islands 1F

Mapa — [Objetos e entradas](../../../../data/maps/objects/SeafoamIslands1F.asm). · [Cabeçalho](../../../../data/maps/headers/SeafoamIslands1F.asm) · [Script do mapa](../../../../scripts/SeafoamIslands1F.asm)

### Acessos

- (4, 17) → mapa de origem · entrada 1.
- (5, 17) → mapa de origem · entrada 1.
- (26, 17) → mapa de origem · entrada 2.
- (27, 17) → mapa de origem · entrada 2.
- (7, 5) → [Seafoam Islands B1F](seafoam-islands.md#seafoam-islands-b1f) · entrada 2.
- (25, 3) → [Seafoam Islands B1F](seafoam-islands.md#seafoam-islands-b1f) · entrada 7.
- (23, 15) → [Seafoam Islands B1F](seafoam-islands.md#seafoam-islands-b1f) · entrada 5.

### NPCs e objetos

#### [Pedra](../../../../data/maps/objects/SeafoamIslands1F.asm#L2)

- Sprite — [Pedra](../../../../data/maps/objects/SeafoamIslands1F.asm#L20).
- Posição — (18, 10).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

#### [Pedra](../../../../data/maps/objects/SeafoamIslands1F.asm#L3)

- Sprite — [Pedra](../../../../data/maps/objects/SeafoamIslands1F.asm#L21).
- Posição — (26, 7).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

### Encontros selvagens

#### Andando
Taxa de encontro — 15/256 por verificação.
[Tabela](../../../../data/wild/maps/SeafoamIslands1F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Zubat | 9, 18, 27, 36 | 114/256 (44,53%) |
| Krabby | 25, 27 | 90/256 (35,16%) |
| Slowpoke | 28, 30 | 38/256 (14,84%) |
| Golbat | 27, 36 | 14/256 (5,47%) |

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Correntes e mistério.
**Eventos de referência** — Yellow: correntes, pedras e Articuno. Hack: sem cena própria definida.
**Conhecimento local** — Não há interlocutores humanos regulares na caverna.
**Continuidade** — Routes 19 e 20 permitem relatos externos sobre a travessia.

**Diálogos** — Sem NPC humano com fala própria identificado neste local. Preserve os encontros e interações existentes. Use relatos nas áreas vizinhas indicadas na continuidade.

[Articuno e pedras](../../../../data/maps/objects/SeafoamIslandsB4F.asm) pertencem à exploração da caverna. Os relatos costeiros cabem aos nadadores das Routes 19 e 20.
