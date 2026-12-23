# Cerulean Cave

## Descrição

Caverna na região de Cerulean, com acesso e encontro especial ligados ao pós-jogo da hack.


## Referências narrativas

[Cena de Mewtwo no pós-jogo](../postgame/cerulean-cave.md) registra a conversa e a condição de reaparecimento planejadas para a hack.

## Encontros especiais

### Mewtwo no subsolo

O objeto do subsolo chama o encontro com Mewtwo e usa o evento EVENT_BEAT_MEWTWO. A conversa e o reaparecimento após rematch fazem parte do [planejamento do pós-jogo](../postgame/cerulean-cave.md).

[Script](../../../../scripts/CeruleanCaveB1F.asm).

<a id="cerulean-cave-2f"></a>
## Cerulean Cave 2F

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeruleanCave2F.asm). · [Cabeçalho](../../../../data/maps/headers/CeruleanCave2F.asm) · [Script do mapa](../../../../scripts/CeruleanCave2F.asm)

### Acessos

- (29, 1) → [Cerulean Cave 1F](cerulean-cave.md#cerulean-cave-1f) · entrada 3.
- (22, 6) → [Cerulean Cave 1F](cerulean-cave.md#cerulean-cave-1f) · entrada 4.
- (19, 7) → [Cerulean Cave 1F](cerulean-cave.md#cerulean-cave-1f) · entrada 5.
- (9, 1) → [Cerulean Cave 1F](cerulean-cave.md#cerulean-cave-1f) · entrada 6.
- (1, 3) → [Cerulean Cave 1F](cerulean-cave.md#cerulean-cave-1f) · entrada 7.
- (3, 11) → [Cerulean Cave 1F](cerulean-cave.md#cerulean-cave-1f) · entrada 8.

### NPCs e objetos

#### [Item no chão](../../../../data/maps/objects/CeruleanCave2F.asm#L2)

- Sprite — [Poké Ball](../../../../data/maps/objects/CeruleanCave2F.asm#L21).
- Posição — (0, 11).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Rare Candy.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/CeruleanCave2F.asm#L3)

- Sprite — [Poké Ball](../../../../data/maps/objects/CeruleanCave2F.asm#L22).
- Posição — (16, 7).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Ultra Ball.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/CeruleanCave2F.asm#L4)

- Sprite — [Poké Ball](../../../../data/maps/objects/CeruleanCave2F.asm#L23).
- Posição — (19, 11).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Max Revive.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/CeruleanCave2F.asm#L5)

- Sprite — [Poké Ball](../../../../data/maps/objects/CeruleanCave2F.asm#L24).
- Posição — (27, 9).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Full Restore.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..


### Interações ocultas e cenário

#### Item oculto — Pp Up

- Posição — (16, 13).
- [Declaração](../../../../data/events/hidden_events.asm#L146).
- Ação — Pode ser recolhido ao interagir com o cenário.

### Encontros selvagens

#### Andando
Taxa de encontro — 15/256 por verificação.
[Tabela](../../../../data/wild/maps/CeruleanCave2F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Golbat | 52, 57 | 102/256 (39,84%) |
| Graveler | 50 | 39/256 (15,23%) |
| Sandslash | 56 | 25/256 (9,77%) |
| Rhyhorn | 50 | 25/256 (9,77%) |
| Ditto | 60 | 25/256 (9,77%) |
| Gloom | 58 | 13/256 (5,08%) |
| Weepinbell | 58 | 13/256 (5,08%) |
| Rhydon | 58, 60 | 14/256 (5,47%) |

<a id="cerulean-cave-b1f"></a>
## Cerulean Cave B1F

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeruleanCaveB1F.asm). · [Cabeçalho](../../../../data/maps/headers/CeruleanCaveB1F.asm) · [Script do mapa](../../../../scripts/CeruleanCaveB1F.asm)

### Acessos

- (3, 6) → [Cerulean Cave 1F](cerulean-cave.md#cerulean-cave-1f) · entrada 9.

### NPCs e objetos

<a id="cerulean-cave-b1f-ceruleancaveb1fmewtwotext"></a>
<a id="cerulean-cave-b1f-mewtwobattletext"></a>
#### [Pokémon](../../../../data/maps/objects/CeruleanCaveB1F.asm#L2)

- Sprite — [Pokémon](../../../../data/maps/objects/CeruleanCaveB1F.asm#L17).
- Posição — (27, 13).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Aparece durante [esta cena](../../../../scripts/HallOfFame.asm#L115).
- Antes da batalha — *“Mew!”* · [Texto](../../../../text/CeruleanCaveB1F.asm#L1)
- Rotina — [Interação](../../../../scripts/CeruleanCaveB1F.asm#L30).

#### [Item no chão](../../../../data/maps/objects/CeruleanCaveB1F.asm#L3)

- Sprite — [Poké Ball](../../../../data/maps/objects/CeruleanCaveB1F.asm#L18).
- Posição — (26, 1).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Ultra Ball.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/CeruleanCaveB1F.asm#L4)

- Sprite — [Poké Ball](../../../../data/maps/objects/CeruleanCaveB1F.asm#L19).
- Posição — (2, 13).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Ultra Ball.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/CeruleanCaveB1F.asm#L5)

- Sprite — [Poké Ball](../../../../data/maps/objects/CeruleanCaveB1F.asm#L20).
- Posição — (3, 13).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Max Revive.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/CeruleanCaveB1F.asm#L6)

- Sprite — [Poké Ball](../../../../data/maps/objects/CeruleanCaveB1F.asm#L21).
- Posição — (15, 3).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Max Elixer.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..


### Interações ocultas e cenário

#### Item oculto — Pp Up

- Posição — (8, 14).
- [Declaração](../../../../data/events/hidden_events.asm#L150).
- Ação — Pode ser recolhido ao interagir com o cenário.

### Encontros selvagens

#### Andando
Taxa de encontro — 25/256 por verificação.
[Tabela](../../../../data/wild/maps/CeruleanCaveB1F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Golbat | 54, 59 | 102/256 (39,84%) |
| Graveler | 55 | 39/256 (15,23%) |
| Rhyhorn | 52 | 25/256 (9,77%) |
| Rhydon | 62 | 25/256 (9,77%) |
| Ditto | 60, 65 | 38/256 (14,84%) |
| Chansey | 56 | 13/256 (5,08%) |
| Lickitung | 50, 55 | 14/256 (5,47%) |

#### Super Rod
Distribuição após a fisgada.
[Tabela](../../../../data/wild/super_rod.asm) · [Seleção](../../../../engine/items/super_rod.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Goldeen | 30 | 102/256 (39,84%) |
| Seaking | 40, 50, 60 | 154/256 (60,16%) |

<a id="cerulean-cave-1f"></a>
## Cerulean Cave 1F

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeruleanCave1F.asm). · [Cabeçalho](../../../../data/maps/headers/CeruleanCave1F.asm) · [Script do mapa](../../../../scripts/CeruleanCave1F.asm)

### Acessos

- (24, 17) → mapa de origem · entrada 7.
- (25, 17) → mapa de origem · entrada 7.
- (27, 1) → [Cerulean Cave 2F](cerulean-cave.md#cerulean-cave-2f) · entrada 1.
- (23, 7) → [Cerulean Cave 2F](cerulean-cave.md#cerulean-cave-2f) · entrada 2.
- (18, 9) → [Cerulean Cave 2F](cerulean-cave.md#cerulean-cave-2f) · entrada 3.
- (7, 1) → [Cerulean Cave 2F](cerulean-cave.md#cerulean-cave-2f) · entrada 4.
- (1, 3) → [Cerulean Cave 2F](cerulean-cave.md#cerulean-cave-2f) · entrada 5.
- (3, 11) → [Cerulean Cave 2F](cerulean-cave.md#cerulean-cave-2f) · entrada 6.
- (0, 6) → [Cerulean Cave B1F](cerulean-cave.md#cerulean-cave-b1f) · entrada 1.

### NPCs e objetos

#### [Item no chão](../../../../data/maps/objects/CeruleanCave1F.asm#L2)

- Sprite — [Poké Ball](../../../../data/maps/objects/CeruleanCave1F.asm#L24).
- Posição — (29, 16).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Rare Candy.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/CeruleanCave1F.asm#L3)

- Sprite — [Poké Ball](../../../../data/maps/objects/CeruleanCave1F.asm#L25).
- Posição — (7, 11).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Max Elixer.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/CeruleanCave1F.asm#L4)

- Sprite — [Poké Ball](../../../../data/maps/objects/CeruleanCave1F.asm#L26).
- Posição — (29, 9).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Max Revive.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/CeruleanCave1F.asm#L5)

- Sprite — [Poké Ball](../../../../data/maps/objects/CeruleanCave1F.asm#L27).
- Posição — (18, 3).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Ultra Ball.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..


### Interações ocultas e cenário

#### Item oculto — Pp Up

- Posição — (18, 7).
- [Declaração](../../../../data/events/hidden_events.asm#L399).
- Ação — Pode ser recolhido ao interagir com o cenário.

### Encontros selvagens

#### Andando
Taxa de encontro — 10/256 por verificação.
[Tabela](../../../../data/wild/maps/CeruleanCave1F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Golbat | 50, 55 | 102/256 (39,84%) |
| Graveler | 45 | 39/256 (15,23%) |
| Gloom | 55 | 25/256 (9,77%) |
| Weepinbell | 55 | 25/256 (9,77%) |
| Sandslash | 52 | 25/256 (9,77%) |
| Venomoth | 54 | 13/256 (5,08%) |
| Parasect | 54 | 13/256 (5,08%) |
| Ditto | 55, 60 | 14/256 (5,47%) |

#### Super Rod
Distribuição após a fisgada.
[Tabela](../../../../data/wild/super_rod.asm) · [Seleção](../../../../engine/items/super_rod.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Goldeen | 25 | 102/256 (39,84%) |
| Seaking | 35, 45, 55 | 154/256 (60,16%) |

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Autonomia e isolamento.
**Eventos de referência** — Yellow: encontro com Mewtwo. Hack: conversa após a Liga e retorno após rematch se derrotado.
**Referências narrativas** — [cerulean-cave](../postgame/cerulean-cave.md).
**Conhecimento local** — A presença de Mewtwo conhece sua experiência; moradores só conhecem rumores.
**Continuidade** — A fuga de Viridian encontra aqui sua consequência.

- [Pokémon](../../../../data/maps/objects/CeruleanCaveB1F.asm#L17) · Conversa proposta com Mewtwo · [Texto](../../../../text/CeruleanCaveB1F.asm#L1) · [Rotina](../../../../scripts/CeruleanCaveB1F.asm#L30). “Passei tempo demais ouvindo ordens. Agora escolho onde ficar.”

  Continuação opcional de Mewtwo — “Havia algo mudando no vidro comigo. Nunca soube se também queria sair.”

**Exibição** — Fala exclusiva de Mewtwo após a Liga; o segundo trecho é opcional na mesma conversa. A conversa e a condição de acesso são planejadas.
