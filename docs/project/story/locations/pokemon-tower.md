# Pokemon Tower

## Descrição

Torre de Lavender com encontros e eventos ligados aos espíritos de Pokémon.


## Narrativa da hack

A torre introduz perda, luto e os vínculos entre Pokémon e pessoas. No primeiro andar, Blue protege Cubone dos agentes da Rocket em uma cena. A mãe de Cubone já morreu. Blue enfrenta o jogador e parte com Cubone para sua equipe.

No sexto andar, o jogador encontra Ghost Marowak com a Silph Scope. Blue e Cubone já deixaram o local. A captura preserva o espírito da mãe como forma GHOST/GROUND na equipe. Se derrotada, ela encontra descanso. Cubone não reage ao resultado.

> BLUE: O quê? Ele estava no caminho.

A Rocket procura registros de manifestações espirituais e Pokémon raros na torre.

## Atos relacionados

- [Ato 06-lavender](../acts/06-lavender.md)

## Encontros especiais

### Marowak no sexto andar

O encontro com RESTLESS_SOUL ocorre no fluxo do sexto andar. O código identifica a espécie como Marowak. A forma capturável Ghost/Ground descrita na narrativa exige tratamento próprio, conforme as [notas de implementação](../implementation-notes.md).

[Script](../../../../scripts/PokemonTower6F.asm) · [Decisão narrativa](../direction.md).

<a id="pokemon-tower-1f"></a>
## Pokémon Tower 1F

Mapa — [Objetos e entradas](../../../../data/maps/objects/PokemonTower1F.asm). · [Cabeçalho](../../../../data/maps/headers/PokemonTower1F.asm) · [Script do mapa](../../../../scripts/PokemonTower1F.asm)

### Acessos

