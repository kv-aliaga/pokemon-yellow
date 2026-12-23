# Safari Zone

## Descrição

Área de exploração ligada a Fuchsia, dividida em setores e casas de descanso.

<a id="safari-zone-gate"></a>
## Safari Zone Gate

Mapa — [Objetos e entradas](../../../../data/maps/objects/SafariZoneGate.asm). · [Cabeçalho](../../../../data/maps/headers/SafariZoneGate.asm) · [Script do mapa](../../../../scripts/SafariZoneGate.asm)

### Acessos

- (3, 5) → mapa de origem · entrada 5.
- (4, 5) → mapa de origem · entrada 5.
- (3, 0) → [Safari Zone Center](safari-zone.md#safari-zone-center) · entrada 1.
- (4, 0) → [Safari Zone Center](safari-zone.md#safari-zone-center) · entrada 2.

### NPCs e objetos

<a id="safari-zone-gate-safarizonegatesafarizoneworker1text"></a>
<a id="safari-zone-gate-safarizonegatesafarizoneworker1wouldyouliketojointext"></a>
<a id="safari-zone-gate-safarizonegatesafarizoneworker1leavingearlytext"></a>
<a id="safari-zone-gate-safarizonegatesafarizoneworker1goodhaulcomeagaintext"></a>
#### [Funcionário da Safari Zone](../../../../data/maps/objects/SafariZoneGate.asm#L2)

- Sprite — [Funcionário da Safari Zone](../../../../data/maps/objects/SafariZoneGate.asm#L17).
- Posição — (6, 2).
- Diálogo — *“Welcome to the SAFARI ZONE!”* · [Texto](../../../../text/SafariZoneGate.asm#L1)
- Diálogo — *“I'm sorry, but you have to pay to enter.”* · [Texto](../../../../text/SafariZoneGate.asm#L147)
- Diálogo — *“You can't enter without paying!”* · [Texto](../../../../text/SafariZoneGate.asm#L153)
- Diálogo — *“I said, no money, no entry!”* · [Texto](../../../../text/SafariZoneGate.asm#L158)
- Diálogo — *“Read my lips, NO! Get it?”* · [Texto](../../../../text/SafariZoneGate.asm#L163)
- Diálogo — *“You're persistent, aren't you? OK, you can go in for free, but just this once!”* · [Texto](../../../../text/SafariZoneGate.asm#L132)
- Diálogo — *“Oh, all right, pay me what you have.”* · [Texto](../../../../text/SafariZoneGate.asm#L120)
- Diálogo — *“But, I can't give you all 30 BALLs.”* · [Texto](../../../../text/SafariZoneGate.asm#L127)
- Diálogo — *“¥500: 30 BALLS, 500 steps. ¥1500: 100 BALLS, no step limit! Choose a mode.”* · [Texto](../../../../text/SafariZoneGate.asm#L26)
- Diálogo — *“That'll be ¥ [wPriceTemp, $c3] , please! We only use a special Poké Ball here.”* · [Texto](../../../../text/SafariZoneGate.asm#L36)
- Ao receber — *“&lt;PLAYER&gt; received 30 SAFARI BALLs!”* · [Texto](../../../../text/SafariZoneGate.asm#L48)
- Diálogo — *“We'll call you on the PA when you run out of time or SAFARI BALLs!”* · [Texto](../../../../text/SafariZoneGate.asm#L60)
- Ao receber — *“&lt;PLAYER&gt; received 100 SAFARI BALLs!”* · [Texto](../../../../text/SafariZoneGate.asm#L54)
- Diálogo — *“We'll call you on the PA when you run out of SAFARI BALLs!”* · [Texto](../../../../text/SafariZoneGate.asm#L69)
- Diálogo — *“OK! Please come again!”* · [Texto](../../../../text/SafariZoneGate.asm#L78)
- Diálogo — *“Oops! Not enough money!”* · [Texto](../../../../text/SafariZoneGate.asm#L83)
- Diálogo — *“Leaving early?”* · [Texto](../../../../text/SafariZoneGate.asm#L6)
- Diálogo — *“Please return any SAFARI BALLs you have left.”* · [Texto](../../../../text/SafariZoneGate.asm#L10)
- Diálogo — *“Good Luck!”* · [Texto](../../../../text/SafariZoneGate.asm#L16)
- Diálogo — *“Did you get a good haul? Come again!”* · [Texto](../../../../text/SafariZoneGate.asm#L20)
- Rotina — [Interação](../../../../scripts/SafariZoneGate.asm#L156).

<a id="safari-zone-gate-safarizonegatesafarizoneworker2text"></a>
#### [Funcionário da Safari Zone](../../../../data/maps/objects/SafariZoneGate.asm#L3)

- Sprite — [Funcionário da Safari Zone](../../../../data/maps/objects/SafariZoneGate.asm#L18).
- Posição — (1, 4).
- Diálogo — *“Hi! Is it your first time here?”* · [Texto](../../../../text/SafariZoneGate.asm#L88)
- Após receber o item — *“SAFARI ZONE has 4 zones in it. Each zone has different kinds of Pokémon. Use SAFARI BALLs to catch them! When you run out of time or SAFARI BALLs, it's game over for you! Before you go, open an unused Pokémon BOX so there's room for new Pokémon!”* · [Texto](../../../../text/SafariZoneGate.asm#L93)
- Diálogo — *“Sorry, you're a regular here!”* · [Texto](../../../../text/SafariZoneGate.asm#L115)
- Rotina — [Interação](../../../../scripts/SafariZoneGate.asm#L211).


### Interações ocultas e cenário

#### Item oculto — Nugget

- Posição — (10, 1) (inacessível segundo a declaração).
- [Declaração](../../../../data/events/hidden_events.asm#L547).
- Ação — Pode ser recolhido ao interagir com o cenário.

<a id="safari-zone-east"></a>
## Safari Zone East

Mapa — [Objetos e entradas](../../../../data/maps/objects/SafariZoneEast.asm). · [Cabeçalho](../../../../data/maps/headers/SafariZoneEast.asm) · [Script do mapa](../../../../scripts/SafariZoneEast.asm)

### Acessos

- (0, 4) → [Safari Zone North](safari-zone.md#safari-zone-north) · entrada 7.
- (0, 5) → [Safari Zone North](safari-zone.md#safari-zone-north) · entrada 8.
- (0, 22) → [Safari Zone Center](safari-zone.md#safari-zone-center) · entrada 7.
- (0, 23) → [Safari Zone Center](safari-zone.md#safari-zone-center) · entrada 7.
- (25, 9) → [Safari Zone East Rest House](safari-zone.md#safari-zone-east-rest-house) · entrada 1.

### NPCs e objetos

#### [Item no chão](../../../../data/maps/objects/SafariZoneEast.asm#L2)

- Sprite — [Poké Ball](../../../../data/maps/objects/SafariZoneEast.asm#L23).
- Posição — (21, 10).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Full Restore.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/SafariZoneEast.asm#L3)

- Sprite — [Poké Ball](../../../../data/maps/objects/SafariZoneEast.asm#L24).
- Posição — (3, 7).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Max Potion.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/SafariZoneEast.asm#L4)

- Sprite — [Poké Ball](../../../../data/maps/objects/SafariZoneEast.asm#L25).
- Posição — (20, 13).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Carbos.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/SafariZoneEast.asm#L5)

- Sprite — [Poké Ball](../../../../data/maps/objects/SafariZoneEast.asm#L26).
- Posição — (15, 12).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — TM Egg Bomb.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

### Placas e cenário

<a id="safari-zone-east-safarizoneeastresthousesigntext"></a>
#### [Placa — House](../../../../data/maps/objects/SafariZoneEast.asm#L18)

- Posição — (26, 10).
- Diálogo — *“REST HOUSE”* · [Texto](../../../../text/SafariZoneEast.asm#L1)
- Rotina — [Interação](../../../../scripts/SafariZoneEast.asm#L14).

<a id="safari-zone-east-safarizoneeasttrainertipstext"></a>
#### [Tips](../../../../data/maps/objects/SafariZoneEast.asm#L19)

- Posição — (6, 4).
- Diálogo — *“TRAINER TIPS The remaining time declines only while you walk!”* · [Texto](../../../../text/SafariZoneEast.asm#L5)
- Rotina — [Interação](../../../../scripts/SafariZoneEast.asm#L18).

<a id="safari-zone-east-safarizoneeastsigntext"></a>
#### [Placa](../../../../data/maps/objects/SafariZoneEast.asm#L20)

- Posição — (5, 23).
- Diálogo — *“CENTER AREA NORTH: AREA 2”* · [Texto](../../../../text/SafariZoneEast.asm#L13)
- Rotina — [Interação](../../../../scripts/SafariZoneEast.asm#L22).

### Encontros selvagens

#### Andando
Taxa de encontro — 30/256 por verificação.
[Tabela](../../../../data/wild/maps/SafariZoneEast.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Nidoran_M | 21 | 51/256 (19,92%) |
| Nidoran_F | 29 | 51/256 (19,92%) |
| Exeggcute | 22, 26 | 52/256 (20,31%) |
| Tauros | 21 | 25/256 (9,77%) |
| Nidorina | 32 | 25/256 (9,77%) |
| Cubone | 19 | 25/256 (9,77%) |
| Marowak | 24 | 13/256 (5,08%) |
| Chansey | 21 | 11/256 (4,30%) |
| Scyther | 15 | 3/256 (1,17%) |

#### Super Rod
Distribuição após a fisgada.
[Tabela](../../../../data/wild/super_rod.asm) · [Seleção](../../../../engine/items/super_rod.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Magikarp | 5, 10, 15 | 229/256 (89,45%) |
| Dratini | 15 | 27/256 (10,55%) |

<a id="safari-zone-north"></a>
## Safari Zone North

Mapa — [Objetos e entradas](../../../../data/maps/objects/SafariZoneNorth.asm). · [Cabeçalho](../../../../data/maps/headers/SafariZoneNorth.asm) · [Script do mapa](../../../../scripts/SafariZoneNorth.asm)

### Acessos

- (2, 35) → [Safari Zone West](safari-zone.md#safari-zone-west) · entrada 1.
- (3, 35) → [Safari Zone West](safari-zone.md#safari-zone-west) · entrada 2.
- (8, 35) → [Safari Zone West](safari-zone.md#safari-zone-west) · entrada 3.
- (9, 35) → [Safari Zone West](safari-zone.md#safari-zone-west) · entrada 4.
- (20, 35) → [Safari Zone Center](safari-zone.md#safari-zone-center) · entrada 5.
- (21, 35) → [Safari Zone Center](safari-zone.md#safari-zone-center) · entrada 6.
- (39, 30) → [Safari Zone East](safari-zone.md#safari-zone-east) · entrada 1.
- (39, 31) → [Safari Zone East](safari-zone.md#safari-zone-east) · entrada 2.
- (35, 3) → [Safari Zone North Rest House](safari-zone.md#safari-zone-north-rest-house) · entrada 1.

### NPCs e objetos

#### [Item no chão](../../../../data/maps/objects/SafariZoneNorth.asm#L2)

- Sprite — [Poké Ball](../../../../data/maps/objects/SafariZoneNorth.asm#L27).
- Posição — (25, 1).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Protein.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/SafariZoneNorth.asm#L3)

- Sprite — [Poké Ball](../../../../data/maps/objects/SafariZoneNorth.asm#L28).
- Posição — (19, 7).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — TM Skull Bash.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

### Placas e cenário

<a id="safari-zone-north-safarizonenorthresthousesigntext"></a>
#### [Placa — House](../../../../data/maps/objects/SafariZoneNorth.asm#L20)

- Posição — (36, 4).
- Diálogo — *“REST HOUSE”* · [Texto](../../../../text/SafariZoneNorth.asm#L1)
- Rotina — [Interação](../../../../scripts/SafariZoneNorth.asm#L14).

<a id="safari-zone-north-safarizonenorthtrainertips1text"></a>
#### [1](../../../../data/maps/objects/SafariZoneNorth.asm#L21)

- Posição — (4, 25).
- Diálogo — *“TRAINER TIPS The SECRET HOUSE is still ahead!”* · [Texto](../../../../text/SafariZoneNorth.asm#L5)
- Rotina — [Interação](../../../../scripts/SafariZoneNorth.asm#L18).

<a id="safari-zone-north-safarizonenorthsigntext"></a>
#### [Placa](../../../../data/maps/objects/SafariZoneNorth.asm#L22)

- Posição — (13, 31).
- Diálogo — *“AREA 2”* · [Texto](../../../../text/SafariZoneNorth.asm#L12)
- Rotina — [Interação](../../../../scripts/SafariZoneNorth.asm#L22).

<a id="safari-zone-north-safarizonenorthtrainertips2text"></a>
#### [2](../../../../data/maps/objects/SafariZoneNorth.asm#L23)

- Posição — (19, 33).
- Diálogo — *“TRAINER TIPS Pokémon hide in tall grass! Zigzag through grassy areas to flush them out.”* · [Texto](../../../../text/SafariZoneNorth.asm#L16)
- Rotina — [Interação](../../../../scripts/SafariZoneNorth.asm#L26).

<a id="safari-zone-north-safarizonenorthtrainertips3text"></a>
#### [3](../../../../data/maps/objects/SafariZoneNorth.asm#L24)

- Posição — (26, 28).
- Diálogo — *“TRAINER TIPS Win a free HM for finding the SECRET HOUSE!”* · [Texto](../../../../text/SafariZoneNorth.asm#L27)
- Rotina — [Interação](../../../../scripts/SafariZoneNorth.asm#L30).

### Encontros selvagens

#### Andando
Taxa de encontro — 30/256 por verificação.
[Tabela](../../../../data/wild/maps/SafariZoneNorth.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Nidoran_M | 36 | 51/256 (19,92%) |
| Nidoran_F | 14 | 51/256 (19,92%) |
| Exeggcute | 20 | 39/256 (15,23%) |
| Rhyhorn | 25 | 25/256 (9,77%) |
| Nidorina | 23 | 25/256 (9,77%) |
| Kangaskhan | 28, 33 | 38/256 (14,84%) |
| Cubone | 16 | 13/256 (5,08%) |
| Scyther | 25 | 11/256 (4,30%) |
| Pinsir | 15 | 3/256 (1,17%) |

#### Super Rod
Distribuição após a fisgada.
[Tabela](../../../../data/wild/super_rod.asm) · [Seleção](../../../../engine/items/super_rod.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Magikarp | 5, 10, 15 | 229/256 (89,45%) |
| Dratini | 15 | 27/256 (10,55%) |

<a id="safari-zone-west"></a>
## Safari Zone West

Mapa — [Objetos e entradas](../../../../data/maps/objects/SafariZoneWest.asm). · [Cabeçalho](../../../../data/maps/headers/SafariZoneWest.asm) · [Script do mapa](../../../../scripts/SafariZoneWest.asm)

### Acessos

- (20, 0) → [Safari Zone North](safari-zone.md#safari-zone-north) · entrada 1.
- (21, 0) → [Safari Zone North](safari-zone.md#safari-zone-north) · entrada 2.
- (26, 0) → [Safari Zone North](safari-zone.md#safari-zone-north) · entrada 3.
- (27, 0) → [Safari Zone North](safari-zone.md#safari-zone-north) · entrada 4.
- (29, 22) → [Safari Zone Center](safari-zone.md#safari-zone-center) · entrada 3.
- (29, 23) → [Safari Zone Center](safari-zone.md#safari-zone-center) · entrada 4.
- (3, 3) → [Safari Zone Secret House](safari-zone.md#safari-zone-secret-house) · entrada 1.
- (11, 11) → [Safari Zone West Rest House](safari-zone.md#safari-zone-west-rest-house) · entrada 1.

### NPCs e objetos

#### [Item no chão](../../../../data/maps/objects/SafariZoneWest.asm#L2)

- Sprite — [Poké Ball](../../../../data/maps/objects/SafariZoneWest.asm#L27).
- Posição — (8, 20).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Max Potion.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/SafariZoneWest.asm#L3)

- Sprite — [Poké Ball](../../../../data/maps/objects/SafariZoneWest.asm#L28).
- Posição — (9, 7).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — TM Double Team.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/SafariZoneWest.asm#L4)

- Sprite — [Poké Ball](../../../../data/maps/objects/SafariZoneWest.asm#L29).
- Posição — (18, 18).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Max Revive.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/SafariZoneWest.asm#L5)

- Sprite — [Poké Ball](../../../../data/maps/objects/SafariZoneWest.asm#L30).
- Posição — (19, 7).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Gold Teeth.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

### Placas e cenário

<a id="safari-zone-west-safarizonewestresthousesigntext"></a>
#### [Placa — House](../../../../data/maps/objects/SafariZoneWest.asm#L21)

- Posição — (12, 12).
- Diálogo — *“REST HOUSE”* · [Texto](../../../../text/SafariZoneWest.asm#L1)
- Rotina — [Interação](../../../../scripts/SafariZoneWest.asm#L15).

<a id="safari-zone-west-safarizonewestfindwardensteethsigntext"></a>
#### [Placa — Teeth](../../../../data/maps/objects/SafariZoneWest.asm#L22)

- Posição — (17, 3).
- Diálogo — *“REQUEST NOTICE Please find the SAFARI WARDEN's lost GOLD TEETH. They're around here somewhere. Reward offered! Contact: WARDEN”* · [Texto](../../../../text/SafariZoneWest.asm#L5)
- Rotina — [Interação](../../../../scripts/SafariZoneWest.asm#L19).

<a id="safari-zone-west-safarizonewesttrainertipstext"></a>
#### [Tips](../../../../data/maps/objects/SafariZoneWest.asm#L23)

- Posição — (26, 4).
- Diálogo — *“TRAINER TIPS Zone Exploration Campaign! The Search for the SECRET HOUSE!”* · [Texto](../../../../text/SafariZoneWest.asm#L18)
- Rotina — [Interação](../../../../scripts/SafariZoneWest.asm#L23).

<a id="safari-zone-west-safarizonewestsigntext"></a>
#### [Placa](../../../../data/maps/objects/SafariZoneWest.asm#L24)

- Posição — (24, 22).
- Diálogo — *“AREA 3 EAST: CENTER AREA”* · [Texto](../../../../text/SafariZoneWest.asm#L28)
- Rotina — [Interação](../../../../scripts/SafariZoneWest.asm#L27).


### Interações ocultas e cenário

#### Item oculto — Revive

- Posição — (6, 5).
- [Declaração](../../../../data/events/hidden_events.asm#L142).
- Ação — Pode ser recolhido ao interagir com o cenário.

### Encontros selvagens

#### Andando
Taxa de encontro — 30/256 por verificação.
[Tabela](../../../../data/wild/maps/SafariZoneWest.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Nidoran_M | 29 | 51/256 (19,92%) |
| Nidoran_F | 21 | 51/256 (19,92%) |
| Exeggcute | 22, 26 | 52/256 (20,31%) |
| Tauros | 21 | 25/256 (9,77%) |
| Nidorino | 32 | 25/256 (9,77%) |
| Cubone | 19 | 25/256 (9,77%) |
| Marowak | 24 | 13/256 (5,08%) |
| Pinsir | 25 | 11/256 (4,30%) |
| Tangela | 27 | 3/256 (1,17%) |

#### Super Rod
Distribuição após a fisgada.
[Tabela](../../../../data/wild/super_rod.asm) · [Seleção](../../../../engine/items/super_rod.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Magikarp | 5, 10, 15 | 229/256 (89,45%) |
| Dratini | 15 | 27/256 (10,55%) |

<a id="safari-zone-center"></a>
## Safari Zone Center

Mapa — [Objetos e entradas](../../../../data/maps/objects/SafariZoneCenter.asm). · [Cabeçalho](../../../../data/maps/headers/SafariZoneCenter.asm) · [Script do mapa](../../../../scripts/SafariZoneCenter.asm)

### Acessos

- (14, 25) → [Safari Zone Gate](safari-zone.md#safari-zone-gate) · entrada 3.
- (15, 25) → [Safari Zone Gate](safari-zone.md#safari-zone-gate) · entrada 4.
- (0, 10) → [Safari Zone West](safari-zone.md#safari-zone-west) · entrada 5.
- (0, 11) → [Safari Zone West](safari-zone.md#safari-zone-west) · entrada 6.
- (14, 0) → [Safari Zone North](safari-zone.md#safari-zone-north) · entrada 5.
- (15, 0) → [Safari Zone North](safari-zone.md#safari-zone-north) · entrada 6.
- (29, 10) → [Safari Zone East](safari-zone.md#safari-zone-east) · entrada 3.
- (29, 11) → [Safari Zone East](safari-zone.md#safari-zone-east) · entrada 4.
- (17, 19) → [Safari Zone Center Rest House](safari-zone.md#safari-zone-center-rest-house) · entrada 1.

### NPCs e objetos

#### [Item no chão](../../../../data/maps/objects/SafariZoneCenter.asm#L2)

- Sprite — [Poké Ball](../../../../data/maps/objects/SafariZoneCenter.asm#L23).
- Posição — (14, 10).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Nugget.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

### Placas e cenário

<a id="safari-zone-center-safarizonecenterresthousesigntext"></a>
#### [Placa — House](../../../../data/maps/objects/SafariZoneCenter.asm#L19)

- Posição — (18, 20).
- Diálogo — *“REST HOUSE”* · [Texto](../../../../text/SafariZoneCenter.asm#L1)
- Rotina — [Interação](../../../../scripts/SafariZoneCenter.asm#L10).

<a id="safari-zone-center-safarizonecentertrainertipssigntext"></a>
#### [Placa — Tips](../../../../data/maps/objects/SafariZoneCenter.asm#L20)

- Posição — (14, 22).
- Diálogo — *“TRAINER TIPS Press the START Button to check remaining time!”* · [Texto](../../../../text/SafariZoneCenter.asm#L5)
- Rotina — [Interação](../../../../scripts/SafariZoneCenter.asm#L14).

### Encontros selvagens

#### Andando
Taxa de encontro — 30/256 por verificação.
[Tabela](../../../../data/wild/maps/SafariZoneCenter.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Nidoran_M | 14 | 51/256 (19,92%) |
| Nidoran_F | 36 | 51/256 (19,92%) |
| Exeggcute | 24 | 39/256 (15,23%) |
| Rhyhorn | 20 | 25/256 (9,77%) |
| Nidorino | 23 | 25/256 (9,77%) |
| Parasect | 27, 32 | 38/256 (14,84%) |
| Paras | 27 | 13/256 (5,08%) |
| Tangela | 22 | 11/256 (4,30%) |
| Chansey | 7 | 3/256 (1,17%) |

#### Super Rod
Distribuição após a fisgada.
[Tabela](../../../../data/wild/super_rod.asm) · [Seleção](../../../../engine/items/super_rod.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Magikarp | 5, 10 | 178/256 (69,53%) |
| Dratini | 10 | 51/256 (19,92%) |
| Dragonair | 15 | 27/256 (10,55%) |

<a id="safari-zone-center-rest-house"></a>
## Safari Zone Center Rest House

Mapa — [Objetos e entradas](../../../../data/maps/objects/SafariZoneCenterRestHouse.asm). · [Cabeçalho](../../../../data/maps/headers/SafariZoneCenterRestHouse.asm) · [Script do mapa](../../../../scripts/SafariZoneCenterRestHouse.asm)

### Acessos

- (2, 7) → [Safari Zone Center](safari-zone.md#safari-zone-center) · entrada 9.
- (3, 7) → [Safari Zone Center](safari-zone.md#safari-zone-center) · entrada 9.

### NPCs e objetos

<a id="safari-zone-center-rest-house-safarizonecenterresthousegirltext"></a>
#### [Garota](../../../../data/maps/objects/SafariZoneCenterRestHouse.asm#L2)

- Sprite — [Garota](../../../../data/maps/objects/SafariZoneCenterRestHouse.asm#L16).
- Posição — (3, 2).
- Rotina — [Interação](../../../../scripts/SafariZoneCenterRestHouse.asm#L35).

<a id="safari-zone-center-rest-house-safarizonecenterresthousescientisttext"></a>
#### [Cientista](../../../../data/maps/objects/SafariZoneCenterRestHouse.asm#L3)

- Sprite — [Cientista](../../../../data/maps/objects/SafariZoneCenterRestHouse.asm#L17).
- Posição — (1, 4).
- Movimento — Vertical.
- Rotina — [Interação](../../../../scripts/SafariZoneCenterRestHouse.asm#L40).

### Cenas e interações adicionais

<a id="safari-zone-center-rest-house-safarizonecenterresthousekavhsaotext"></a>
#### Kavhsao

- Diálogo — *“I'm Kavhsao. Face my best team!”* · [Texto](../../../../text/SafariZoneCenterRestHouse.asm#L13)
- Diálogo — *“You surpassed my strongest team!”* · [Texto](../../../../scripts/SafariZoneCenterRestHouse.asm#L62)
- Rotina — [Interação](../../../../scripts/SafariZoneCenterRestHouse.asm#L45).

<a id="safari-zone-center-rest-house-safarizonecenterresthousekavhsaovictorytext"></a>
#### Kavhsao Victory

- Diálogo — *“Impressive! Battle me again.”* · [Texto](../../../../scripts/SafariZoneCenterRestHouse.asm#L67)
- Rotina — [Interação](../../../../scripts/SafariZoneCenterRestHouse.asm#L67).

<a id="safari-zone-center-rest-house-safarizonecenterresthousekavhsaointrotext"></a>
#### Kavhsao Intro

- Diálogo — *“I'm Kavhsao. Face my best team!”* · [Texto](../../../../text/SafariZoneCenterRestHouse.asm#L13)
- Rotina — [Interação](../../../../scripts/SafariZoneCenterRestHouse.asm#L53).

<a id="safari-zone-center-rest-house-safarizonecenterresthousekavhsaodefeattext"></a>
#### Kavhsao Defeat

- Diálogo — *“You surpassed my strongest team!”* · [Texto](../../../../scripts/SafariZoneCenterRestHouse.asm#L62)
- Rotina — [Interação](../../../../scripts/SafariZoneCenterRestHouse.asm#L62).

<a id="safari-zone-secret-house"></a>
## Safari Zone Secret House

Mapa — [Objetos e entradas](../../../../data/maps/objects/SafariZoneSecretHouse.asm). · [Cabeçalho](../../../../data/maps/headers/SafariZoneSecretHouse.asm) · [Script do mapa](../../../../scripts/SafariZoneSecretHouse.asm)

### Acessos

- (2, 7) → [Safari Zone West](safari-zone.md#safari-zone-west) · entrada 7.
- (3, 7) → [Safari Zone West](safari-zone.md#safari-zone-west) · entrada 7.

### NPCs e objetos

<a id="safari-zone-secret-house-safarizonesecrethousefishinggurutext"></a>
#### [Mestre da pesca](../../../../data/maps/objects/SafariZoneSecretHouse.asm#L2)

- Sprite — [Mestre da pesca](../../../../data/maps/objects/SafariZoneSecretHouse.asm#L14).
- Posição — (3, 3).
- Diálogo — *“Ah! Finally! You're the first person to reach the SECRET HOUSE! I was getting worried that no one would win our campaign prize. Congratulations! You have won!”* · [Texto](../../../../text/SafariZoneSecretHouse.asm#L1)
- Ao receber — *“&lt;PLAYER&gt; received [wStringBuffer] !”* · [Texto](../../../../text/SafariZoneSecretHouse.asm#L17)
- Após receber o item — *“HM03 is SURF! Pokémon will be able to ferry you across water! And, this HM isn't disposable! You can use it over and over! You're super lucky for winning this fabulous prize!”* · [Texto](../../../../text/SafariZoneSecretHouse.asm#L24)
- Sem espaço na mochila — *“You don't have room for this fabulous prize!”* · [Texto](../../../../text/SafariZoneSecretHouse.asm#L41)
- Rotina — [Interação](../../../../scripts/SafariZoneSecretHouse.asm#L8).

<a id="safari-zone-west-rest-house"></a>
## Safari Zone West Rest House

Mapa — [Objetos e entradas](../../../../data/maps/objects/SafariZoneWestRestHouse.asm). · [Cabeçalho](../../../../data/maps/headers/SafariZoneWestRestHouse.asm) · [Script do mapa](../../../../scripts/SafariZoneWestRestHouse.asm)

### Acessos

- (2, 7) → [Safari Zone West](safari-zone.md#safari-zone-west) · entrada 8.
- (3, 7) → [Safari Zone West](safari-zone.md#safari-zone-west) · entrada 8.

### NPCs e objetos

<a id="safari-zone-west-rest-house-safarizonewestresthousescientisttext"></a>
#### [Cientista](../../../../data/maps/objects/SafariZoneWestRestHouse.asm#L2)

- Sprite — [Cientista](../../../../data/maps/objects/SafariZoneWestRestHouse.asm#L16).
- Posição — (4, 4).
- Movimento — Livre.
- Diálogo — *“Tossing ROCKs at Pokémon might make them run, but they'll be easier to catch.”* · [Texto](../../../../text/SafariZoneWestRestHouse.asm#L1)
- Rotina — [Interação](../../../../scripts/SafariZoneWestRestHouse.asm#L11).

<a id="safari-zone-west-rest-house-safarizonewestresthousecooltrainermtext"></a>
#### [Treinador (masculino)](../../../../data/maps/objects/SafariZoneWestRestHouse.asm#L3)

- Sprite — [Treinador (masculino)](../../../../data/maps/objects/SafariZoneWestRestHouse.asm#L17).
- Posição — (0, 2).
- Diálogo — *“Using BAIT will make Pokémon easier to catch.”* · [Texto](../../../../text/SafariZoneWestRestHouse.asm#L9)
- Rotina — [Interação](../../../../scripts/SafariZoneWestRestHouse.asm#L15).

<a id="safari-zone-west-rest-house-safarizonewestresthousesilphworkerftext"></a>
#### [Funcionária da Silph](../../../../data/maps/objects/SafariZoneWestRestHouse.asm#L4)

- Sprite — [Funcionária da Silph](../../../../data/maps/objects/SafariZoneWestRestHouse.asm#L18).
- Posição — (6, 2).
- Diálogo — *“I hiked a lot, but I didn't see any Pokémon I wanted.”* · [Texto](../../../../text/SafariZoneWestRestHouse.asm#L15)
- Rotina — [Interação](../../../../scripts/SafariZoneWestRestHouse.asm#L19).

<a id="safari-zone-east-rest-house"></a>
## Safari Zone East Rest House

Mapa — [Objetos e entradas](../../../../data/maps/objects/SafariZoneEastRestHouse.asm). · [Cabeçalho](../../../../data/maps/headers/SafariZoneEastRestHouse.asm) · [Script do mapa](../../../../scripts/SafariZoneEastRestHouse.asm)

### Acessos

- (2, 7) → [Safari Zone East](safari-zone.md#safari-zone-east) · entrada 5.
- (3, 7) → [Safari Zone East](safari-zone.md#safari-zone-east) · entrada 5.

### NPCs e objetos

<a id="safari-zone-east-rest-house-safarizoneeastresthousescientisttext"></a>
#### [Cientista](../../../../data/maps/objects/SafariZoneEastRestHouse.asm#L2)

- Sprite — [Cientista](../../../../data/maps/objects/SafariZoneEastRestHouse.asm#L16).
- Posição — (1, 3).
- Movimento — Vertical.
- Diálogo — *“How many did you catch? I'm bushed from the work!”* · [Texto](../../../../text/SafariZoneEastRestHouse.asm#L1)
- Rotina — [Interação](../../../../scripts/SafariZoneEastRestHouse.asm#L11).

<a id="safari-zone-east-rest-house-safarizoneeastresthouserockertext"></a>
#### [Roqueiro](../../../../data/maps/objects/SafariZoneEastRestHouse.asm#L3)

- Sprite — [Roqueiro](../../../../data/maps/objects/SafariZoneEastRestHouse.asm#L17).
- Posição — (4, 2).
- Diálogo — *“I caught a CHANSEY! That makes this all worthwhile!”* · [Texto](../../../../text/SafariZoneEastRestHouse.asm#L7)
- Rotina — [Interação](../../../../scripts/SafariZoneEastRestHouse.asm#L15).

<a id="safari-zone-east-rest-house-safarizoneeastresthousesilphworkermtext"></a>
#### [Funcionário da Silph](../../../../data/maps/objects/SafariZoneEastRestHouse.asm#L4)

- Sprite — [Funcionário da Silph](../../../../data/maps/objects/SafariZoneEastRestHouse.asm#L18).
- Posição — (5, 2).
- Diálogo — *“Whew! I'm tired from all the fun!”* · [Texto](../../../../text/SafariZoneEastRestHouse.asm#L15)
- Rotina — [Interação](../../../../scripts/SafariZoneEastRestHouse.asm#L19).

<a id="safari-zone-north-rest-house"></a>
## Safari Zone North Rest House

Mapa — [Objetos e entradas](../../../../data/maps/objects/SafariZoneNorthRestHouse.asm). · [Cabeçalho](../../../../data/maps/headers/SafariZoneNorthRestHouse.asm) · [Script do mapa](../../../../scripts/SafariZoneNorthRestHouse.asm)

### Acessos

- (2, 7) → [Safari Zone North](safari-zone.md#safari-zone-north) · entrada 9.
- (3, 7) → [Safari Zone North](safari-zone.md#safari-zone-north) · entrada 9.

### NPCs e objetos

<a id="safari-zone-north-rest-house-safarizonenorthresthousescientisttext"></a>
#### [Cientista](../../../../data/maps/objects/SafariZoneNorthRestHouse.asm#L2)

- Sprite — [Cientista](../../../../data/maps/objects/SafariZoneNorthRestHouse.asm#L16).
- Posição — (6, 3).
- Movimento — Horizontal.
- Diálogo — *“You can keep any item you find on the ground here. But, you'll run out of time if you try for all of them at once!”* · [Texto](../../../../text/SafariZoneNorthRestHouse.asm#L1)
- Rotina — [Interação](../../../../scripts/SafariZoneNorthRestHouse.asm#L11).

<a id="safari-zone-north-rest-house-safarizonenorthresthousesafarizoneworkertext"></a>
#### [Funcionário da Safari Zone](../../../../data/maps/objects/SafariZoneNorthRestHouse.asm#L3)

- Sprite — [Funcionário da Safari Zone](../../../../data/maps/objects/SafariZoneNorthRestHouse.asm#L17).
- Posição — (3, 4).
- Diálogo — *“Go to the deepest part of the SAFARI ZONE. You will win a prize!”* · [Texto](../../../../text/SafariZoneNorthRestHouse.asm#L12)
- Rotina — [Interação](../../../../scripts/SafariZoneNorthRestHouse.asm#L15).

<a id="safari-zone-north-rest-house-safarizonenorthresthousegentlemantext"></a>
#### [Cavalheiro](../../../../data/maps/objects/SafariZoneNorthRestHouse.asm#L4)

- Sprite — [Cavalheiro](../../../../data/maps/objects/SafariZoneNorthRestHouse.asm#L18).
- Posição — (1, 5).
- Movimento — Vertical.
- Diálogo — *“My EEVEE evolved into FLAREON! But, a friend's EEVEE turned into a VAPOREON! I wonder why?”* · [Texto](../../../../text/SafariZoneNorthRestHouse.asm#L19)
- Rotina — [Interação](../../../../scripts/SafariZoneNorthRestHouse.asm#L19).

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Observação e preservação.
**Eventos de referência** — Yellow: Safari Game, itens e prêmio Surf. Hack: prova de batalha de Kavhsao na casa de descanso.
**Referências narrativas** — [kavhsao](../postgame/kavhsao.md).
**Conhecimento local** — Funcionários conhecem as regras da reserva.
**Continuidade** — Fuchsia discute o cuidado com espécies; a casa de descanso pode receber o desafio planejado.

- [Funcionário da Safari Zone](../../../../data/maps/objects/SafariZoneGate.asm#L17) · Interação existente · [Texto](../../../../text/SafariZoneGate.asm#L1) · [Rotina](../../../../scripts/SafariZoneGate.asm#L156). “Na Safari Zone, leve os passos com calma. Observe onde os Pokémon preferem ficar.”

- [Funcionário da Safari Zone](../../../../data/maps/objects/SafariZoneGate.asm#L18) · Interação existente · [Texto](../../../../text/SafariZoneGate.asm#L88) · [Rotina](../../../../scripts/SafariZoneGate.asm#L211). “Cada área tem seus habitantes. As iscas e a aproximação mudam a reação deles.”

**Exibição** — Usar a interação existente. Se a fala mencionar um acontecimento ainda não ocorrido, manter uma versão neutra até sua conclusão; confirmar a flag disponível antes de implementar a variante.

### Expansão de diálogos

Condições narrativas — Preservar as regras, o limite de tempo e a entrega de Surf. A fala da casa secreta acompanha a recompensa e usa a condição original.

Propostas adicionais para objetos existentes. Preservar as ações, condições e informações funcionais da rotina original. O trecho proposto substitui a fala de ambientação ou pode ser inserido no ponto indicado após a preservação das mensagens obrigatórias.

- [Cientista](../../../../data/maps/objects/SafariZoneEastRestHouse.asm#L16) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/SafariZoneEastRestHouse.asm#L1) · [Rotina](../../../../scripts/SafariZoneEastRestHouse.asm#L11). “Encontrei menos Pokémon do que esperava hoje. Vou me sentar um pouco antes de voltar à trilha.”
  - Original catalogado — `How many did you catch? I'm bushed from the work!`.
  - Exibição — Interação existente em SafariZoneEastRestHouse. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cientista](../../../../data/maps/objects/SafariZoneNorthRestHouse.asm#L16) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/SafariZoneNorthRestHouse.asm#L1) · [Rotina](../../../../scripts/SafariZoneNorthRestHouse.asm#L11). “Posso guardar os itens que encontro na reserva. O difícil é ter tempo para procurar todos eles.”
  - Original catalogado — `You can keep any item you find on the ground here. But, you'll run out of time if you try for all of them at once!`.
  - Exibição — Interação existente em SafariZoneNorthRestHouse. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cientista](../../../../data/maps/objects/SafariZoneWestRestHouse.asm#L16) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/SafariZoneWestRestHouse.asm#L1) · [Rotina](../../../../scripts/SafariZoneWestRestHouse.asm#L11). “Uma pedra pode facilitar a captura, mas também afugentar o Pokémon. Observe a reação antes de tentar outra vez.”
  - Original catalogado — `Tossing ROCKs at Pokémon might make them run, but they'll be easier to catch.`.
  - Exibição — Interação existente em SafariZoneWestRestHouse. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Mestre da pesca](../../../../data/maps/objects/SafariZoneSecretHouse.asm#L14) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/SafariZoneSecretHouse.asm#L1) · [Rotina](../../../../scripts/SafariZoneSecretHouse.asm#L8). “A casa secreta fica longe da entrada. Aqui está a técnica Surf pela sua visita; confira quem pode aprendê-la.”
  - Original catalogado — `Ah! Finally! You're the first person to reach the SECRET HOUSE! I was getting worried that no one would win our campaign prize. Congratulations! You have won!`.
  - Exibição — Interação existente em SafariZoneSecretHouse. Manter as condições originais; conferir o ponto de inserção na rotina.
