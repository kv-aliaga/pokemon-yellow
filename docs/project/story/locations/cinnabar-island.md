# Cinnabar Island

## Descrição

Ilha com laboratório, ginásio e a Pokémon Mansion.

## Construções

5 prédios com entrada. A contagem considera destinos com entrada no mapa; fachadas decorativas podem existir sem interior acessível. Consulte os acessos abaixo para as coordenadas.


## Atos relacionados

- [Ato 09-cinnabar](../acts/09-cinnabar.md)

<a id="cinnabar-island"></a>
## Cinnabar Island

Mapa — [Objetos e entradas](../../../../data/maps/objects/CinnabarIsland.asm). · [Cabeçalho](../../../../data/maps/headers/CinnabarIsland.asm) · [Script do mapa](../../../../scripts/CinnabarIsland.asm)

### Acessos

- Norte — [Route 21](routes/route-21.md#route-21).
- Leste — [Route 20](routes/route-20.md#route-20).
- (6, 3) → [Pokemon Mansion 1F](pokemon-mansion.md#pokemon-mansion-1f) · entrada 2.
- (18, 3) → [Cinnabar Gym](cinnabar-island.md#cinnabar-gym) · entrada 1.
- (6, 9) → [Cinnabar Lab](cinnabar-island.md#cinnabar-lab) · entrada 1.
- (11, 11) → [Cinnabar Pokecenter](cinnabar-island.md#cinnabar-pokecenter) · entrada 1.
- (15, 11) → [Cinnabar Mart](cinnabar-island.md#cinnabar-mart) · entrada 1.

### NPCs e objetos

<a id="cinnabar-island-cinnabarislandgirltext"></a>
#### [Garota](../../../../data/maps/objects/CinnabarIsland.asm#L2)

- Sprite — [Garota](../../../../data/maps/objects/CinnabarIsland.asm#L23).
- Posição — (12, 5).
- Movimento — Horizontal.
- Diálogo — *“CINNABAR GYM's BLAINE is an odd man who has lived here for decades.”* · [Texto](../../../../text/CinnabarIsland.asm#L6)
- Rotina — [Interação](../../../../scripts/CinnabarIsland.asm#L69).

<a id="cinnabar-island-cinnabarislandgamblertext"></a>
#### [Apostador](../../../../data/maps/objects/CinnabarIsland.asm#L3)

- Sprite — [Apostador](../../../../data/maps/objects/CinnabarIsland.asm#L24).
- Posição — (14, 6).
- Diálogo — *“Scientists conduct experiments in the burned-out building. But something strange has been appearing along the eastern shore.”* · [Texto](../../../../text/CinnabarIsland.asm#L13)
- Após o evento — *“Scientists conduct experiments in the burned-out building. The strange lights on the shore have stopped.”* · [Texto](../../../../text/CinnabarIsland.asm#L45)
- Rotina — [Interação](../../../../scripts/CinnabarIsland.asm#L73).

### Placas e cenário

<a id="cinnabar-island-cinnabarislandsigntext"></a>
#### [Placa](../../../../data/maps/objects/CinnabarIsland.asm#L16)

- Posição — (9, 5).
- Diálogo — *“CINNABAR ISLAND The Fiery Town of Burning Desire”* · [Texto](../../../../text/CinnabarIsland.asm#L25)
- Rotina — [Interação](../../../../scripts/CinnabarIsland.asm#L91).

#### [Placa — Mart](../../../../data/maps/objects/CinnabarIsland.asm#L17)

- Posição — (16, 11).
- Interação — [MartSignText](shared-interactions.md#compartilhada-martsigntext).

#### [Placa — Pokecenter](../../../../data/maps/objects/CinnabarIsland.asm#L18)

- Posição — (12, 11).
- Interação — [PokeCenterSignText](shared-interactions.md#compartilhada-pokecentersigntext).

<a id="cinnabar-island-cinnabarislandpokemonlabsigntext"></a>
#### [Placa — Pokémonlab](../../../../data/maps/objects/CinnabarIsland.asm#L19)

- Posição — (9, 11).
- Diálogo — *“Pokémon LAB”* · [Texto](../../../../text/CinnabarIsland.asm#L31)
- Rotina — [Interação](../../../../scripts/CinnabarIsland.asm#L95).

<a id="cinnabar-island-cinnabarislandgymsigntext"></a>
#### [Placa — Gym](../../../../data/maps/objects/CinnabarIsland.asm#L20)

- Posição — (13, 3).
- Diálogo — *“CINNABAR ISLAND Pokémon GYM LEADER: BLAINE The Hot-Headed Quiz Master!”* · [Texto](../../../../text/CinnabarIsland.asm#L35)
- Rotina — [Interação](../../../../scripts/CinnabarIsland.asm#L99).

### Cenas e interações adicionais

<a id="cinnabar-island-cinnabarislanddoorislockedtext"></a>
#### Door Is Locked

- Diálogo — *“The door is locked...”* · [Texto](../../../../text/CinnabarIsland.asm#L1)
- Rotina — [Interação](../../../../scripts/CinnabarIsland.asm#L65).

### Encontros selvagens

#### Super Rod
Distribuição após a fisgada.
[Tabela](../../../../data/wild/super_rod.asm) · [Seleção](../../../../engine/items/super_rod.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Staryu | 10, 15 | 153/256 (59,77%) |
| Tentacool | 15, 30 | 103/256 (40,23%) |

<a id="cinnabar-gym"></a>
## Cinnabar Gym

**Equipes de batalha:** [Blaine](../teams/leaders/blaine.md).

Mapa — [Objetos e entradas](../../../../data/maps/objects/CinnabarGym.asm). · [Cabeçalho](../../../../data/maps/headers/CinnabarGym.asm) · [Script do mapa](../../../../scripts/CinnabarGym.asm)

### Acessos

- (16, 17) → mapa de origem · entrada 2.
- (17, 17) → mapa de origem · entrada 2.

### NPCs e objetos

<a id="cinnabar-gym-cinnabargymblainetext"></a>
<a id="cinnabar-gym-cinnabargymblainevolcanobadgeinfotext"></a>
<a id="cinnabar-gym-cinnabargymblainereceivedtm38text"></a>
<a id="cinnabar-gym-cinnabargymblainetm38noroomtext"></a>
#### [Blaine](../../../../data/maps/objects/CinnabarGym.asm#L2)

- Sprite — [Silph President](../../../../data/maps/objects/CinnabarGym.asm#L22).
- Posição — (3, 3).
- Equipe — Ninetales niv. 48, Rapidash niv. 50, Arcanine niv. 54. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Hah! I am BLAINE! I am the LEADER of CINNABAR GYM! My fiery Pokémon will incinerate all challengers! Hah! You better have BURN HEAL!”* · [Texto](../../../../text/CinnabarGym.asm#L1)
- Ao receber — *“I have burnt out! You have earned the VOLCANOBADGE!”* · [Texto](../../../../text/CinnabarGym.asm#L16)
- Diálogo — *“FIRE BLAST is the ultimate fire technique! Don't waste it on water Pokémon!”* · [Texto](../../../../text/CinnabarGym.asm#L24)
- Diálogo — *“Hah! The VOLCANOBADGE heightens the SPECIAL abilities of your Pokémon! Here, you can have this too!”* · [Texto](../../../../text/CinnabarGym.asm#L33)
- Ao receber — *“&lt;PLAYER&gt; received [wStringBuffer] !”* · [Texto](../../../../text/CinnabarGym.asm#L45)
- Após receber o item — *“TM38 contains FIRE BLAST! Teach it to fire- type Pokémon! CHARMELEON or PONYTA would be good bets!”* · [Texto](../../../../text/CinnabarGym.asm#L52)
- Sem espaço na mochila — *“Make room for my gift!”* · [Texto](../../../../text/CinnabarGym.asm#L66)
- Rotina — [Interação](../../../../scripts/CinnabarGym.asm#L272).

<a id="cinnabar-gym-cinnabargymsupernerd1"></a>
#### [Super Nerd](../../../../data/maps/objects/CinnabarGym.asm#L3)

- Sprite — [Super Nerd](../../../../data/maps/objects/CinnabarGym.asm#L23).
- Posição — (17, 2).
- Equipe — Vulpix niv. 36, Vulpix niv. 36, Ninetales niv. 36. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Do you know how hot Pokémon fire breath can get?”* · [Texto](../../../../text/CinnabarGym.asm#L71)
- Ao terminar a batalha — *“Yow! Hot, hot, hot!”* · [Texto](../../../../text/CinnabarGym.asm#L77)
- Após a batalha — *“Fire, or to be more precise, combustion... Blah, blah, blah, blah...”* · [Texto](../../../../text/CinnabarGym.asm#L82)
- Rotina — [Interação](../../../../scripts/CinnabarGym.asm#L323).

<a id="cinnabar-gym-cinnabargymsupernerd2"></a>
#### [Super Nerd](../../../../data/maps/objects/CinnabarGym.asm#L4)

- Sprite — [Super Nerd](../../../../data/maps/objects/CinnabarGym.asm#L24).
- Posição — (17, 8).
- Equipe — Growlithe niv. 36, Vulpix niv. 36, Ninetales niv. 36. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Diálogo — *“This GYM is also known as the QUIZ GYM. You have to take a quiz if you want to see BLAINE. You don't have to fight us if you get it right.”* · [Texto](../../../../text/CinnabarGym.asm#L214)
- Diálogo — *“Think you can do it?”* · [Texto](../../../../text/CinnabarGym.asm#L228)
- Diálogo — *“This one's tricky!”* · [Texto](../../../../text/CinnabarGym.asm#L233)
- Diálogo — *“Pokémon enjoy quizzes too!”* · [Texto](../../../../text/CinnabarGym.asm#L237)
- Diálogo — *“I like it here at QUIZ GYM.”* · [Texto](../../../../text/CinnabarGym.asm#L242)
- Diálogo — *“This is the last question.”* · [Texto](../../../../text/CinnabarGym.asm#L247)
- Antes da batalha — *“I was a thief, but I became straight as a trainer!”* · [Texto](../../../../text/CinnabarGym.asm#L91)
- Ao terminar a batalha — *“I surrender!”* · [Texto](../../../../text/CinnabarGym.asm#L97)
- Após a batalha — *“I can't help stealing other people's Pokémon!”* · [Texto](../../../../text/CinnabarGym.asm#L102)
- Rotina — [Interação](../../../../scripts/CinnabarGym.asm#L351).

<a id="cinnabar-gym-cinnabargymsupernerd3"></a>
#### [Super Nerd](../../../../data/maps/objects/CinnabarGym.asm#L5)

- Sprite — [Super Nerd](../../../../data/maps/objects/CinnabarGym.asm#L25).
- Posição — (11, 4).
- Equipe — Ponyta niv. 34, Charmander niv. 34, Vulpix niv. 34, Growlithe niv. 34. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Diálogo — *“This GYM is also known as the QUIZ GYM. You have to take a quiz if you want to see BLAINE. You don't have to fight us if you get it right.”* · [Texto](../../../../text/CinnabarGym.asm#L214)
- Diálogo — *“Think you can do it?”* · [Texto](../../../../text/CinnabarGym.asm#L228)
- Diálogo — *“This one's tricky!”* · [Texto](../../../../text/CinnabarGym.asm#L233)
- Diálogo — *“Pokémon enjoy quizzes too!”* · [Texto](../../../../text/CinnabarGym.asm#L237)
- Diálogo — *“I like it here at QUIZ GYM.”* · [Texto](../../../../text/CinnabarGym.asm#L242)
- Diálogo — *“This is the last question.”* · [Texto](../../../../text/CinnabarGym.asm#L247)
- Antes da batalha — *“You can't win! I have studied Pokémon totally!”* · [Texto](../../../../text/CinnabarGym.asm#L108)
- Ao terminar a batalha — *“Waah! My studies!”* · [Texto](../../../../text/CinnabarGym.asm#L114)
- Após a batalha — *“My theories are too complicated for you!”* · [Texto](../../../../text/CinnabarGym.asm#L119)
- Rotina — [Interação](../../../../scripts/CinnabarGym.asm#L386).

<a id="cinnabar-gym-cinnabargymsupernerd4"></a>
#### [Super Nerd](../../../../data/maps/objects/CinnabarGym.asm#L6)

- Sprite — [Super Nerd](../../../../data/maps/objects/CinnabarGym.asm#L26).
- Posição — (11, 8).
- Equipe — Ponyta niv. 41. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Diálogo — *“This GYM is also known as the QUIZ GYM. You have to take a quiz if you want to see BLAINE. You don't have to fight us if you get it right.”* · [Texto](../../../../text/CinnabarGym.asm#L214)
- Diálogo — *“Think you can do it?”* · [Texto](../../../../text/CinnabarGym.asm#L228)
- Diálogo — *“This one's tricky!”* · [Texto](../../../../text/CinnabarGym.asm#L233)
- Diálogo — *“Pokémon enjoy quizzes too!”* · [Texto](../../../../text/CinnabarGym.asm#L237)
- Diálogo — *“I like it here at QUIZ GYM.”* · [Texto](../../../../text/CinnabarGym.asm#L242)
- Diálogo — *“This is the last question.”* · [Texto](../../../../text/CinnabarGym.asm#L247)
- Antes da batalha — *“I just like using fire Pokémon!”* · [Texto](../../../../text/CinnabarGym.asm#L125)
- Ao terminar a batalha — *“Too hot to handle!”* · [Texto](../../../../text/CinnabarGym.asm#L130)
- Após a batalha — *“I wish there was a thief Pokémon! I'd use that!”* · [Texto](../../../../text/CinnabarGym.asm#L135)
- Rotina — [Interação](../../../../scripts/CinnabarGym.asm#L421).

<a id="cinnabar-gym-cinnabargymsupernerd5"></a>
#### [Super Nerd](../../../../data/maps/objects/CinnabarGym.asm#L7)

- Sprite — [Super Nerd](../../../../data/maps/objects/CinnabarGym.asm#L27).
- Posição — (11, 14).
- Equipe — Rapidash niv. 41. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Diálogo — *“This GYM is also known as the QUIZ GYM. You have to take a quiz if you want to see BLAINE. You don't have to fight us if you get it right.”* · [Texto](../../../../text/CinnabarGym.asm#L214)
- Diálogo — *“Think you can do it?”* · [Texto](../../../../text/CinnabarGym.asm#L228)
- Diálogo — *“This one's tricky!”* · [Texto](../../../../text/CinnabarGym.asm#L233)
- Diálogo — *“Pokémon enjoy quizzes too!”* · [Texto](../../../../text/CinnabarGym.asm#L237)
- Diálogo — *“I like it here at QUIZ GYM.”* · [Texto](../../../../text/CinnabarGym.asm#L242)
- Diálogo — *“This is the last question.”* · [Texto](../../../../text/CinnabarGym.asm#L247)
- Antes da batalha — *“I know why BLAINE became a trainer!”* · [Texto](../../../../text/CinnabarGym.asm#L141)
- Ao terminar a batalha — *“Ow!”* · [Texto](../../../../text/CinnabarGym.asm#L146)
- Após a batalha — *“BLAINE was lost in the mountains when a fiery bird Pokémon appeared. Its light enabled BLAINE to find his way down!”* · [Texto](../../../../text/CinnabarGym.asm#L150)
- Rotina — [Interação](../../../../scripts/CinnabarGym.asm#L456).

<a id="cinnabar-gym-cinnabargymsupernerd6"></a>
#### [Super Nerd](../../../../data/maps/objects/CinnabarGym.asm#L8)

- Sprite — [Super Nerd](../../../../data/maps/objects/CinnabarGym.asm#L28).
- Posição — (3, 14).
- Equipe — Vulpix niv. 37, Growlithe niv. 37. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Diálogo — *“This GYM is also known as the QUIZ GYM. You have to take a quiz if you want to see BLAINE. You don't have to fight us if you get it right.”* · [Texto](../../../../text/CinnabarGym.asm#L214)
- Diálogo — *“Think you can do it?”* · [Texto](../../../../text/CinnabarGym.asm#L228)
- Diálogo — *“This one's tricky!”* · [Texto](../../../../text/CinnabarGym.asm#L233)
- Diálogo — *“Pokémon enjoy quizzes too!”* · [Texto](../../../../text/CinnabarGym.asm#L237)
- Diálogo — *“I like it here at QUIZ GYM.”* · [Texto](../../../../text/CinnabarGym.asm#L242)
- Diálogo — *“This is the last question.”* · [Texto](../../../../text/CinnabarGym.asm#L247)
- Antes da batalha — *“I've been to many GYMs, but this is my favorite!”* · [Texto](../../../../text/CinnabarGym.asm#L161)
- Ao terminar a batalha — *“Yowza! Too hot!”* · [Texto](../../../../text/CinnabarGym.asm#L167)
- Após a batalha — *“Us fire Pokémon fans like PONYTA and NINETALES!”* · [Texto](../../../../text/CinnabarGym.asm#L172)
- Rotina — [Interação](../../../../scripts/CinnabarGym.asm#L491).

<a id="cinnabar-gym-cinnabargymsupernerd7"></a>
#### [Super Nerd](../../../../data/maps/objects/CinnabarGym.asm#L9)

- Sprite — [Super Nerd](../../../../data/maps/objects/CinnabarGym.asm#L29).
- Posição — (3, 8).
- Equipe — Growlithe niv. 37, Vulpix niv. 37. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Diálogo — *“This GYM is also known as the QUIZ GYM. You have to take a quiz if you want to see BLAINE. You don't have to fight us if you get it right.”* · [Texto](../../../../text/CinnabarGym.asm#L214)
- Diálogo — *“Think you can do it?”* · [Texto](../../../../text/CinnabarGym.asm#L228)
- Diálogo — *“This one's tricky!”* · [Texto](../../../../text/CinnabarGym.asm#L233)
- Diálogo — *“Pokémon enjoy quizzes too!”* · [Texto](../../../../text/CinnabarGym.asm#L237)
- Diálogo — *“I like it here at QUIZ GYM.”* · [Texto](../../../../text/CinnabarGym.asm#L242)
- Diálogo — *“This is the last question.”* · [Texto](../../../../text/CinnabarGym.asm#L247)
- Antes da batalha — *“Fire is weak against H2O!”* · [Texto](../../../../text/CinnabarGym.asm#L178)
- Ao terminar a batalha — *“Oh! Snuffed out!”* · [Texto](../../../../text/CinnabarGym.asm#L183)
- Após a batalha — *“Water beats fire! But, fire melts ice Pokémon!”* · [Texto](../../../../text/CinnabarGym.asm#L188)
- Rotina — [Interação](../../../../scripts/CinnabarGym.asm#L526).

<a id="cinnabar-gym-cinnabargymgymguidetext"></a>
#### [Guia do ginásio](../../../../data/maps/objects/CinnabarGym.asm#L10)

- Sprite — [Guia do ginásio](../../../../data/maps/objects/CinnabarGym.asm#L30).
- Posição — (16, 13).
- Diálogo — *“Yo! Champ in making! The hot-headed BLAINE is a fire Pokémon pro! Douse his spirits with water! You better take some BURN HEALs!”* · [Texto](../../../../text/CinnabarGym.asm#L194)
- Diálogo — *“&lt;PLAYER&gt;! You beat that fire brand!”* · [Texto](../../../../text/CinnabarGym.asm#L209)
- Rotina — [Interação](../../../../scripts/CinnabarGym.asm#L561).


### Interações ocultas e cenário

#### Estátua do ginásio

- Posição — (17, 13).
- [Declaração](../../../../data/events/hidden_events.asm#L561) · [Rotina](../../../../engine/events/hidden_events/gym_statues.asm#L1).
- Ação — A mensagem muda após obter a insígnia.
- *“Pokémon GYM LEADER: <br>WINNING TRAINERS: &lt;RIVAL&gt;”* · [Texto](../../../../data/text/text_2.asm#L142)
- *“Pokémon GYM LEADER: <br>WINNING TRAINERS: &lt;RIVAL&gt; &lt;PLAYER&gt;”* · [Texto](../../../../data/text/text_2.asm#L154)

#### Pergunta do ginásio

- Posição — (15, 7).
- [Declaração](../../../../data/events/hidden_events.asm#L563) · [Rotina](../../../../engine/events/hidden_events/cinnabar_gym_quiz.asm#L1).
- Ação — Responda ao quiz para avançar.
- *“CATERPIE evolves into BUTTERFREE?”* · [Texto](../../../../data/text/text_2.asm#L377)

#### Pergunta do ginásio

- Posição — (10, 1).
- [Declaração](../../../../data/events/hidden_events.asm#L564) · [Rotina](../../../../engine/events/hidden_events/cinnabar_gym_quiz.asm#L1).
- Ação — Responda ao quiz para avançar.
- *“There are 9 certified Pokémon LEAGUE BADGEs?”* · [Texto](../../../../data/text/text_2.asm#L382)

#### Pergunta do ginásio

- Posição — (9, 7).
- [Declaração](../../../../data/events/hidden_events.asm#L565) · [Rotina](../../../../engine/events/hidden_events/cinnabar_gym_quiz.asm#L1).
- Ação — Responda ao quiz para avançar.
- *“POLIWAG evolves 3 times?”* · [Texto](../../../../data/text/text_2.asm#L388)

#### Pergunta do ginásio

- Posição — (9, 13).
- [Declaração](../../../../data/events/hidden_events.asm#L566) · [Rotina](../../../../engine/events/hidden_events/cinnabar_gym_quiz.asm#L1).
- Ação — Responda ao quiz para avançar.
- *“Are thunder moves effective against ground element- type Pokémon?”* · [Texto](../../../../data/text/text_2.asm#L393)

#### Pergunta do ginásio

- Posição — (1, 13).
- [Declaração](../../../../data/events/hidden_events.asm#L567) · [Rotina](../../../../engine/events/hidden_events/cinnabar_gym_quiz.asm#L1).
- Ação — Responda ao quiz para avançar.
- *“Pokémon of the same kind and level are not identical?”* · [Texto](../../../../data/text/text_2.asm#L400)

#### Pergunta do ginásio

- Posição — (1, 7).
- [Declaração](../../../../data/events/hidden_events.asm#L568) · [Rotina](../../../../engine/events/hidden_events/cinnabar_gym_quiz.asm#L1).
- Ação — Responda ao quiz para avançar.
- *“TM28 contains TOMBSTONER?”* · [Texto](../../../../data/text/text_2.asm#L407)

<a id="cinnabar-lab"></a>
## Cinnabar Lab

Mapa — [Objetos e entradas](../../../../data/maps/objects/CinnabarLab.asm). · [Cabeçalho](../../../../data/maps/headers/CinnabarLab.asm) · [Script do mapa](../../../../scripts/CinnabarLab.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 3.
- (3, 7) → mapa de origem · entrada 3.
- (8, 4) → [Cinnabar Lab Trade Room](cinnabar-island.md#cinnabar-lab-trade-room) · entrada 1.
- (12, 4) → [Cinnabar Lab Metronome Room](cinnabar-island.md#cinnabar-lab-metronome-room) · entrada 1.
- (16, 4) → [Cinnabar Lab Fossil Room](cinnabar-island.md#cinnabar-lab-fossil-room) · entrada 1.

### NPCs e objetos

<a id="cinnabar-lab-cinnabarlabfishinggurutext"></a>
#### [Mestre da pesca](../../../../data/maps/objects/CinnabarLab.asm#L2)

- Sprite — [Mestre da pesca](../../../../data/maps/objects/CinnabarLab.asm#L21).
- Posição — (1, 3).
- Diálogo — *“We study Pokémon extensively here. People often bring us rare Pokémon for examination.”* · [Texto](../../../../text/CinnabarLab.asm#L1)
- Rotina — [Interação](../../../../scripts/CinnabarLab.asm#L13).

### Placas e cenário

<a id="cinnabar-lab-cinnabarlabphototext"></a>
#### [Photo](../../../../data/maps/objects/CinnabarLab.asm#L15)

- Posição — (3, 2).
- Diálogo — *“A photo of the LAB's founder, DR.FUJI!”* · [Texto](../../../../text/CinnabarLab.asm#L10)
- Rotina — [Interação](../../../../scripts/CinnabarLab.asm#L17).

<a id="cinnabar-lab-cinnabarlabmeetingroomsigntext"></a>
#### [Placa — Room](../../../../data/maps/objects/CinnabarLab.asm#L16)

- Posição — (9, 4).
- Diálogo — *“Pokémon LAB Meeting Room”* · [Texto](../../../../text/CinnabarLab.asm#L16)
- Rotina — [Interação](../../../../scripts/CinnabarLab.asm#L21).

<a id="cinnabar-lab-cinnabarlabranddsigntext"></a>
#### [Placa — D](../../../../data/maps/objects/CinnabarLab.asm#L17)

- Posição — (13, 4).
- Diálogo — *“Pokémon LAB R-and-D Room”* · [Texto](../../../../text/CinnabarLab.asm#L21)
- Rotina — [Interação](../../../../scripts/CinnabarLab.asm#L25).

<a id="cinnabar-lab-cinnabarlabtestingroomsigntext"></a>
#### [Placa — Room](../../../../data/maps/objects/CinnabarLab.asm#L18)

- Posição — (17, 4).
- Diálogo — *“Pokémon LAB Testing Room”* · [Texto](../../../../text/CinnabarLab.asm#L26)
- Rotina — [Interação](../../../../scripts/CinnabarLab.asm#L29).

<a id="cinnabar-lab-trade-room"></a>
## Cinnabar Lab Trade Room

Mapa — [Objetos e entradas](../../../../data/maps/objects/CinnabarLabTradeRoom.asm). · [Cabeçalho](../../../../data/maps/headers/CinnabarLabTradeRoom.asm) · [Script do mapa](../../../../scripts/CinnabarLabTradeRoom.asm)

### Acessos

- (2, 7) → [Cinnabar Lab](cinnabar-island.md#cinnabar-lab) · entrada 3.
- (3, 7) → [Cinnabar Lab](cinnabar-island.md#cinnabar-lab) · entrada 3.

### NPCs e objetos

<a id="cinnabar-lab-trade-room-cinnabarlabtraderoomsupernerdtext"></a>
#### [Super Nerd](../../../../data/maps/objects/CinnabarLabTradeRoom.asm#L2)

- Sprite — [Super Nerd](../../../../data/maps/objects/CinnabarLabTradeRoom.asm#L16).
- Posição — (3, 2).
- Diálogo — *“I found this very strange fossil in MT.MOON! I think it's a rare, prehistoric Pokémon!”* · [Texto](../../../../text/CinnabarLabTradeRoom.asm#L1)
- Rotina — [Interação](../../../../scripts/CinnabarLabTradeRoom.asm#L10).

<a id="cinnabar-lab-trade-room-cinnabarlabtraderoomgrampstext"></a>
#### [Senhor idoso](../../../../data/maps/objects/CinnabarLabTradeRoom.asm#L3)

- Sprite — [Senhor idoso](../../../../data/maps/objects/CinnabarLabTradeRoom.asm#L17).
- Posição — (1, 4).
- Recebe do jogador **GOLDUCK** e entrega **RHYDON** (apelido BUFFY). [Diálogos](shared-interactions.md#servico-trocas) · [Dados](../../../../data/events/trades.asm).
- Rotina — [Interação](../../../../scripts/CinnabarLabTradeRoom.asm#L14).

<a id="cinnabar-lab-trade-room-cinnabarlabtraderoombeautytext"></a>
#### [Dama](../../../../data/maps/objects/CinnabarLabTradeRoom.asm#L4)

- Sprite — [Dama](../../../../data/maps/objects/CinnabarLabTradeRoom.asm#L18).
- Posição — (5, 5).
- Recebe do jogador **GROWLITHE** e entrega **DEWGONG** (apelido CEZANNE). [Diálogos](shared-interactions.md#servico-trocas) · [Dados](../../../../data/events/trades.asm).
- Rotina — [Interação](../../../../scripts/CinnabarLabTradeRoom.asm#L20).

<a id="cinnabar-lab-metronome-room"></a>
## Cinnabar Lab Metronome Room

Mapa — [Objetos e entradas](../../../../data/maps/objects/CinnabarLabMetronomeRoom.asm). · [Cabeçalho](../../../../data/maps/headers/CinnabarLabMetronomeRoom.asm) · [Script do mapa](../../../../scripts/CinnabarLabMetronomeRoom.asm)

### Acessos

- (2, 7) → [Cinnabar Lab](cinnabar-island.md#cinnabar-lab) · entrada 4.
- (3, 7) → [Cinnabar Lab](cinnabar-island.md#cinnabar-lab) · entrada 4.

### NPCs e objetos

<a id="cinnabar-lab-metronome-room-cinnabarlabmetronomeroomscientist1text"></a>
#### [Cientista](../../../../data/maps/objects/CinnabarLabMetronomeRoom.asm#L2)

- Sprite — [Cientista](../../../../data/maps/objects/CinnabarLabMetronomeRoom.asm#L18).
- Posição — (7, 2).
- Diálogo — *“Tch-tch-tch! I made a cool TM! It can cause all kinds of fun!”* · [Texto](../../../../text/CinnabarLabMetronomeRoom.asm#L1)
- Ao receber — *“&lt;PLAYER&gt; received [wStringBuffer] !”* · [Texto](../../../../text/CinnabarLabMetronomeRoom.asm#L9)
- Após receber o item — *“Tch-tch-tch! That's the sound of a METRONOME! It tweaks your Pokémon's brain into using moves it doesn't know!”* · [Texto](../../../../text/CinnabarLabMetronomeRoom.asm#L16)
- Sem espaço na mochila — *“Your pack is crammed full!”* · [Texto](../../../../text/CinnabarLabMetronomeRoom.asm#L27)
- Rotina — [Interação](../../../../scripts/CinnabarLabMetronomeRoom.asm#L12).

<a id="cinnabar-lab-metronome-room-cinnabarlabmetronomeroomscientist2text"></a>
#### [Cientista](../../../../data/maps/objects/CinnabarLabMetronomeRoom.asm#L3)

- Sprite — [Cientista](../../../../data/maps/objects/CinnabarLabMetronomeRoom.asm#L19).
- Posição — (2, 3).
- Movimento — Horizontal.
- Diálogo — *“EEVEE can evolve into 1 of 3 kinds of Pokémon.”* · [Texto](../../../../text/CinnabarLabMetronomeRoom.asm#L32)
- Rotina — [Interação](../../../../scripts/CinnabarLabMetronomeRoom.asm#L52).

### Placas e cenário

<a id="cinnabar-lab-metronome-room-cinnabarlabmetronomeroompctext"></a>
#### [Keyboard](../../../../data/maps/objects/CinnabarLabMetronomeRoom.asm#L13)

- Posição — (0, 4).
- Diálogo — *“There's an e-mail message! ... The 3 legendary bird Pokémon are ARTICUNO, ZAPDOS and MOLTRES. Their whereabouts are unknown. We plan to explore the cavern close to CERULEAN. From: Pokémon RESEARCH TEAM ...”* · [Texto](../../../../text/CinnabarLabMetronomeRoom.asm#L38)
- Rotina — [Interação](../../../../scripts/CinnabarLabMetronomeRoom.asm#L56).

#### [Monitor](../../../../data/maps/objects/CinnabarLabMetronomeRoom.asm#L14)

- Posição — (1, 4).
- Diálogo — *“There's an e-mail message! ... The 3 legendary bird Pokémon are ARTICUNO, ZAPDOS and MOLTRES. Their whereabouts are unknown. We plan to explore the cavern close to CERULEAN. From: Pokémon RESEARCH TEAM ...”* · [Texto](../../../../text/CinnabarLabMetronomeRoom.asm#L38)
- Rotina — [Interação](../../../../scripts/CinnabarLabMetronomeRoom.asm#L56).

<a id="cinnabar-lab-metronome-room-cinnabarlabmetronomeroomamberpipetext"></a>
#### [Pipe](../../../../data/maps/objects/CinnabarLabMetronomeRoom.asm#L15)

- Posição — (2, 1).
- Diálogo — *“An amber pipe!”* · [Texto](../../../../text/CinnabarLabMetronomeRoom.asm#L62)
- Rotina — [Interação](../../../../scripts/CinnabarLabMetronomeRoom.asm#L60).

<a id="cinnabar-lab-fossil-room"></a>
## Cinnabar Lab Fossil Room

Mapa — [Objetos e entradas](../../../../data/maps/objects/CinnabarLabFossilRoom.asm). · [Cabeçalho](../../../../data/maps/headers/CinnabarLabFossilRoom.asm) · [Script do mapa](../../../../scripts/CinnabarLabFossilRoom.asm)

### Acessos

- (2, 7) → [Cinnabar Lab](cinnabar-island.md#cinnabar-lab) · entrada 5.
- (3, 7) → [Cinnabar Lab](cinnabar-island.md#cinnabar-lab) · entrada 5.

### NPCs e objetos

<a id="cinnabar-lab-fossil-room-cinnabarlabfossilroomscientist1text"></a>
#### [Cientista](../../../../data/maps/objects/CinnabarLabFossilRoom.asm#L2)

- Sprite — [Cientista](../../../../data/maps/objects/CinnabarLabFossilRoom.asm#L15).
- Posição — (5, 2).
- Movimento — Horizontal.
- Diálogo — *“Hiya! I am important doctor! I study here rare Pokémon fossils! You! Have you a fossil for me?”* · [Texto](../../../../text/CinnabarLabFossilRoom.asm#L1)
- Diálogo — *“No! Is too bad!”* · [Texto](../../../../text/CinnabarLabFossilRoom.asm#L14)
- Diálogo — *“I take a little time! You go for walk a little while!”* · [Texto](../../../../text/CinnabarLabFossilRoom.asm#L18)
- Diálogo — *“Where were you? Your fossil is back to life! It was [wStringBuffer] like I think!”* · [Texto](../../../../text/CinnabarLabFossilRoom.asm#L26)
- Rotina — [Interação](../../../../scripts/CinnabarLabFossilRoom.asm#L59).

<a id="cinnabar-lab-fossil-room-cinnabarlabfossilroomscientist2text"></a>
#### [Cientista](../../../../data/maps/objects/CinnabarLabFossilRoom.asm#L3)

- Sprite — [Cientista](../../../../data/maps/objects/CinnabarLabFossilRoom.asm#L16).
- Posição — (7, 6).
- Recebe do jogador **KANGASKHAN** e entrega **MUK** (apelido STICKY). [Diálogos](shared-interactions.md#servico-trocas) · [Dados](../../../../data/events/trades.asm).
- Rotina — [Interação](../../../../scripts/CinnabarLabFossilRoom.asm#L111).


### Interações ocultas e cenário

#### Computador do Centro Pokémon

- Posição — (0, 4), (2, 4).
- [Declaração](../../../../data/events/hidden_events.asm#L572) · [Rotina](../../../../engine/events/hidden_events/pokecenter_pc.asm#L1).
- Ação — Abre o menu do computador.

<a id="cinnabar-pokecenter"></a>
## Cinnabar Pokecenter

Mapa — [Objetos e entradas](../../../../data/maps/objects/CinnabarPokecenter.asm). · [Cabeçalho](../../../../data/maps/headers/CinnabarPokecenter.asm) · [Script do mapa](../../../../scripts/CinnabarPokecenter.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 4.
- (4, 7) → mapa de origem · entrada 4.

### NPCs e objetos

<a id="cinnabar-pokecenter-cinnabarpokecenternursetext"></a>
#### [Enfermeira](../../../../data/maps/objects/CinnabarPokecenter.asm#L2)

- Sprite — [Enfermeira](../../../../data/maps/objects/CinnabarPokecenter.asm#L18).
- Posição — (3, 1).
- Rotina — [Interação](../../../../scripts/CinnabarPokecenter.asm#L13).

<a id="cinnabar-pokecenter-cinnabarpokecentercooltrainerftext"></a>
#### [Treinadora](../../../../data/maps/objects/CinnabarPokecenter.asm#L3)

- Sprite — [Treinadora](../../../../data/maps/objects/CinnabarPokecenter.asm#L19).
- Posição — (9, 4).
- Movimento — Livre.
- Diálogo — *“You can cancel evolution. When a Pokémon is evolving, you can stop it and leave it the way it is.”* · [Texto](../../../../text/CinnabarPokecenter.asm#L1)
- Rotina — [Interação](../../../../scripts/CinnabarPokecenter.asm#L16).

<a id="cinnabar-pokecenter-cinnabarpokecentergentlemantext"></a>
#### [Cavalheiro](../../../../data/maps/objects/CinnabarPokecenter.asm#L4)

- Sprite — [Cavalheiro](../../../../data/maps/objects/CinnabarPokecenter.asm#L20).
- Posição — (2, 6).
- Diálogo — *“Do you have any friends? Pokémon you get in trades grow very quickly. I think it's worth a try!”* · [Texto](../../../../text/CinnabarPokecenter.asm#L11)
- Rotina — [Interação](../../../../scripts/CinnabarPokecenter.asm#L20).

<a id="cinnabar-pokecenter-cinnabarpokecenterlinkreceptionisttext"></a>
#### [Recepcionista de conexão](../../../../data/maps/objects/CinnabarPokecenter.asm#L5)

- Sprite — [Recepcionista de conexão](../../../../data/maps/objects/CinnabarPokecenter.asm#L21).
- Posição — (11, 2).
- Rotina — [Interação](../../../../scripts/CinnabarPokecenter.asm#L24).

<a id="cinnabar-pokecenter-cinnabarpokecenterchanseytext"></a>
#### [Chansey](../../../../data/maps/objects/CinnabarPokecenter.asm#L6)

- Sprite — [Chansey](../../../../data/maps/objects/CinnabarPokecenter.asm#L22).
- Posição — (4, 1).
- Rotina — [Interação](../../../../scripts/CinnabarPokecenter.asm#L27).


### Interações ocultas e cenário

#### Pessoa no banco

- Posição — (0, 4).
- [Declaração](../../../../data/events/hidden_events.asm#L577) · [Rotina](../../../../engine/events/hidden_events/bench_guys.asm#L1).
- Ação — Fala ao interagir pelo lado indicado.
- *“Pokémon can still learn techniques after canceling evolution.<br>Evolution can wait until new moves have been learned.”* · [Texto](../../../../data/text/text_2.asm#L261)

#### Computador do Centro Pokémon

- Posição — (13, 3).
- [Declaração](../../../../data/events/hidden_events.asm#L578) · [Rotina](../../../../engine/events/hidden_events/pokecenter_pc.asm#L1).
- Ação — Abre o menu do computador.

<a id="cinnabar-mart"></a>
## Cinnabar Mart

Mapa — [Objetos e entradas](../../../../data/maps/objects/CinnabarMart.asm). · [Cabeçalho](../../../../data/maps/headers/CinnabarMart.asm) · [Script do mapa](../../../../scripts/CinnabarMart.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 5.
- (4, 7) → mapa de origem · entrada 5.

### NPCs e objetos

#### [Atendente](../../../../data/maps/objects/CinnabarMart.asm#L2)

- Sprite — [Atendente](../../../../data/maps/objects/CinnabarMart.asm#L16).
- Posição — (0, 5).
- Interação — [CinnabarMartClerkText](shared-interactions.md#compartilhada-cinnabarmartclerktext)..

<a id="cinnabar-mart-cinnabarmartsilphworkerftext"></a>
#### [Funcionária da Silph](../../../../data/maps/objects/CinnabarMart.asm#L3)

- Sprite — [Funcionária da Silph](../../../../data/maps/objects/CinnabarMart.asm#L17).
- Posição — (6, 2).
- Diálogo — *“Don't they have X ATTACK? It's good for battles!”* · [Texto](../../../../text/CinnabarMart.asm#L1)
- Rotina — [Interação](../../../../scripts/CinnabarMart.asm#L10).

<a id="cinnabar-mart-cinnabarmartscientisttext"></a>
#### [Cientista](../../../../data/maps/objects/CinnabarMart.asm#L4)

- Sprite — [Cientista](../../../../data/maps/objects/CinnabarMart.asm#L18).
- Posição — (3, 4).
- Diálogo — *“It never hurts to have extra items!”* · [Texto](../../../../text/CinnabarMart.asm#L7)
- Rotina — [Interação](../../../../scripts/CinnabarMart.asm#L14).

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Responsabilidade e consequência.
**Eventos de referência** — Yellow: laboratório, ginásio e Mansion. Hack: três estados da Mansion, chave, Mewtwo e ruínas.
**Referências narrativas** — [09-cinnabar](../acts/09-cinnabar.md).
**Conhecimento local** — Pesquisadores conhecem seus próprios testes; moradores veem efeitos externos.
**Continuidade** — A pesquisa retoma os fósseis e prepara o confronto final em Viridian.

- [Garota](../../../../data/maps/objects/CinnabarIsland.asm#L23) · Interação existente · [Texto](../../../../text/CinnabarIsland.asm#L6) · [Rotina](../../../../scripts/CinnabarIsland.asm#L69). “O laboratório consegue restaurar Pokémon de fósseis. Na Mansion, tentaram ir além disso.”

- [Apostador](../../../../data/maps/objects/CinnabarIsland.asm#L24) · Interação existente · [Texto](../../../../text/CinnabarIsland.asm#L13) · [Rotina](../../../../scripts/CinnabarIsland.asm#L73). “Algumas noites as janelas da Mansion brilhavam depois que a energia caía.”

**Exibição** — As janelas iluminadas pertencem ao período de pesquisa. Após a destruição, usar relato das ruínas. Os estados da Mansion exigem implementação.

### Variantes por progresso

- **Após a destruição da Mansion** · [Garota](../../../../data/maps/objects/CinnabarIsland.asm#L23) — “As janelas apagaram de vez. Agora só se vê a estrutura que ficou de pé.”

Propostas de exibição. As variantes locais usam a interação vinculada; as cenas planejadas dependem dos eventos da hack. Confirmar a presença antes de implementar.

### Expansão de diálogos

Condições narrativas — As referências aos testes ativos pertencem aos estados 1 e 2 da Mansion. No estado 3, usar as variantes de ruínas. Preservar as mensagens de serviço e as condições da pesquisa de fósseis.

Propostas adicionais para objetos existentes. Preservar as ações, condições e informações funcionais da rotina original. O trecho proposto substitui a fala de ambientação ou pode ser inserido no ponto indicado após a preservação das mensagens obrigatórias.

- [Super Nerd](../../../../data/maps/objects/CinnabarGym.asm#L23) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/CinnabarGym.asm#L82) · [Rotina](../../../../scripts/CinnabarGym.asm#L323). “O calor do ginásio muda perto das fontes. Blaine diz que observar a chama ajuda a entender seu parceiro.”
  - Original catalogado — `Fire, or to be more precise, combustion... Blah, blah, blah, blah...`.
  - Exibição — Interação existente em CinnabarGym. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cientista](../../../../data/maps/objects/CinnabarLabMetronomeRoom.asm#L18) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CinnabarLabMetronomeRoom.asm#L1) · [Rotina](../../../../scripts/CinnabarLabMetronomeRoom.asm#L12). “Este TM produz efeitos inesperados. Anoto cada resultado para descobrir até onde a técnica pode variar.”
  - Original catalogado — `Tch-tch-tch! I made a cool TM! It can cause all kinds of fun!`.
  - Exibição — Interação existente em CinnabarLabMetronomeRoom. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Funcionária da Silph](../../../../data/maps/objects/CinnabarMart.asm#L17) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CinnabarMart.asm#L1) · [Rotina](../../../../scripts/CinnabarMart.asm#L10). “Trouxe X Attack para o treino. Uso só quando quero aumentar o ataque durante a batalha.”
  - Original catalogado — `Don't they have X ATTACK? It's good for battles!`.
  - Exibição — Interação existente em CinnabarMart. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Treinadora](../../../../data/maps/objects/CinnabarPokecenter.asm#L19) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CinnabarPokecenter.asm#L1) · [Rotina](../../../../scripts/CinnabarPokecenter.asm#L16). “É possível interromper a evolução. Às vezes prefiro esperar até o parceiro aprender a técnica que precisa.”
  - Original catalogado — `You can cancel evolution. When a Pokémon is evolving, you can stop it and leave it the way it is.`.
  - Exibição — Interação existente em CinnabarPokecenter. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Mestre da pesca](../../../../data/maps/objects/CinnabarLab.asm#L21) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CinnabarLab.asm#L1) · [Rotina](../../../../scripts/CinnabarLab.asm#L13). “Aqui estudamos Pokémon trazidos por treinadores. Alguns chegam com marcas que nunca vimos nos livros.”
  - Original catalogado — `We study Pokémon extensively here. People often bring us rare Pokémon for examination.`.
  - Exibição — Interação existente em CinnabarLab. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cientista](../../../../data/maps/objects/CinnabarLabFossilRoom.asm#L15) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CinnabarLabFossilRoom.asm#L1) · [Rotina](../../../../scripts/CinnabarLabFossilRoom.asm#L59). “Posso examinar seu fóssil. A restauração começa com o material que ainda resta na pedra.”
  - Original catalogado — `Hiya! I am important doctor! I study here rare Pokémon fossils! You! Have you a fossil for me?`.
  - Exibição — Interação existente em CinnabarLabFossilRoom. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Super Nerd](../../../../data/maps/objects/CinnabarLabTradeRoom.asm#L16) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CinnabarLabTradeRoom.asm#L1) · [Rotina](../../../../scripts/CinnabarLabTradeRoom.asm#L10). “Achei este fóssil em Mt. Moon. Trouxe comigo porque a forma parecia diferente das amostras do museu.”
  - Original catalogado — `I found this very strange fossil in MT.MOON! I think it's a rare, prehistoric Pokémon!`.
  - Exibição — Interação existente em CinnabarLabTradeRoom. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Super Nerd](../../../../data/maps/objects/CinnabarGym.asm#L24) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/CinnabarGym.asm#L102) · [Rotina](../../../../scripts/CinnabarGym.asm#L351). “O ginásio de Blaine tem perguntas entre os desafios. Responder certo poupa uma batalha.”
  - Original catalogado — `I can't help stealing other people's Pokémon!`.
  - Exibição — Interação existente em CinnabarGym. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cientista](../../../../data/maps/objects/CinnabarLabMetronomeRoom.asm#L19) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CinnabarLabMetronomeRoom.asm#L32) · [Rotina](../../../../scripts/CinnabarLabMetronomeRoom.asm#L52). “Eevee reage a diferentes pedras de evolução. No laboratório, cada resultado ocupa uma página separada.”
  - Original catalogado — `EEVEE can evolve into 1 of 3 kinds of Pokémon.`.
  - Exibição — Interação existente em CinnabarLabMetronomeRoom. Manter as condições originais; conferir o ponto de inserção na rotina.
