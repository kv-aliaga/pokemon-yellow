# Victory Road

## Descrição

Cavernas da etapa final de acesso à Liga.

<a id="victory-road-1f"></a>
## Victory Road 1F

Mapa — [Objetos e entradas](../../../../data/maps/objects/VictoryRoad1F.asm). · [Cabeçalho](../../../../data/maps/headers/VictoryRoad1F.asm) · [Script do mapa](../../../../scripts/VictoryRoad1F.asm)

### Acessos

- (8, 17) → mapa de origem · entrada 3.
- (9, 17) → mapa de origem · entrada 3.
- (1, 1) → [Victory Road 2F](victory-road.md#victory-road-2f) · entrada 1.

### NPCs e objetos

<a id="victory-road-1f-victoryroad1fcooltrainerftext"></a>
<a id="victory-road-1f-victoryroad1fcooltrainerfbattletext"></a>
<a id="victory-road-1f-victoryroad1fcooltrainerfendbattletext"></a>
<a id="victory-road-1f-victoryroad1fcooltrainerfafterbattletext"></a>
#### [Treinadora](../../../../data/maps/objects/VictoryRoad1F.asm#L2)

- Sprite — [Treinadora](../../../../data/maps/objects/VictoryRoad1F.asm#L21).
- Posição — (7, 5).
- Equipe — Persian niv. 44, Ninetales niv. 44. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“I wonder if you are good enough for me!”* · [Texto](../../../../text/VictoryRoad1F.asm#L1)
- Ao terminar a batalha — *“I lost out!”* · [Texto](../../../../text/VictoryRoad1F.asm#L7)
- Após a batalha — *“I never wanted to lose to anybody!”* · [Texto](../../../../text/VictoryRoad1F.asm#L12)
- Rotina — [Interação](../../../../scripts/VictoryRoad1F.asm#L63).

<a id="victory-road-1f-victoryroad1fcooltrainermtext"></a>
<a id="victory-road-1f-victoryroad1fcooltrainermbattletext"></a>
<a id="victory-road-1f-victoryroad1fcooltrainermendbattletext"></a>
<a id="victory-road-1f-victoryroad1fcooltrainermafterbattletext"></a>
#### [Treinador (masculino)](../../../../data/maps/objects/VictoryRoad1F.asm#L3)

- Sprite — [Treinador (masculino)](../../../../data/maps/objects/VictoryRoad1F.asm#L22).
- Posição — (3, 2).
- Equipe — Ivysaur niv. 42, Wartortle niv. 42, Charmeleon niv. 42, Charizard niv. 42. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“I can see you're good! Let me see exactly how good!”* · [Texto](../../../../text/VictoryRoad1F.asm#L17)
- Ao terminar a batalha — *“I had a chance...”* · [Texto](../../../../text/VictoryRoad1F.asm#L23)
- Após a batalha — *“I concede, you're better than me!”* · [Texto](../../../../text/VictoryRoad1F.asm#L28)
- Rotina — [Interação](../../../../scripts/VictoryRoad1F.asm#L69).

#### [Item no chão](../../../../data/maps/objects/VictoryRoad1F.asm#L4)

- Sprite — [Poké Ball](../../../../data/maps/objects/VictoryRoad1F.asm#L23).
- Posição — (11, 0).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — TM Sky Attack.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/VictoryRoad1F.asm#L5)

- Sprite — [Poké Ball](../../../../data/maps/objects/VictoryRoad1F.asm#L24).
- Posição — (9, 2).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Rare Candy.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Pedra](../../../../data/maps/objects/VictoryRoad1F.asm#L6)

- Sprite — [Pedra](../../../../data/maps/objects/VictoryRoad1F.asm#L25).
- Posição — (5, 15).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

#### [Pedra](../../../../data/maps/objects/VictoryRoad1F.asm#L7)

- Sprite — [Pedra](../../../../data/maps/objects/VictoryRoad1F.asm#L26).
- Posição — (14, 2).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

#### [Pedra](../../../../data/maps/objects/VictoryRoad1F.asm#L8)

- Sprite — [Pedra](../../../../data/maps/objects/VictoryRoad1F.asm#L27).
- Posição — (2, 10).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

### Encontros selvagens

#### Andando
Taxa de encontro — 15/256 por verificação.
[Tabela](../../../../data/wild/maps/VictoryRoad1F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Geodude | 26, 31, 36, 41 | 166/256 (64,84%) |
| Zubat | 39, 44 | 50/256 (19,53%) |
| Onix | 43, 45 | 26/256 (10,16%) |
| Graveler | 41, 47 | 14/256 (5,47%) |

<a id="victory-road-2f"></a>
## Victory Road 2F

Mapa — [Objetos e entradas](../../../../data/maps/objects/VictoryRoad2F.asm). · [Cabeçalho](../../../../data/maps/headers/VictoryRoad2F.asm) · [Script do mapa](../../../../scripts/VictoryRoad2F.asm)

### Acessos

- (0, 8) → [Victory Road 1F](victory-road.md#victory-road-1f) · entrada 3.
- (29, 7) → mapa de origem · entrada 4.
- (29, 8) → mapa de origem · entrada 4.
- (23, 7) → [Victory Road 3F](victory-road.md#victory-road-3f) · entrada 1.
- (25, 14) → [Victory Road 3F](victory-road.md#victory-road-3f) · entrada 3.
- (27, 7) → [Victory Road 3F](victory-road.md#victory-road-3f) · entrada 2.
- (1, 1) → [Victory Road 3F](victory-road.md#victory-road-3f) · entrada 4.

### NPCs e objetos

<a id="victory-road-2f-victoryroad2fhikertext"></a>
<a id="victory-road-2f-victoryroad2fhikerbattletext"></a>
<a id="victory-road-2f-victoryroad2fhikerendbattletext"></a>
<a id="victory-road-2f-victoryroad2fhikerafterbattletext"></a>
#### [Montanhista](../../../../data/maps/objects/VictoryRoad2F.asm#L2)

- Sprite — [Montanhista](../../../../data/maps/objects/VictoryRoad2F.asm#L31).
- Posição — (12, 9).
- Equipe — Machoke niv. 43, Machop niv. 43, Machoke niv. 43. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“VICTORY ROAD is the final test for trainers!”* · [Texto](../../../../text/VictoryRoad2F.asm#L5)
- Ao terminar a batalha — *“Aiyah!”* · [Texto](../../../../text/VictoryRoad2F.asm#L11)
- Após a batalha — *“If you get stuck, try moving some boulders around!”* · [Texto](../../../../text/VictoryRoad2F.asm#L15)
- Rotina — [Interação](../../../../scripts/VictoryRoad2F.asm#L106).

<a id="victory-road-2f-victoryroad2fsupernerd1text"></a>
<a id="victory-road-2f-victoryroad2fsupernerd1battletext"></a>
<a id="victory-road-2f-victoryroad2fsupernerd1endbattletext"></a>
<a id="victory-road-2f-victoryroad2fsupernerd1afterbattletext"></a>
#### [Super Nerd](../../../../data/maps/objects/VictoryRoad2F.asm#L3)

- Sprite — [Super Nerd](../../../../data/maps/objects/VictoryRoad2F.asm#L32).
- Posição — (21, 13).
- Equipe — Drowzee niv. 41, Hypno niv. 41, Kadabra niv. 41, Kadabra niv. 41. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Ah, so you wish to challenge the ELITE FOUR?”* · [Texto](../../../../text/VictoryRoad2F.asm#L21)
- Ao terminar a batalha — *“You got me!”* · [Texto](../../../../text/VictoryRoad2F.asm#L27)
- Após a batalha — *“&lt;RIVAL&gt; also came through here!”* · [Texto](../../../../text/VictoryRoad2F.asm#L32)
- Rotina — [Interação](../../../../scripts/VictoryRoad2F.asm#L112).

<a id="victory-road-2f-victoryroad2fcooltrainermtext"></a>
<a id="victory-road-2f-victoryroad2fcooltrainermbattletext"></a>
<a id="victory-road-2f-victoryroad2fcooltrainermendbattletext"></a>
<a id="victory-road-2f-victoryroad2fcooltrainermafterbattletext"></a>
#### [Treinador (masculino)](../../../../data/maps/objects/VictoryRoad2F.asm#L4)

- Sprite — [Treinador (masculino)](../../../../data/maps/objects/VictoryRoad2F.asm#L33).
- Posição — (19, 8).
- Equipe — Persian niv. 44, Golduck niv. 44. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Come on! I'll whip you!”* · [Texto](../../../../text/VictoryRoad2F.asm#L37)
- Ao terminar a batalha — *“I got whipped!”* · [Texto](../../../../text/VictoryRoad2F.asm#L42)
- Após a batalha — *“You earned the right to be on VICTORY ROAD!”* · [Texto](../../../../text/VictoryRoad2F.asm#L47)
- Rotina — [Interação](../../../../scripts/VictoryRoad2F.asm#L118).

<a id="victory-road-2f-victoryroad2fsupernerd2text"></a>
<a id="victory-road-2f-victoryroad2fsupernerd2battletext"></a>
<a id="victory-road-2f-victoryroad2fsupernerd2endbattletext"></a>
<a id="victory-road-2f-victoryroad2fsupernerd2afterbattletext"></a>
#### [Super Nerd](../../../../data/maps/objects/VictoryRoad2F.asm#L5)

- Sprite — [Super Nerd](../../../../data/maps/objects/VictoryRoad2F.asm#L34).
- Posição — (4, 2).
- Equipe — Charmeleon niv. 40, Lapras niv. 40, Lickitung niv. 40. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“If you can get through here, you can go meet the ELITE FOUR!”* · [Texto](../../../../text/VictoryRoad2F.asm#L53)
- Ao terminar a batalha — *“No! Unbelievable!”* · [Texto](../../../../text/VictoryRoad2F.asm#L60)
- Após a batalha — *“I can beat you when it comes to knowledge about Pokémon!”* · [Texto](../../../../text/VictoryRoad2F.asm#L65)
- Rotina — [Interação](../../../../scripts/VictoryRoad2F.asm#L124).

<a id="victory-road-2f-victoryroad2fsupernerd3text"></a>
<a id="victory-road-2f-victoryroad2fsupernerd3battletext"></a>
<a id="victory-road-2f-victoryroad2fsupernerd3endbattletext"></a>
<a id="victory-road-2f-victoryroad2fsupernerd3afterbattletext"></a>
#### [Super Nerd](../../../../data/maps/objects/VictoryRoad2F.asm#L6)

- Sprite — [Super Nerd](../../../../data/maps/objects/VictoryRoad2F.asm#L35).
- Posição — (26, 3).
- Equipe — Mr_Mime niv. 48. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Is VICTORY ROAD too tough?”* · [Texto](../../../../text/VictoryRoad2F.asm#L72)
- Ao terminar a batalha — *“Well done!”* · [Texto](../../../../text/VictoryRoad2F.asm#L77)
- Após a batalha — *“Many trainers give up the challenge here.”* · [Texto](../../../../text/VictoryRoad2F.asm#L82)
- Rotina — [Interação](../../../../scripts/VictoryRoad2F.asm#L130).

<a id="victory-road-2f-victoryroad2fmoltrestext"></a>
<a id="victory-road-2f-victoryroad2fmoltresbattletext"></a>
#### [Bird](../../../../data/maps/objects/VictoryRoad2F.asm#L7)

- Sprite — [Bird](../../../../data/maps/objects/VictoryRoad2F.asm#L36).
- Posição — (11, 5).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Aparece durante [esta cena](../../../../scripts/HallOfFame.asm#L115).
- Antes da batalha — *“Gyaoo!”* · [Texto](../../../../text/VictoryRoad2F.asm#L1)
- Rotina — [Interação](../../../../scripts/VictoryRoad2F.asm#L136).

#### [Item no chão](../../../../data/maps/objects/VictoryRoad2F.asm#L8)

- Sprite — [Poké Ball](../../../../data/maps/objects/VictoryRoad2F.asm#L37).
- Posição — (27, 5).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — TM Submission.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/VictoryRoad2F.asm#L9)

- Sprite — [Poké Ball](../../../../data/maps/objects/VictoryRoad2F.asm#L38).
- Posição — (18, 9).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Full Heal.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/VictoryRoad2F.asm#L10)

- Sprite — [Poké Ball](../../../../data/maps/objects/VictoryRoad2F.asm#L39).
- Posição — (9, 11).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — TM Mega Kick.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/VictoryRoad2F.asm#L11)

- Sprite — [Poké Ball](../../../../data/maps/objects/VictoryRoad2F.asm#L40).
- Posição — (11, 0).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Guard Spec.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Pedra](../../../../data/maps/objects/VictoryRoad2F.asm#L12)

- Sprite — [Pedra](../../../../data/maps/objects/VictoryRoad2F.asm#L41).
- Posição — (4, 14).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

#### [Pedra](../../../../data/maps/objects/VictoryRoad2F.asm#L13)

- Sprite — [Pedra](../../../../data/maps/objects/VictoryRoad2F.asm#L42).
- Posição — (5, 5).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

#### [Pedra](../../../../data/maps/objects/VictoryRoad2F.asm#L14)

- Sprite — [Pedra](../../../../data/maps/objects/VictoryRoad2F.asm#L43).
- Posição — (23, 16).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/Route23.asm#L8).
- Presença — Aparece durante [esta cena](../../../../scripts/VictoryRoad3F.asm#L29).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..


### Interações ocultas e cenário

#### Item oculto — Ultra Ball

- Posição — (5, 2).
- [Declaração](../../../../data/events/hidden_events.asm#L258).
- Ação — Pode ser recolhido ao interagir com o cenário.

#### Item oculto — Full Restore

- Posição — (26, 7).
- [Declaração](../../../../data/events/hidden_events.asm#L259).
- Ação — Pode ser recolhido ao interagir com o cenário.

### Encontros selvagens

#### Andando
Taxa de encontro — 10/256 por verificação.
[Tabela](../../../../data/wild/maps/VictoryRoad2F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Geodude | 31, 36, 41 | 141/256 (55,08%) |
| Zubat | 44 | 25/256 (9,77%) |
| Golbat | 39 | 25/256 (9,77%) |
| Graveler | 44 | 25/256 (9,77%) |
| Onix | 45 | 13/256 (5,08%) |
| Machoke | 39 | 13/256 (5,08%) |
| Hitmonchan | 39 | 11/256 (4,30%) |
| Hitmonlee | 39 | 3/256 (1,17%) |

<a id="victory-road-3f"></a>
## Victory Road 3F

Mapa — [Objetos e entradas](../../../../data/maps/objects/VictoryRoad3F.asm). · [Cabeçalho](../../../../data/maps/headers/VictoryRoad3F.asm) · [Script do mapa](../../../../scripts/VictoryRoad3F.asm)

### Acessos

- (23, 7) → [Victory Road 2F](victory-road.md#victory-road-2f) · entrada 4.
- (26, 8) → [Victory Road 2F](victory-road.md#victory-road-2f) · entrada 6.
- (27, 15) → [Victory Road 2F](victory-road.md#victory-road-2f) · entrada 5.
- (2, 0) → [Victory Road 2F](victory-road.md#victory-road-2f) · entrada 7.

### NPCs e objetos

<a id="victory-road-3f-victoryroad3fcooltrainerm1text"></a>
<a id="victory-road-3f-victoryroad3fcooltrainerm1battletext"></a>
<a id="victory-road-3f-victoryroad3fcooltrainerm1endbattletext"></a>
<a id="victory-road-3f-victoryroad3fcooltrainerm1afterbattletext"></a>
#### [Treinador (masculino)](../../../../data/maps/objects/VictoryRoad3F.asm#L2)

- Sprite — [Treinador (masculino)](../../../../data/maps/objects/VictoryRoad3F.asm#L25).
- Posição — (28, 5).
- Equipe — Exeggutor niv. 43, Cloyster niv. 43, Arcanine niv. 43. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“I heard rumors of a child prodigy!”* · [Texto](../../../../text/VictoryRoad3F.asm#L1)
- Ao terminar a batalha — *“The rumors were true!”* · [Texto](../../../../text/VictoryRoad3F.asm#L6)
- Após a batalha — *“You beat GIOVANNI of TEAM ROCKET?”* · [Texto](../../../../text/VictoryRoad3F.asm#L11)
- Rotina — [Interação](../../../../scripts/VictoryRoad3F.asm#L106).

<a id="victory-road-3f-victoryroad3fcooltrainerf1text"></a>
<a id="victory-road-3f-victoryroad3fcooltrainerf1battletext"></a>
<a id="victory-road-3f-victoryroad3fcooltrainerf1endbattletext"></a>
<a id="victory-road-3f-victoryroad3fcooltrainerf1afterbattletext"></a>
#### [Treinadora](../../../../data/maps/objects/VictoryRoad3F.asm#L3)

- Sprite — [Treinadora](../../../../data/maps/objects/VictoryRoad3F.asm#L26).
- Posição — (7, 13).
- Equipe — Bellsprout niv. 43, Weepinbell niv. 43, Victreebel niv. 43. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“I'll show you just how good you are!”* · [Texto](../../../../text/VictoryRoad3F.asm#L16)
- Ao terminar a batalha — *“I'm furious!”* · [Texto](../../../../text/VictoryRoad3F.asm#L21)
- Após a batalha — *“You showed me just how good I was!”* · [Texto](../../../../text/VictoryRoad3F.asm#L26)
- Rotina — [Interação](../../../../scripts/VictoryRoad3F.asm#L112).

<a id="victory-road-3f-victoryroad3fcooltrainerm2text"></a>
<a id="victory-road-3f-victoryroad3fcooltrainerm2battletext"></a>
<a id="victory-road-3f-victoryroad3fcooltrainerm2endbattletext"></a>
<a id="victory-road-3f-victoryroad3fcooltrainerm2afterbattletext"></a>
#### [Treinador (masculino)](../../../../data/maps/objects/VictoryRoad3F.asm#L4)

- Sprite — [Treinador (masculino)](../../../../data/maps/objects/VictoryRoad3F.asm#L27).
- Posição — (6, 14).
- Equipe — Kingler niv. 43, Tentacruel niv. 43, Blastoise niv. 43. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Only the chosen can pass here!”* · [Texto](../../../../text/VictoryRoad3F.asm#L31)
- Ao terminar a batalha — *“I don't believe it!”* · [Texto](../../../../text/VictoryRoad3F.asm#L36)
- Após a batalha — *“All trainers here are headed to the Pokémon LEAGUE! Be careful!”* · [Texto](../../../../text/VictoryRoad3F.asm#L41)
- Rotina — [Interação](../../../../scripts/VictoryRoad3F.asm#L118).

<a id="victory-road-3f-victoryroad3fcooltrainerf2text"></a>
<a id="victory-road-3f-victoryroad3fcooltrainerf2battletext"></a>
<a id="victory-road-3f-victoryroad3fcooltrainerf2endbattletext"></a>
<a id="victory-road-3f-victoryroad3fcooltrainerf2afterbattletext"></a>
#### [Treinadora](../../../../data/maps/objects/VictoryRoad3F.asm#L5)

- Sprite — [Treinadora](../../../../data/maps/objects/VictoryRoad3F.asm#L28).
- Posição — (13, 3).
- Equipe — Parasect niv. 43, Dewgong niv. 43, Chansey niv. 43. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Trainers live to seek stronger opponents!”* · [Texto](../../../../text/VictoryRoad3F.asm#L48)
- Ao terminar a batalha — *“Oh! So strong!”* · [Texto](../../../../text/VictoryRoad3F.asm#L54)
- Após a batalha — *“By fighting tough battles, you get stronger!”* · [Texto](../../../../text/VictoryRoad3F.asm#L59)
- Rotina — [Interação](../../../../scripts/VictoryRoad3F.asm#L124).

#### [Item no chão](../../../../data/maps/objects/VictoryRoad3F.asm#L6)

- Sprite — [Poké Ball](../../../../data/maps/objects/VictoryRoad3F.asm#L29).
- Posição — (26, 5).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Max Revive.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/VictoryRoad3F.asm#L7)

- Sprite — [Poké Ball](../../../../data/maps/objects/VictoryRoad3F.asm#L30).
- Posição — (7, 7).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — TM Explosion.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Pedra](../../../../data/maps/objects/VictoryRoad3F.asm#L8)

- Sprite — [Pedra](../../../../data/maps/objects/VictoryRoad3F.asm#L31).
- Posição — (22, 3).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

#### [Pedra](../../../../data/maps/objects/VictoryRoad3F.asm#L9)

- Sprite — [Pedra](../../../../data/maps/objects/VictoryRoad3F.asm#L32).
- Posição — (13, 12).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

#### [Pedra](../../../../data/maps/objects/VictoryRoad3F.asm#L10)

- Sprite — [Pedra](../../../../data/maps/objects/VictoryRoad3F.asm#L33).
- Posição — (24, 10).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

#### [Pedra](../../../../data/maps/objects/VictoryRoad3F.asm#L11)

- Sprite — [Pedra](../../../../data/maps/objects/VictoryRoad3F.asm#L34).
- Posição — (22, 15).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Aparece durante [esta cena](../../../../scripts/Route23.asm#L8).
- Presença — Desaparece durante [esta cena](../../../../scripts/VictoryRoad3F.asm#L29).
- Interação — [BoulderText](shared-interactions.md#compartilhada-bouldertext)..

### Encontros selvagens

#### Andando
Taxa de encontro — 15/256 por verificação.
[Tabela](../../../../data/wild/maps/VictoryRoad3F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Geodude | 36, 41, 46 | 115/256 (44,92%) |
| Golbat | 44 | 51/256 (19,92%) |
| Onix | 49 | 25/256 (9,77%) |
| Graveler | 41, 47 | 39/256 (15,23%) |
| Machoke | 42, 45 | 26/256 (10,16%) |

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Provação e disciplina.
**Eventos de referência** — Yellow: pedras, treinadores e passagem para a Liga. Hack: sem cena local adicional definida.
**Conhecimento local** — Treinadores conhecem os obstáculos que atravessaram.
**Continuidade** — Route 23 verifica insígnias; Indigo recebe quem completar a travessia.

- [Treinadora](../../../../data/maps/objects/VictoryRoad1F.asm#L21) · Após a batalha, preservando desafio e recompensa · [Texto](../../../../text/VictoryRoad1F.asm#L1) · [Rotina](../../../../scripts/VictoryRoad1F.asm#L63). “Empurrar aquela pedra exigiu paciência. Aqui a equipe precisa trabalhar junto.”

- [Treinador (masculino)](../../../../data/maps/objects/VictoryRoad1F.asm#L22) · Após a batalha, preservando desafio e recompensa · [Texto](../../../../text/VictoryRoad1F.asm#L17) · [Rotina](../../../../scripts/VictoryRoad1F.asm#L69). “Chegar perto da Liga muda a maneira como a gente prepara os parceiros.”

**Exibição** — Usar a interação existente. Se a fala mencionar um acontecimento ainda não ocorrido, manter uma versão neutra até sua conclusão; confirmar a flag disponível antes de implementar a variante.

### Expansão de diálogos

Propostas adicionais para objetos existentes. Preservar as ações, condições e informações funcionais da rotina original. O trecho proposto substitui a fala de ambientação ou pode ser inserido no ponto indicado após a preservação das mensagens obrigatórias.

- [Montanhista](../../../../data/maps/objects/VictoryRoad2F.asm#L31) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/VictoryRoad2F.asm#L15) · [Rotina](../../../../scripts/VictoryRoad2F.asm#L106). “Chamam esta travessia de último teste. Para mim, o difícil foi encontrar um lugar seguro para descansar.”
  - Original catalogado — `If you get stuck, try moving some boulders around!`.
  - Exibição — Interação existente em VictoryRoad2F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Treinador (masculino)](../../../../data/maps/objects/VictoryRoad3F.asm#L25) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/VictoryRoad3F.asm#L11) · [Rotina](../../../../scripts/VictoryRoad3F.asm#L106). “Ouvi falar de um jovem prodígio que chegou antes de mim. Quero descobrir se a história cresceu pelo caminho.”
  - Original catalogado — `You beat GIOVANNI of TEAM ROCKET?`.
  - Exibição — Interação existente em VictoryRoad3F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Super Nerd](../../../../data/maps/objects/VictoryRoad2F.asm#L32) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/VictoryRoad2F.asm#L32) · [Rotina](../../../../scripts/VictoryRoad2F.asm#L112). “Ainda penso no primeiro ginásio quando preparo minha equipe para a Elite dos Quatro. A ansiedade é parecida.”
  - Original catalogado — `&lt;RIVAL&gt; also came through here!`.
  - Exibição — Interação existente em VictoryRoad2F. Manter as condições originais; conferir o ponto de inserção na rotina.