- (10, 17) → mapa de origem · entrada 2.
- (11, 17) → mapa de origem · entrada 2.
- (18, 9) → [Pokemon Tower 2F](pokemon-tower.md#pokemon-tower-2f) · entrada 2.

### NPCs e objetos

<a id="pokemon-tower-1f-pokemontower1freceptionisttext"></a>
#### [Recepcionista de conexão](../../../../data/maps/objects/PokemonTower1F.asm#L2)

- Sprite — [Recepcionista de conexão](../../../../data/maps/objects/PokemonTower1F.asm#L19).
- Posição — (15, 13).
- Diálogo — *“Pokémon TOWER was erected in the memory of Pokémon that had died.”* · [Texto](../../../../text/PokemonTower1F.asm#L1)
- Rotina — [Interação](../../../../scripts/PokemonTower1F.asm#L13).

<a id="pokemon-tower-1f-pokemontower1fmiddleagedwomantext"></a>
#### [Mulher de meia-idade](../../../../data/maps/objects/PokemonTower1F.asm#L3)

- Sprite — [Mulher de meia-idade](../../../../data/maps/objects/PokemonTower1F.asm#L20).
- Posição — (6, 8).
- Diálogo — *“Did you come to pay respects? Bless you!”* · [Texto](../../../../text/PokemonTower1F.asm#L8)
- Rotina — [Interação](../../../../scripts/PokemonTower1F.asm#L17).

<a id="pokemon-tower-1f-pokemontower1fbaldingguytext"></a>
#### [Balding Guy](../../../../data/maps/objects/PokemonTower1F.asm#L4)

- Sprite — [Balding Guy](../../../../data/maps/objects/PokemonTower1F.asm#L21).
- Posição — (8, 12).
- Diálogo — *“I came to pray for my CLEFAIRY. Sniff! I can't stop crying...”* · [Texto](../../../../text/PokemonTower1F.asm#L14)
- Rotina — [Interação](../../../../scripts/PokemonTower1F.asm#L21).

<a id="pokemon-tower-1f-pokemontower1fgirltext"></a>
#### [Garota](../../../../data/maps/objects/PokemonTower1F.asm#L5)

- Sprite — [Garota](../../../../data/maps/objects/PokemonTower1F.asm#L22).
- Posição — (13, 7).
- Diálogo — *“My GROWLITHE... Why did you die?”* · [Texto](../../../../text/PokemonTower1F.asm#L22)
- Rotina — [Interação](../../../../scripts/PokemonTower1F.asm#L25).

<a id="pokemon-tower-1f-pokemontower1fchannelertext"></a>
#### [Médium](../../../../data/maps/objects/PokemonTower1F.asm#L6)

- Sprite — [Médium](../../../../data/maps/objects/PokemonTower1F.asm#L23).
- Posição — (17, 7).
- Diálogo — *“I am a CHANNELER! There are spirits up to mischief!”* · [Texto](../../../../text/PokemonTower1F.asm#L27)
- Rotina — [Interação](../../../../scripts/PokemonTower1F.asm#L29).

<a id="pokemon-tower-2f"></a>
## Pokémon Tower 2F

Mapa — [Objetos e entradas](../../../../data/maps/objects/PokemonTower2F.asm). · [Cabeçalho](../../../../data/maps/headers/PokemonTower2F.asm) · [Script do mapa](../../../../scripts/PokemonTower2F.asm)

### Acessos

- (3, 9) → [Pokemon Tower 3F](pokemon-tower.md#pokemon-tower-3f) · entrada 1.
- (18, 9) → [Pokemon Tower 1F](pokemon-tower.md#pokemon-tower-1f) · entrada 3.

### NPCs e objetos

<a id="pokemon-tower-2f-pokemontower2frivaltext"></a>
#### [Blue](../../../../data/maps/objects/PokemonTower2F.asm#L2)

Na ROM atual, Blue aparece neste andar. A hack planeja transferir o encontro para o primeiro andar, após a proteção de Cubone.

- Sprite — [Blue](../../../../data/maps/objects/PokemonTower2F.asm#L15).
- Posição — (14, 5).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/PokemonTower2F.asm#L112).
- Diálogo — *“&lt;RIVAL&gt;: Hey, &lt;PLAYER&gt;! What brings you here? Your Pokémon don't look dead! I can at least make them faint! Let's go, pal!”* · [Texto](../../../../text/PokemonTower2F.asm#L1)
- Diálogo — *“What? You stinker! I took it easy on you too!”* · [Texto](../../../../text/PokemonTower2F.asm#L13)
- Diálogo — *“&lt;RIVAL&gt;: Well, look at all your wimpy Pokémon! Toughen them up a bit more!”* · [Texto](../../../../text/PokemonTower2F.asm#L21)
- Diálogo — *“How's your Pokédex coming, pal? I just caught a CUBONE! I can't find the grown-up MAROWAK yet! I doubt there are any left! Well, I better get going! I've got a lot to accomplish, pal! Smell ya later!”* · [Texto](../../../../text/PokemonTower2F.asm#L30)
- Rotina — [Interação](../../../../scripts/PokemonTower2F.asm#L132).

<a id="pokemon-tower-2f-pokemontower2fchannelertext"></a>
#### [Médium](../../../../data/maps/objects/PokemonTower2F.asm#L3)

- Sprite — [Médium](../../../../data/maps/objects/PokemonTower2F.asm#L16).
- Posição — (3, 7).
- Diálogo — *“Even we could not identify the wayward GHOSTs! A SILPH SCOPE might be able to unmask them.”* · [Texto](../../../../text/PokemonTower2F.asm#L49)
- Rotina — [Interação](../../../../scripts/PokemonTower2F.asm#L176).

<a id="pokemon-tower-3f"></a>
## Pokémon Tower 3F

Mapa — [Objetos e entradas](../../../../data/maps/objects/PokemonTower3F.asm). · [Cabeçalho](../../../../data/maps/headers/PokemonTower3F.asm) · [Script do mapa](../../../../scripts/PokemonTower3F.asm)

### Acessos

- (3, 9) → [Pokemon Tower 2F](pokemon-tower.md#pokemon-tower-2f) · entrada 1.
- (18, 9) → [Pokemon Tower 4F](pokemon-tower.md#pokemon-tower-4f) · entrada 2.

### NPCs e objetos

<a id="pokemon-tower-3f-pokemontower3fchanneler1text"></a>
<a id="pokemon-tower-3f-pokemontower3fchanneler1battletext"></a>
<a id="pokemon-tower-3f-pokemontower3fchanneler1endbattletext"></a>
<a id="pokemon-tower-3f-pokemontower3fchanneler1afterbattletext"></a>
#### [Médium](../../../../data/maps/objects/PokemonTower3F.asm#L2)

- Sprite — [Médium](../../../../data/maps/objects/PokemonTower3F.asm#L17).
- Posição — (12, 3).
- Equipe — Gastly niv. 23. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Urrg...Awaa... Huhu...graa..”* · [Texto](../../../../text/PokemonTower3F.asm#L1)
- Ao terminar a batalha — *“Hwa! I'm saved!”* · [Texto](../../../../text/PokemonTower3F.asm#L6)
- Após a batalha — *“The GHOSTs can be identified by the SILPH SCOPE.”* · [Texto](../../../../text/PokemonTower3F.asm#L11)
- Rotina — [Interação](../../../../scripts/PokemonTower3F.asm#L33).

<a id="pokemon-tower-3f-pokemontower3fchanneler2text"></a>
<a id="pokemon-tower-3f-pokemontower3fchanneler2battletext"></a>
<a id="pokemon-tower-3f-pokemontower3fchanneler2endbattletext"></a>
<a id="pokemon-tower-3f-pokemontower3fchanneler2afterbattletext"></a>
#### [Médium](../../../../data/maps/objects/PokemonTower3F.asm#L3)

- Sprite — [Médium](../../../../data/maps/objects/PokemonTower3F.asm#L18).
- Posição — (9, 8).
- Equipe — Gastly niv. 24. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Kekeke.... Kwaaah!”* · [Texto](../../../../text/PokemonTower3F.asm#L17)
- Ao terminar a batalha — *“Hmm? What am I doing?”* · [Texto](../../../../text/PokemonTower3F.asm#L22)
- Após a batalha — *“Sorry! I was possessed!”* · [Texto](../../../../text/PokemonTower3F.asm#L27)
- Rotina — [Interação](../../../../scripts/PokemonTower3F.asm#L39).

<a id="pokemon-tower-3f-pokemontower3fchanneler3text"></a>
<a id="pokemon-tower-3f-pokemontower3fchanneler3battletext"></a>
<a id="pokemon-tower-3f-pokemontower3fchanneler3endbattletext"></a>
<a id="pokemon-tower-3f-pokemontower3fchanneler3afterbattletext"></a>
#### [Médium](../../../../data/maps/objects/PokemonTower3F.asm#L4)

- Sprite — [Médium](../../../../data/maps/objects/PokemonTower3F.asm#L19).
- Posição — (10, 13).
- Equipe — Gastly niv. 22. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Be gone! Evil spirit!”* · [Texto](../../../../text/PokemonTower3F.asm#L32)
- Ao terminar a batalha — *“Whew! The spirit left!”* · [Texto](../../../../text/PokemonTower3F.asm#L37)
- Após a batalha — *“My friends were possessed too!”* · [Texto](../../../../text/PokemonTower3F.asm#L42)
- Rotina — [Interação](../../../../scripts/PokemonTower3F.asm#L45).

#### [Item no chão](../../../../data/maps/objects/PokemonTower3F.asm#L5)

- Sprite — [Poké Ball](../../../../data/maps/objects/PokemonTower3F.asm#L20).
- Posição — (12, 1).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Escape Rope.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

### Encontros selvagens

#### Andando
Taxa de encontro — 10/256 por verificação.
[Tabela](../../../../data/wild/maps/PokemonTower3F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Gastly | 18–25 | 242/256 (94,53%) |
| Haunter | 20, 25 | 14/256 (5,47%) |

<a id="pokemon-tower-4f"></a>
## Pokémon Tower 4F

Mapa — [Objetos e entradas](../../../../data/maps/objects/PokemonTower4F.asm). · [Cabeçalho](../../../../data/maps/headers/PokemonTower4F.asm) · [Script do mapa](../../../../scripts/PokemonTower4F.asm)

### Acessos

- (3, 9) → [Pokemon Tower 5F](pokemon-tower.md#pokemon-tower-5f) · entrada 1.
- (18, 9) → [Pokemon Tower 3F](pokemon-tower.md#pokemon-tower-3f) · entrada 2.

### NPCs e objetos

<a id="pokemon-tower-4f-pokemontower4fchanneler1text"></a>
<a id="pokemon-tower-4f-pokemontower4fchanneler1battletext"></a>
<a id="pokemon-tower-4f-pokemontower4fchanneler1endbattletext"></a>
<a id="pokemon-tower-4f-pokemontower4fchanneler1afterbattletext"></a>
#### [Médium](../../../../data/maps/objects/PokemonTower4F.asm#L2)

- Sprite — [Médium](../../../../data/maps/objects/PokemonTower4F.asm#L19).
- Posição — (5, 10).
- Equipe — Gastly niv. 24. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“GHOST! No! Kwaaah!”* · [Texto](../../../../text/PokemonTower4F.asm#L1)
- Ao terminar a batalha — *“Where is the GHOST?”* · [Texto](../../../../text/PokemonTower4F.asm#L6)
- Após a batalha — *“I must have been dreaming...”* · [Texto](../../../../text/PokemonTower4F.asm#L11)
- Rotina — [Interação](../../../../scripts/PokemonTower4F.asm#L35).

<a id="pokemon-tower-4f-pokemontower4fchanneler2text"></a>
<a id="pokemon-tower-4f-pokemontower4fchanneler2battletext"></a>
<a id="pokemon-tower-4f-pokemontower4fchanneler2endbattletext"></a>
<a id="pokemon-tower-4f-pokemontower4fchanneler2afterbattletext"></a>
#### [Médium](../../../../data/maps/objects/PokemonTower4F.asm#L3)

- Sprite — [Médium](../../../../data/maps/objects/PokemonTower4F.asm#L20).
- Posição — (15, 7).
- Equipe — Gastly niv. 23, Gastly niv. 23. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Be cursed with me! Kwaaah!”* · [Texto](../../../../text/PokemonTower4F.asm#L16)
- Ao terminar a batalha — *“What!”* · [Texto](../../../../text/PokemonTower4F.asm#L21)
- Após a batalha — *“We can't crack the identity of the GHOSTs.”* · [Texto](../../../../text/PokemonTower4F.asm#L25)
- Rotina — [Interação](../../../../scripts/PokemonTower4F.asm#L41).

<a id="pokemon-tower-4f-pokemontower4fchanneler3text"></a>
<a id="pokemon-tower-4f-pokemontower4fchanneler3battletext"></a>
<a id="pokemon-tower-4f-pokemontower4fchanneler3endbattletext"></a>
<a id="pokemon-tower-4f-pokemontower4fchanneler3afterbattletext"></a>
#### [Médium](../../../../data/maps/objects/PokemonTower4F.asm#L4)

- Sprite — [Médium](../../../../data/maps/objects/PokemonTower4F.asm#L21).
- Posição — (14, 12).
- Equipe — Gastly niv. 22. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Huhuhu... Beat me not!”* · [Texto](../../../../text/PokemonTower4F.asm#L31)
- Ao terminar a batalha — *“Huh? Who? What?”* · [Texto](../../../../text/PokemonTower4F.asm#L36)
- Após a batalha — *“May the departed souls of Pokémon rest in peace...”* · [Texto](../../../../text/PokemonTower4F.asm#L41)
- Rotina — [Interação](../../../../scripts/PokemonTower4F.asm#L47).

#### [Item no chão](../../../../data/maps/objects/PokemonTower4F.asm#L5)

- Sprite — [Poké Ball](../../../../data/maps/objects/PokemonTower4F.asm#L22).
- Posição — (12, 10).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Elixer.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/PokemonTower4F.asm#L6)

- Sprite — [Poké Ball](../../../../data/maps/objects/PokemonTower4F.asm#L23).
- Posição — (9, 10).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Awakening.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/PokemonTower4F.asm#L7)

- Sprite — [Poké Ball](../../../../data/maps/objects/PokemonTower4F.asm#L24).
- Posição — (12, 16).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — HP Up.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

### Encontros selvagens

#### Andando
Taxa de encontro — 10/256 por verificação.
[Tabela](../../../../data/wild/maps/PokemonTower4F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Gastly | 18–25 | 242/256 (94,53%) |
| Haunter | 20, 25 | 14/256 (5,47%) |

<a id="pokemon-tower-5f"></a>
## Pokémon Tower 5F

Mapa — [Objetos e entradas](../../../../data/maps/objects/PokemonTower5F.asm). · [Cabeçalho](../../../../data/maps/headers/PokemonTower5F.asm) · [Script do mapa](../../../../scripts/PokemonTower5F.asm)

### Acessos

- (3, 9) → [Pokemon Tower 4F](pokemon-tower.md#pokemon-tower-4f) · entrada 1.
- (18, 9) → [Pokemon Tower 6F](pokemon-tower.md#pokemon-tower-6f) · entrada 1.

### NPCs e objetos

<a id="pokemon-tower-5f-pokemontower5fchanneler1text"></a>
#### [Médium](../../../../data/maps/objects/PokemonTower5F.asm#L2)

- Sprite — [Médium](../../../../data/maps/objects/PokemonTower5F.asm#L19).
- Posição — (12, 8).
- Diálogo — *“Come, child! I sealed this space with white magic! You can rest here!”* · [Texto](../../../../text/PokemonTower5F.asm#L1)
- Rotina — [Interação](../../../../scripts/PokemonTower5F.asm#L74).

<a id="pokemon-tower-5f-pokemontower5fchanneler2text"></a>
<a id="pokemon-tower-5f-pokemontower5fchanneler2battletext"></a>
<a id="pokemon-tower-5f-pokemontower5fchanneler2endbattletext"></a>
<a id="pokemon-tower-5f-pokemontower5fchanneler2afterbattletext"></a>
#### [Médium](../../../../data/maps/objects/PokemonTower5F.asm#L3)

- Sprite — [Médium](../../../../data/maps/objects/PokemonTower5F.asm#L20).
- Posição — (17, 7).
- Equipe — Haunter niv. 23. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Give...me... your...soul...”* · [Texto](../../../../text/PokemonTower5F.asm#L9)
- Ao terminar a batalha — *“Gasp!”* · [Texto](../../../../text/PokemonTower5F.asm#L14)
- Após a batalha — *“I was under possession!”* · [Texto](../../../../text/PokemonTower5F.asm#L18)
- Rotina — [Interação](../../../../scripts/PokemonTower5F.asm#L78).

<a id="pokemon-tower-5f-pokemontower5fchanneler3text"></a>
<a id="pokemon-tower-5f-pokemontower5fchanneler3battletext"></a>
<a id="pokemon-tower-5f-pokemontower5fchanneler3endbattletext"></a>
<a id="pokemon-tower-5f-pokemontower5fchanneler3afterbattletext"></a>
#### [Médium](../../../../data/maps/objects/PokemonTower5F.asm#L4)

- Sprite — [Médium](../../../../data/maps/objects/PokemonTower5F.asm#L21).
- Posição — (14, 3).
- Equipe — Gastly niv. 22. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“You...shall... join...us...”* · [Texto](../../../../text/PokemonTower5F.asm#L23)
- Ao terminar a batalha — *“What a nightmare!”* · [Texto](../../../../text/PokemonTower5F.asm#L28)
- Após a batalha — *“I was possessed!”* · [Texto](../../../../text/PokemonTower5F.asm#L33)
- Rotina — [Interação](../../../../scripts/PokemonTower5F.asm#L96).

<a id="pokemon-tower-5f-pokemontower5fchanneler4text"></a>
<a id="pokemon-tower-5f-pokemontower5fchanneler4battletext"></a>
<a id="pokemon-tower-5f-pokemontower5fchanneler4endbattletext"></a>
<a id="pokemon-tower-5f-pokemontower5fchanneler4afterbattletext"></a>
#### [Médium](../../../../data/maps/objects/PokemonTower5F.asm#L5)

- Sprite — [Médium](../../../../data/maps/objects/PokemonTower5F.asm#L22).
- Posição — (6, 10).
- Equipe — Gastly niv. 24. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Zombies!”* · [Texto](../../../../text/PokemonTower5F.asm#L37)
- Ao terminar a batalha — *“Ha?”* · [Texto](../../../../text/PokemonTower5F.asm#L41)
- Após a batalha — *“I regained my senses!”* · [Texto](../../../../text/PokemonTower5F.asm#L45)
- Rotina — [Interação](../../../../scripts/PokemonTower5F.asm#L114).

<a id="pokemon-tower-5f-pokemontower5fchanneler5text"></a>
<a id="pokemon-tower-5f-pokemontower5fchanneler5battletext"></a>
<a id="pokemon-tower-5f-pokemontower5fchanneler5endbattletext"></a>
<a id="pokemon-tower-5f-pokemontower5fchanneler5afterbattletext"></a>
#### [Médium](../../../../data/maps/objects/PokemonTower5F.asm#L6)

- Sprite — [Médium](../../../../data/maps/objects/PokemonTower5F.asm#L23).
- Posição — (9, 16).
- Equipe — Haunter niv. 22. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Urgah... Urff....”* · [Texto](../../../../text/PokemonTower5F.asm#L50)
- Ao terminar a batalha — *“Whoo!”* · [Texto](../../../../text/PokemonTower5F.asm#L55)
- Após a batalha — *“I fell to evil spirits despite my training!”* · [Texto](../../../../text/PokemonTower5F.asm#L59)
- Rotina — [Interação](../../../../scripts/PokemonTower5F.asm#L132).

#### [Item no chão](../../../../data/maps/objects/PokemonTower5F.asm#L7)

- Sprite — [Poké Ball](../../../../data/maps/objects/PokemonTower5F.asm#L24).
- Posição — (6, 14).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Nugget.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

### Cenas e interações adicionais

<a id="pokemon-tower-5f-pokemontower5fpurifiedzonetext"></a>
#### Purified Zone

- Diálogo — *“Entered purified, protected zone! &lt;PLAYER&gt;'s Pokémon are fully healed!”* · [Texto](../../../../text/PokemonTower5F.asm#L65)
- Rotina — [Interação](../../../../scripts/PokemonTower5F.asm#L150).


### Interações ocultas e cenário

#### Item oculto — Elixer

- Posição — (4, 12).
- [Declaração](../../../../data/events/hidden_events.asm#L408).
- Ação — Pode ser recolhido ao interagir com o cenário.

### Encontros selvagens

#### Andando
Taxa de encontro — 15/256 por verificação.
[Tabela](../../../../data/wild/maps/PokemonTower5F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Gastly | 21–27 | 229/256 (89,45%) |
| Cubone | 20 | 13/256 (5,08%) |
| Haunter | 22, 27 | 14/256 (5,47%) |

<a id="pokemon-tower-6f"></a>
## Pokémon Tower 6F

**Equipes de batalha:** [Blue — proposta condicional](../teams/blue.md#lavender).

Mapa — [Objetos e entradas](../../../../data/maps/objects/PokemonTower6F.asm). · [Cabeçalho](../../../../data/maps/headers/PokemonTower6F.asm) · [Script do mapa](../../../../scripts/PokemonTower6F.asm)

### Acessos

- (18, 9) → [Pokemon Tower 5F](pokemon-tower.md#pokemon-tower-5f) · entrada 2.
- (9, 16) → [Pokemon Tower 7F](pokemon-tower.md#pokemon-tower-7f) · entrada 1.

### NPCs e objetos

<a id="pokemon-tower-6f-pokemontower6fchanneler1text"></a>
<a id="pokemon-tower-6f-pokemontower6fchanneler1battletext"></a>
<a id="pokemon-tower-6f-pokemontower6fchanneler1endbattletext"></a>
<a id="pokemon-tower-6f-pokemontower6fchanneler1afterbattletext"></a>
#### [Médium](../../../../data/maps/objects/PokemonTower6F.asm#L2)

- Sprite — [Médium](../../../../data/maps/objects/PokemonTower6F.asm#L18).
- Posição — (12, 10).
- Equipe — Gastly niv. 22, Gastly niv. 22, Gastly niv. 22. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Give...me... blood...”* · [Texto](../../../../text/PokemonTower6F.asm#L15)
- Ao terminar a batalha — *“Groan!”* · [Texto](../../../../text/PokemonTower6F.asm#L20)
- Após a batalha — *“I feel anemic and weak...”* · [Texto](../../../../text/PokemonTower6F.asm#L24)
- Rotina — [Interação](../../../../scripts/PokemonTower6F.asm#L119).

<a id="pokemon-tower-6f-pokemontower6fchanneler2text"></a>
<a id="pokemon-tower-6f-pokemontower6fchanneler2battletext"></a>
<a id="pokemon-tower-6f-pokemontower6fchanneler2endbattletext"></a>
<a id="pokemon-tower-6f-pokemontower6fchanneler2afterbattletext"></a>
#### [Médium](../../../../data/maps/objects/PokemonTower6F.asm#L3)

- Sprite — [Médium](../../../../data/maps/objects/PokemonTower6F.asm#L19).
- Posição — (9, 5).
- Equipe — Gastly niv. 24. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Urff... Kwaah!”* · [Texto](../../../../text/PokemonTower6F.asm#L29)
- Ao terminar a batalha — *“Some- thing fell out!”* · [Texto](../../../../text/PokemonTower6F.asm#L33)
- Após a batalha — *“Hair didn't fall out! It was an evil spirit!”* · [Texto](../../../../text/PokemonTower6F.asm#L38)
- Rotina — [Interação](../../../../scripts/PokemonTower6F.asm#L125).

<a id="pokemon-tower-6f-pokemontower6fchanneler3text"></a>
<a id="pokemon-tower-6f-pokemontower6fchanneler3battletext"></a>
<a id="pokemon-tower-6f-pokemontower6fchanneler3endbattletext"></a>
<a id="pokemon-tower-6f-pokemontower6fchanneler3afterbattletext"></a>
#### [Médium](../../../../data/maps/objects/PokemonTower6F.asm#L4)

- Sprite — [Médium](../../../../data/maps/objects/PokemonTower6F.asm#L20).
- Posição — (16, 5).
- Equipe — Gastly niv. 24. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Ke..ke...ke... ke..ke...ke!!”* · [Texto](../../../../text/PokemonTower6F.asm#L44)
- Ao terminar a batalha — *“Keee!”* · [Texto](../../../../text/PokemonTower6F.asm#L49)
- Após a batalha — *“What's going on here?”* · [Texto](../../../../text/PokemonTower6F.asm#L53)
- Rotina — [Interação](../../../../scripts/PokemonTower6F.asm#L131).

#### [Item no chão](../../../../data/maps/objects/PokemonTower6F.asm#L5)

- Sprite — [Poké Ball](../../../../data/maps/objects/PokemonTower6F.asm#L21).
- Posição — (6, 8).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Rare Candy.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/PokemonTower6F.asm#L6)

- Sprite — [Poké Ball](../../../../data/maps/objects/PokemonTower6F.asm#L22).
- Posição — (14, 14).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — X Accuracy.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

### Cenas e interações adicionais

<a id="pokemon-tower-6f-pokemontower6fbegonetext"></a>
#### Be Gone

- Diálogo — *“Be gone... Intruders...”* · [Texto](../../../../text/PokemonTower6F.asm#L58)
- Rotina — [Interação](../../../../scripts/PokemonTower6F.asm#L194).

<a id="pokemon-tower-6f-pokemontower6fmarowakdepartedtext"></a>
#### Marowak Departed

- Diálogo — *“The GHOST was the restless soul of CUBONE's mother!”* · [Texto](../../../../text/PokemonTower6F.asm#L1)
- Diálogo — *“The mother's soul was calmed. It departed to the afterlife!”* · [Texto](../../../../text/PokemonTower6F.asm#L7)
- Rotina — [Interação](../../../../scripts/PokemonTower6F.asm#L137).

<a id="pokemon-tower-6f-pokemontower6fghostwascubonesmothertext"></a>
#### Ghost Was Cubones Mother

- Diálogo — *“The GHOST was the restless soul of CUBONE's mother!”* · [Texto](../../../../text/PokemonTower6F.asm#L1)
- Rotina — [Interação](../../../../scripts/PokemonTower6F.asm#L150).

<a id="pokemon-tower-6f-pokemontower6fsoulwascalmedtext"></a>
#### Soul Was Calmed

- Diálogo — *“The mother's soul was calmed. It departed to the afterlife!”* · [Texto](../../../../text/PokemonTower6F.asm#L7)
- Rotina — [Interação](../../../../scripts/PokemonTower6F.asm#L154).

### Encontros selvagens

#### Andando
Taxa de encontro — 15/256 por verificação.
[Tabela](../../../../data/wild/maps/PokemonTower6F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Gastly | 21–27 | 229/256 (89,45%) |
| Cubone | 22 | 13/256 (5,08%) |
| Haunter | 22, 27 | 14/256 (5,47%) |

<a id="pokemon-tower-7f"></a>
## Pokémon Tower 7F

Mapa — [Objetos e entradas](../../../../data/maps/objects/PokemonTower7F.asm). · [Cabeçalho](../../../../data/maps/headers/PokemonTower7F.asm) · [Script do mapa](../../../../scripts/PokemonTower7F.asm)

### Acessos

- (9, 16) → [Pokemon Tower 6F](pokemon-tower.md#pokemon-tower-6f) · entrada 2.

### NPCs e objetos

<a id="pokemon-tower-7f-pokemontower7fjessiejamestext"></a>
<a id="pokemon-tower-7f-pokemontower7fjessiejamesendbattletext"></a>
#### [Jessie](../../../../data/maps/objects/PokemonTower7F.asm#L2)

- Sprite — [Jessie](../../../../data/maps/objects/PokemonTower7F.asm#L15).
- Posição — (10, 8).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Diálogo — *“You will regret this!”* · [Texto](../../../../text/PokemonTower7F.asm#L16)
- Rotina — [Interação](../../../../scripts/PokemonTower7F.asm#L266).

#### [James](../../../../data/maps/objects/PokemonTower7F.asm#L3)

- Sprite — [James](../../../../data/maps/objects/PokemonTower7F.asm#L16).
- Posição — (11, 8).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Rotina — [Interação](../../../../scripts/PokemonTower7F.asm#L266).

<a id="pokemon-tower-7f-pokemontower7fmrfujitext"></a>
#### [Fuji](../../../../data/maps/objects/PokemonTower7F.asm#L4)

- Sprite — [Mr Fuji](../../../../data/maps/objects/PokemonTower7F.asm#L17).
- Posição — (10, 3).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/PokemonTower7F.asm#L237).
- Diálogo — *“MR.FUJI: Heh? You came to save me? Thank you. But, I came here of my own free will. I came to calm the soul of CUBONE's mother. I think MAROWAK's spirit has gone to the afterlife. I must thank you for your kind concern! Follow me to my home, Pokémon HOUSE at the foot of this tower.”* · [Texto](../../../../text/PokemonTower7F.asm#L27)
- Rotina — [Interação](../../../../scripts/PokemonTower7F.asm#L300).

### Cenas e interações adicionais

<a id="pokemon-tower-7f-pokemontower7ftext4"></a>
#### Cena local

- Diálogo — *“Stop right there!”* · [Texto](../../../../text/PokemonTower7F.asm#L1)
- Rotina — [Interação](../../../../scripts/PokemonTower7F.asm#L269).

<a id="pokemon-tower-7f-pokemontower7ftext5"></a>
#### Cena local

- Diálogo — *“Grampa here wanted to complain, so we're setting him straight. So render yourself invisible, or prepare to fight!”* · [Texto](../../../../text/PokemonTower7F.asm#L5)
- Rotina — [Interação](../../../../scripts/PokemonTower7F.asm#L285).

<a id="pokemon-tower-7f-pokemontower7ftext6"></a>
#### Cena local

- Diálogo — *“Looks like TEAM ROCKET's blasting off again!”* · [Texto](../../../../text/PokemonTower7F.asm#L21)
- Rotina — [Interação](../../../../scripts/PokemonTower7F.asm#L293).

### Encontros selvagens

#### Andando
Taxa de encontro — 20/256 por verificação.
[Tabela](../../../../data/wild/maps/PokemonTower7F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Gastly | 23–29 | 229/256 (89,45%) |
| Cubone | 24 | 13/256 (5,08%) |
| Haunter | 24, 29 | 14/256 (5,47%) |

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Luto e proteção.
**Eventos de referência** — Yellow: espíritos e Marowak. Hack: Blue protege Cubone no primeiro andar e Ghost Marowak é capturável.
**Referências narrativas** — [06-lavender](../acts/06-lavender.md).
**Conhecimento local** — Visitantes conhecem os túmulos; o espírito conhece a própria história.
**Continuidade** — Lavender introduz o luto; Blue leva Cubone consigo antes do sexto andar.

- [Mulher de meia-idade](../../../../data/maps/objects/PokemonTower1F.asm#L20) · Interação existente · [Texto](../../../../text/PokemonTower1F.asm#L8) · [Rotina](../../../../scripts/PokemonTower1F.asm#L17). “Venho limpar esta lápide toda semana. Meu Pokémon também gostava de visitar este lugar.”

- [Médium](../../../../data/maps/objects/PokemonTower1F.asm#L23) · Interação existente · [Texto](../../../../text/PokemonTower1F.asm#L27) · [Rotina](../../../../scripts/PokemonTower1F.asm#L29). “O pequeno Cubone esperava perto da entrada. Espero que encontre alguém em quem confiar.”

**Exibição** — A lembrança de Cubone depende da cena de proteção por Blue. Antes dela, evitar afirmar que ele já saiu.

### Expansão de diálogos

Condições narrativas — Relatos de Cubone e do espírito dependem das cenas e do estado da torre. Preservar as restrições da Silph Scope e dos encontros. Quando a cena de Blue ainda não ocorreu, manter a fala de espera.

Propostas adicionais para objetos existentes. Preservar as ações, condições e informações funcionais da rotina original. O trecho proposto substitui a fala de ambientação ou pode ser inserido no ponto indicado após a preservação das mensagens obrigatórias.

- [Médium](../../../../data/maps/objects/PokemonTower5F.asm#L20) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/PokemonTower5F.asm#L18) · [Rotina](../../../../scripts/PokemonTower5F.asm#L78). “Quando esse espírito apareceu, senti que tentava proteger alguém. A Silph Scope pode revelar sua forma.”
  - Original catalogado — `I was under possession!`.
  - Exibição — Interação existente em PokemonTower5F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Médium](../../../../data/maps/objects/PokemonTower3F.asm#L17) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/PokemonTower3F.asm#L11) · [Rotina](../../../../scripts/PokemonTower3F.asm#L33). “O grito do sexto andar me fez parar na escada. Até os outros espíritos pareciam inquietos.”
  - Original catalogado — `The GHOSTs can be identified by the SILPH SCOPE.`.
  - Exibição — Interação existente em PokemonTower3F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Médium](../../../../data/maps/objects/PokemonTower4F.asm#L19) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/PokemonTower4F.asm#L11) · [Rotina](../../../../scripts/PokemonTower4F.asm#L35). “Tentei chegar ao andar de cima e vi um fantasma diante de mim. Recuar foi tudo que consegui fazer.”
  - Original catalogado — `I must have been dreaming...`.
  - Exibição — Interação existente em PokemonTower4F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Médium](../../../../data/maps/objects/PokemonTower6F.asm#L18) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/PokemonTower6F.asm#L24) · [Rotina](../../../../scripts/PokemonTower6F.asm#L119). “Há uma presença no sexto andar. Sinto sua tristeza mesmo quando o corredor fica quieto.”
  - Original catalogado — `I feel anemic and weak...`.
  - Exibição — Interação existente em PokemonTower6F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Garota](../../../../data/maps/objects/PokemonTower1F.asm#L22) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/PokemonTower1F.asm#L22) · [Rotina](../../../../scripts/PokemonTower1F.asm#L25). “Meu Growlithe gostava de deitar perto da janela. Ainda olho para lá quando chego em casa.”
  - Original catalogado — `My GROWLITHE... Why did you die?`.
  - Exibição — Interação existente em PokemonTower1F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Médium](../../../../data/maps/objects/PokemonTower2F.asm#L16) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/PokemonTower2F.asm#L49) · [Rotina](../../../../scripts/PokemonTower2F.asm#L176). “Os médiuns não conseguem identificar todos os espíritos. Uma Silph Scope pode ajudar a enxergar sua forma.”
  - Original catalogado — `Even we could not identify the wayward GHOSTs! A SILPH SCOPE might be able to unmask them.`.
  - Exibição — Interação existente em PokemonTower2F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Médium](../../../../data/maps/objects/PokemonTower5F.asm#L21) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/PokemonTower5F.asm#L33) · [Rotina](../../../../scripts/PokemonTower5F.asm#L96). “Às vezes o corredor parece cheio de vozes. Parei de tentar responder a cada uma delas.”
  - Original catalogado — `I was possessed!`.
  - Exibição — Interação existente em PokemonTower5F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Médium](../../../../data/maps/objects/PokemonTower3F.asm#L18) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/PokemonTower3F.asm#L27) · [Rotina](../../../../scripts/PokemonTower3F.asm#L39). “A torre guarda lembranças de muitas famílias. Hoje ouvi passos que terminaram antes de chegar à escada.”
  - Original catalogado — `Sorry! I was possessed!`.
  - Exibição — Interação existente em PokemonTower3F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Médium](../../../../data/maps/objects/PokemonTower4F.asm#L20) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/PokemonTower4F.asm#L25) · [Rotina](../../../../scripts/PokemonTower4F.asm#L41). “Eu queria ajudar Cubone, mas ele se encolheu quando me aproximei. Deixei espaço para ele respirar.”
  - Original catalogado — `We can't crack the identity of the GHOSTs.`.
  - Exibição — Interação existente em PokemonTower4F. Manter as condições originais; conferir o ponto de inserção na rotina.
