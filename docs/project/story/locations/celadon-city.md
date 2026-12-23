# Celadon City

## Descrição

Cidade comercial com loja de departamentos, ginásio, Game Corner e Celadon Mansion.

## Construções

9 destinos em prédios com entrada; alguns compartilham o complexo do Game Corner. A contagem considera destinos com entrada no mapa; fachadas decorativas podem existir sem interior acessível. Consulte os acessos abaixo para as coordenadas.


## Atos relacionados

- [Ato 07-celadon](../acts/07-celadon.md)

<a id="celadon-city"></a>
## Celadon City

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeladonCity.asm). · [Cabeçalho](../../../../data/maps/headers/CeladonCity.asm) · [Script do mapa](../../../../scripts/CeladonCity.asm)

### Acessos

- Oeste — [Route 16](routes/route-16.md#route-16).
- Leste — [Route 7](routes/route-07.md#route-7).
- (8, 13) → [Celadon Mart 1F](celadon-city.md#celadon-mart-1f) · entrada 1.
- (10, 13) → [Celadon Mart 1F](celadon-city.md#celadon-mart-1f) · entrada 3.
- (24, 9) → [Celadon Mansion 1F](celadon-mansion.md#celadon-mansion-1f) · entrada 1.
- (24, 3) → [Celadon Mansion 1F](celadon-mansion.md#celadon-mansion-1f) · entrada 3.
- (25, 3) → [Celadon Mansion 1F](celadon-mansion.md#celadon-mansion-1f) · entrada 3.
- (41, 9) → [Celadon Pokecenter](celadon-city.md#celadon-pokecenter) · entrada 1.
- (12, 27) → [Celadon Gym](celadon-city.md#celadon-gym) · entrada 1.
- (28, 19) → [Game Co.rner](celadon-city.md#game-corner) · entrada 1.
- (39, 19) → [Celadon Mart 5F](celadon-city.md#celadon-mart-5f) · entrada 1. **inacessível no código**.
- (33, 19) → [Game Co.rner Prize Room](celadon-city.md#game-corner-prize-room) · entrada 1.
- (31, 27) → [Celadon Diner](celadon-city.md#celadon-diner) · entrada 1.
- (35, 27) → [Celadon Chief House](celadon-city.md#celadon-chief-house) · entrada 1.
- (43, 27) → [Celadon Hotel](celadon-city.md#celadon-hotel) · entrada 1.

### NPCs e objetos

<a id="celadon-city-celadoncitylittlegirltext"></a>
#### [Menina](../../../../data/maps/objects/CeladonCity.asm#L2)

- Sprite — [Menina](../../../../data/maps/objects/CeladonCity.asm#L43).
- Posição — (8, 17).
- Movimento — Livre.
- Diálogo — *“I got my KOFFING from my friend! We get along now, because I was very nice to it!”* · [Texto](../../../../text/CeladonCity.asm#L1)
- Rotina — [Interação](../../../../scripts/CeladonCity.asm#L39).

<a id="celadon-city-celadoncitygramps1text"></a>
#### [Senhor idoso](../../../../data/maps/objects/CeladonCity.asm#L3)

- Sprite — [Senhor idoso](../../../../data/maps/objects/CeladonCity.asm#L44).
- Posição — (11, 28).
- Diálogo — *“Heheh! This GYM is great! It's full of women!”* · [Texto](../../../../text/CeladonCity.asm#L10)
- Rotina — [Interação](../../../../scripts/CeladonCity.asm#L43).

<a id="celadon-city-celadoncitygirltext"></a>
#### [Garota](../../../../data/maps/objects/CeladonCity.asm#L4)

- Sprite — [Garota](../../../../data/maps/objects/CeladonCity.asm#L45).
- Posição — (14, 19).
- Movimento — Vertical.
- Diálogo — *“The GAME CORNER is bad for our city's image!”* · [Texto](../../../../text/CeladonCity.asm#L16)
- Rotina — [Interação](../../../../scripts/CeladonCity.asm#L47).

<a id="celadon-city-celadoncitygramps2text"></a>
#### [Senhor idoso](../../../../data/maps/objects/CeladonCity.asm#L5)

- Sprite — [Senhor idoso](../../../../data/maps/objects/CeladonCity.asm#L46).
- Posição — (25, 22).
- Diálogo — *“Moan! I blew it all at the slots! I knew I should have cashed in my coins for prizes!”* · [Texto](../../../../text/CeladonCity.asm#L22)
- Rotina — [Interação](../../../../scripts/CeladonCity.asm#L51).

<a id="celadon-city-celadoncitygramps3text"></a>
#### [Senhor idoso](../../../../data/maps/objects/CeladonCity.asm#L6)

- Sprite — [Senhor idoso](../../../../data/maps/objects/CeladonCity.asm#L47).
- Posição — (22, 16).
- Diálogo — *“Hello, there! I've seen you, but I never had a chance to talk! Here's a gift for dropping by!”* · [Texto](../../../../text/CeladonCity.asm#L31)
- Ao receber — *“&lt;PLAYER&gt; received [wStringBuffer] !”* · [Texto](../../../../text/CeladonCity.asm#L42)
- Após receber o item — *“TM41 teaches SOFTBOILED! Only one Pokémon can use it! That Pokémon is CHANSEY!”* · [Texto](../../../../text/CeladonCity.asm#L49)
- Sem espaço na mochila — *“Oh, your pack is full of items!”* · [Texto](../../../../text/CeladonCity.asm#L60)
- Rotina — [Interação](../../../../scripts/CeladonCity.asm#L55).

<a id="celadon-city-celadoncityfishertext"></a>
#### [Pescador](../../../../data/maps/objects/CeladonCity.asm#L7)

- Sprite — [Pescador](../../../../data/maps/objects/CeladonCity.asm#L48).
- Posição — (32, 12).
- Diálogo — *“This is my trusted pal, POLIWRATH! It evolved from POLIWHIRL when I used WATER STONE!”* · [Texto](../../../../text/CeladonCity.asm#L65)
- Rotina — [Interação](../../../../scripts/CeladonCity.asm#L95).

<a id="celadon-city-celadoncitypoliwrathtext"></a>
#### [Pokémon](../../../../data/maps/objects/CeladonCity.asm#L8)

- Sprite — [Pokémon](../../../../data/maps/objects/CeladonCity.asm#L49).
- Posição — (30, 12).
- Diálogo — *“POLIWRATH: Ribi ribit!”* · [Texto](../../../../text/CeladonCity.asm#L74)
- Rotina — [Interação](../../../../scripts/CeladonCity.asm#L99).

<a id="celadon-city-celadoncityrocket1text"></a>
#### [Membro da Rocket](../../../../data/maps/objects/CeladonCity.asm#L9)

- Sprite — [Membro da Rocket](../../../../data/maps/objects/CeladonCity.asm#L50).
- Posição — (32, 29).
- Movimento — Horizontal.
- Diálogo — *“What are you staring at?”* · [Texto](../../../../text/CeladonCity.asm#L79)
- Rotina — [Interação](../../../../scripts/CeladonCity.asm#L106).

<a id="celadon-city-celadoncityrocket2text"></a>
#### [Membro da Rocket](../../../../data/maps/objects/CeladonCity.asm#L10)

- Sprite — [Membro da Rocket](../../../../data/maps/objects/CeladonCity.asm#L51).
- Posição — (42, 14).
- Movimento — Horizontal.
- Diálogo — *“Keep out of TEAM ROCKET's way!”* · [Texto](../../../../text/CeladonCity.asm#L84)
- Rotina — [Interação](../../../../scripts/CeladonCity.asm#L110).

<a id="celadon-city-celadoncitytradenpctext"></a>
#### [NPC de troca](../../../../data/maps/objects/CeladonCity.asm#L11)

- Sprite — [Montanhista](../../../../data/maps/objects/CeladonCity.asm#L53).
- Posição — (19, 23).
- Recebe do jogador **KADABRA** e entrega **MACHOKE** (apelido ATLAS). [Diálogos](shared-interactions.md#servico-trocas) · [Dados](../../../../data/events/trades.asm).
- Rotina — [Interação](../../../../scripts/CeladonCity.asm#L147).

### Placas e cenário

<a id="celadon-city-celadoncitytrainertips1text"></a>
#### [Tips1](../../../../data/maps/objects/CeladonCity.asm#L32)

- Posição — (27, 15).
- Diálogo — *“TRAINER TIPS X ACCURACY boosts the accuracy of techniques! DIRE HIT jacks up the likelihood of critical hits! Get your items at CELADON DEPT. STORE!”* · [Texto](../../../../text/CeladonCity.asm#L140)
- Rotina — [Interação](../../../../scripts/CeladonCity.asm#L114).

<a id="celadon-city-celadoncitysigntext"></a>
#### [Placa](../../../../data/maps/objects/CeladonCity.asm#L33)

- Posição — (19, 15).
- Diálogo — *“CELADON CITY The City of Rainbow Dreams”* · [Texto](../../../../text/CeladonCity.asm#L89)
- Rotina — [Interação](../../../../scripts/CeladonCity.asm#L119).

#### [Placa — Pokecenter](../../../../data/maps/objects/CeladonCity.asm#L34)

- Posição — (42, 9).
- Interação — [PokeCenterSignText](shared-interactions.md#compartilhada-pokecentersigntext).

<a id="celadon-city-celadoncitygymsigntext"></a>
#### [Placa — Gym](../../../../data/maps/objects/CeladonCity.asm#L35)

- Posição — (13, 29).
- Diálogo — *“CELADON CITY Pokémon GYM LEADER: ERIKA The Nature-Loving Princess!”* · [Texto](../../../../text/CeladonCity.asm#L95)
- Rotina — [Interação](../../../../scripts/CeladonCity.asm#L123).

<a id="celadon-city-celadoncitymansionsigntext"></a>
#### [Placa — Mansion](../../../../data/maps/objects/CeladonCity.asm#L36)

- Posição — (21, 9).
- Diálogo — *“CELADON MANSION”* · [Texto](../../../../text/CeladonCity.asm#L104)
- Rotina — [Interação](../../../../scripts/CeladonCity.asm#L127).

<a id="celadon-city-celadoncitydeptstoresigntext"></a>
#### [Placa — Deptstore](../../../../data/maps/objects/CeladonCity.asm#L37)

- Posição — (12, 13).
- Diálogo — *“Find what you need at CELADON DEPT. STORE!”* · [Texto](../../../../text/CeladonCity.asm#L108)
- Rotina — [Interação](../../../../scripts/CeladonCity.asm#L131).

<a id="celadon-city-celadoncitytrainertips2text"></a>
#### [Tips2](../../../../data/maps/objects/CeladonCity.asm#L38)

- Posição — (39, 21).
- Diálogo — *“TRAINER TIPS GUARD SPEC. protects Pokémon against SPECIAL attacks such as fire and water! Get your items at CELADON DEPT. STORE!”* · [Texto](../../../../text/CeladonCity.asm#L114)
- Rotina — [Interação](../../../../scripts/CeladonCity.asm#L135).

<a id="celadon-city-celadoncityprizeexchangesigntext"></a>
#### [Placa — Prizeexchange](../../../../data/maps/objects/CeladonCity.asm#L39)

- Posição — (33, 21).
- Diálogo — *“Coins exchanged for prizes! PRIZE EXCHANGE”* · [Texto](../../../../text/CeladonCity.asm#L128)
- Rotina — [Interação](../../../../scripts/CeladonCity.asm#L139).

<a id="celadon-city-celadoncitygamecornersigntext"></a>
#### [Placa — Gamecorner](../../../../data/maps/objects/CeladonCity.asm#L40)

- Posição — (27, 21).
- Diálogo — *“ROCKET GAME CORNER The playground for grownups!”* · [Texto](../../../../text/CeladonCity.asm#L134)
- Rotina — [Interação](../../../../scripts/CeladonCity.asm#L143).


### Interações ocultas e cenário

#### Item oculto — Pp Up

- Posição — (48, 15).
- [Declaração](../../../../data/events/hidden_events.asm#L462).
- Ação — Pode ser recolhido ao interagir com o cenário.

### Encontros selvagens

#### Super Rod
Distribuição após a fisgada.
[Tabela](../../../../data/wild/super_rod.asm) · [Seleção](../../../../engine/items/super_rod.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Goldeen | 5, 10, 15, 20 | 256/256 (100,00%) |

<a id="celadon-mart-1f"></a>
## Celadon Mart 1F

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeladonMart1F.asm). · [Cabeçalho](../../../../data/maps/headers/CeladonMart1F.asm) · [Script do mapa](../../../../scripts/CeladonMart1F.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 1.
- (3, 7) → mapa de origem · entrada 1.
- (16, 7) → mapa de origem · entrada 2.
- (17, 7) → mapa de origem · entrada 2.
- (12, 1) → [Celadon Mart 2F](celadon-city.md#celadon-mart-2f) · entrada 1.
- (1, 1) → [Celadon Mart Elevator](celadon-city.md#celadon-mart-elevator) · entrada 1.

### NPCs e objetos

<a id="celadon-mart-1f-celadonmart1freceptionisttext"></a>
#### [Recepcionista de conexão](../../../../data/maps/objects/CeladonMart1F.asm#L2)

- Sprite — [Recepcionista de conexão](../../../../data/maps/objects/CeladonMart1F.asm#L20).
- Posição — (8, 3).
- Diálogo — *“Hello! Welcome to CELADON DEPT. STORE. The board on the right describes the store layout.”* · [Texto](../../../../text/CeladonMart1F.asm#L1)
- Rotina — [Interação](../../../../scripts/CeladonMart1F.asm#L11).

### Placas e cenário

<a id="celadon-mart-1f-celadonmart1fdirectorysigntext"></a>
#### [Placa — Directory](../../../../data/maps/objects/CeladonMart1F.asm#L16)

- Posição — (11, 4).
- Diálogo — *“1F: SERVICE COUNTER 2F: TRAINER'S MARKET 3F: TV GAME SHOP 4F: WISEMAN GIFTS 5F: DRUG STORE ROOFTOP SQUARE: VENDING MACHINES”* · [Texto](../../../../text/CeladonMart1F.asm#L11)
- Rotina — [Interação](../../../../scripts/CeladonMart1F.asm#L15).

<a id="celadon-mart-1f-celadonmart1fcurrentfloorsigntext"></a>
#### [Placa — Floor](../../../../data/maps/objects/CeladonMart1F.asm#L17)

- Posição — (14, 1).
- Diálogo — *“1F: SERVICE COUNTER”* · [Texto](../../../../text/CeladonMart1F.asm#L28)
- Rotina — [Interação](../../../../scripts/CeladonMart1F.asm#L19).

<a id="celadon-mart-2f"></a>
## Celadon Mart 2F

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeladonMart2F.asm). · [Cabeçalho](../../../../data/maps/headers/CeladonMart2F.asm) · [Script do mapa](../../../../scripts/CeladonMart2F.asm)

### Acessos

- (12, 1) → [Celadon Mart 1F](celadon-city.md#celadon-mart-1f) · entrada 5.
- (16, 1) → [Celadon Mart 3F](celadon-city.md#celadon-mart-3f) · entrada 2.
- (1, 1) → [Celadon Mart Elevator](celadon-city.md#celadon-mart-elevator) · entrada 1.

### NPCs e objetos

#### [Atendente](../../../../data/maps/objects/CeladonMart2F.asm#L2)

- Sprite — [Atendente](../../../../data/maps/objects/CeladonMart2F.asm#L19).
- Posição — (5, 3).
- Interação — [CeladonMart2FClerk1Text](shared-interactions.md#compartilhada-celadonmart2fclerk1text)..

#### [Atendente](../../../../data/maps/objects/CeladonMart2F.asm#L3)

- Sprite — [Atendente](../../../../data/maps/objects/CeladonMart2F.asm#L20).
- Posição — (6, 3).
- Interação — [CeladonMart2FClerk2Text](shared-interactions.md#compartilhada-celadonmart2fclerk2text)..

<a id="celadon-mart-2f-celadonmart2fmiddleagedmantext"></a>
#### [Homem de meia-idade](../../../../data/maps/objects/CeladonMart2F.asm#L4)

- Sprite — [Homem de meia-idade](../../../../data/maps/objects/CeladonMart2F.asm#L21).
- Posição — (19, 5).
- Diálogo — *“SUPER REPEL keeps weak Pokémon at bay... Hmm, it's a more powerful REPEL!”* · [Texto](../../../../text/CeladonMart2F.asm#L1)
- Rotina — [Interação](../../../../scripts/CeladonMart2F.asm#L12).

<a id="celadon-mart-2f-celadonmart2fgirltext"></a>
#### [Garota](../../../../data/maps/objects/CeladonMart2F.asm#L5)

- Sprite — [Garota](../../../../data/maps/objects/CeladonMart2F.asm#L22).
- Posição — (14, 4).
- Movimento — Vertical.
- Diálogo — *“For long outings, you should buy REVIVE.”* · [Texto](../../../../text/CeladonMart2F.asm#L10)
- Rotina — [Interação](../../../../scripts/CeladonMart2F.asm#L16).

### Placas e cenário

<a id="celadon-mart-2f-celadonmart2fcurrentfloorsigntext"></a>
#### [Placa — Floor](../../../../data/maps/objects/CeladonMart2F.asm#L16)

- Posição — (14, 1).
- Diálogo — *“Top Grade Items for Trainers! 2F: TRAINER'S MARKET”* · [Texto](../../../../text/CeladonMart2F.asm#L16)
- Rotina — [Interação](../../../../scripts/CeladonMart2F.asm#L20).

<a id="celadon-mart-3f"></a>
## Celadon Mart 3F

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeladonMart3F.asm). · [Cabeçalho](../../../../data/maps/headers/CeladonMart3F.asm) · [Script do mapa](../../../../scripts/CeladonMart3F.asm)

### Acessos

- (12, 1) → [Celadon Mart 4F](celadon-city.md#celadon-mart-4f) · entrada 1.
- (16, 1) → [Celadon Mart 2F](celadon-city.md#celadon-mart-2f) · entrada 2.
- (1, 1) → [Celadon Mart Elevator](celadon-city.md#celadon-mart-elevator) · entrada 1.

### NPCs e objetos

<a id="celadon-mart-3f-celadonmart3fclerktext"></a>
#### [Atendente](../../../../data/maps/objects/CeladonMart3F.asm#L2)

- Sprite — [Atendente](../../../../data/maps/objects/CeladonMart3F.asm#L31).
- Posição — (16, 5).
- Diálogo — *“Oh, hi! I finally finished Pokémon! Not done yet? This might be useful!”* · [Texto](../../../../text/CeladonMart3F.asm#L73)
- Ao receber — *“&lt;PLAYER&gt; received [wStringBuffer] !”* · [Texto](../../../../text/CeladonMart3F.asm#L82)
- Após receber o item — *“TM18 is COUNTER! Not like the one I'm leaning on, mind you!”* · [Texto](../../../../text/CeladonMart3F.asm#L89)
- Sem espaço na mochila — *“Your pack is full of items!”* · [Texto](../../../../text/CeladonMart3F.asm#L96)
- Rotina — [Interação](../../../../scripts/CeladonMart3F.asm#L24).

<a id="celadon-mart-3f-celadonmart3fgameboykid1text"></a>
#### [Gameboy Kid](../../../../data/maps/objects/CeladonMart3F.asm#L3)

- Sprite — [Gameboy Kid](../../../../data/maps/objects/CeladonMart3F.asm#L32).
- Posição — (11, 6).
- Diálogo — *“Captured Pokémon are registered with an ID No. and OT, the name of the Original Trainer that caught it!”* · [Texto](../../../../text/CeladonMart3F.asm#L1)
- Rotina — [Interação](../../../../scripts/CeladonMart3F.asm#L29).

<a id="celadon-mart-3f-celadonmart3fgameboykid2text"></a>
#### [Gameboy Kid](../../../../data/maps/objects/CeladonMart3F.asm#L4)

- Sprite — [Gameboy Kid](../../../../data/maps/objects/CeladonMart3F.asm#L33).
- Posição — (7, 2).
- Diálogo — *“All right! My buddy's going to trade me his KANGASKHAN for my GRAVELER!”* · [Texto](../../../../text/CeladonMart3F.asm#L11)
- Rotina — [Interação](../../../../scripts/CeladonMart3F.asm#L33).

<a id="celadon-mart-3f-celadonmart3fgameboykid3text"></a>
#### [Gameboy Kid](../../../../data/maps/objects/CeladonMart3F.asm#L5)

- Sprite — [Gameboy Kid](../../../../data/maps/objects/CeladonMart3F.asm#L34).
- Posição — (8, 2).
- Diálogo — *“Come on GRAVELER! I love GRAVELER! I collect them! Huh? GRAVELER turned into a different Pokémon!”* · [Texto](../../../../text/CeladonMart3F.asm#L20)
- Rotina — [Interação](../../../../scripts/CeladonMart3F.asm#L37).

<a id="celadon-mart-3f-celadonmart3flittleboytext"></a>
#### [Menino](../../../../data/maps/objects/CeladonMart3F.asm#L6)

- Sprite — [Menino](../../../../data/maps/objects/CeladonMart3F.asm#L35).
- Posição — (2, 5).
- Diálogo — *“You can identify Pokémon you got in trades by their ID Numbers!”* · [Texto](../../../../text/CeladonMart3F.asm#L33)
- Rotina — [Interação](../../../../scripts/CeladonMart3F.asm#L41).

### Placas e cenário

<a id="celadon-mart-3f-celadonmart3fsnestext"></a>
#### [Snes1](../../../../data/maps/objects/CeladonMart3F.asm#L17)

- Posição — (2, 4).
- Diálogo — *“It's an SNES!”* · [Texto](../../../../text/CeladonMart3F.asm#L40)
- Rotina — [Interação](../../../../scripts/CeladonMart3F.asm#L45).

<a id="celadon-mart-3f-celadonmart3frpgtext"></a>
#### [Rpg](../../../../data/maps/objects/CeladonMart3F.asm#L18)

- Posição — (3, 4).
- Diálogo — *“An RPG! There's no time for that!”* · [Texto](../../../../text/CeladonMart3F.asm#L44)
- Rotina — [Interação](../../../../scripts/CeladonMart3F.asm#L49).

#### [Snes2](../../../../data/maps/objects/CeladonMart3F.asm#L19)

- Posição — (5, 4).
- Diálogo — *“It's an SNES!”* · [Texto](../../../../text/CeladonMart3F.asm#L40)
- Rotina — [Interação](../../../../scripts/CeladonMart3F.asm#L45).

<a id="celadon-mart-3f-celadonmart3fsportsgametext"></a>
#### [Game](../../../../data/maps/objects/CeladonMart3F.asm#L20)

- Posição — (6, 4).
- Diálogo — *“A sports game! Dad'll like that!”* · [Texto](../../../../text/CeladonMart3F.asm#L49)
- Rotina — [Interação](../../../../scripts/CeladonMart3F.asm#L53).

#### [Snes3](../../../../data/maps/objects/CeladonMart3F.asm#L21)

- Posição — (2, 6).
- Diálogo — *“It's an SNES!”* · [Texto](../../../../text/CeladonMart3F.asm#L40)
- Rotina — [Interação](../../../../scripts/CeladonMart3F.asm#L45).

<a id="celadon-mart-3f-celadonmart3fpuzzlegametext"></a>
#### [Game](../../../../data/maps/objects/CeladonMart3F.asm#L22)

- Posição — (3, 6).
- Diálogo — *“A puzzle game! Looks addictive!”* · [Texto](../../../../text/CeladonMart3F.asm#L54)
- Rotina — [Interação](../../../../scripts/CeladonMart3F.asm#L57).

#### [Snes4](../../../../data/maps/objects/CeladonMart3F.asm#L23)

- Posição — (5, 6).
- Diálogo — *“It's an SNES!”* · [Texto](../../../../text/CeladonMart3F.asm#L40)
- Rotina — [Interação](../../../../scripts/CeladonMart3F.asm#L45).

<a id="celadon-mart-3f-celadonmart3ffightinggametext"></a>
#### [Game](../../../../data/maps/objects/CeladonMart3F.asm#L24)

- Posição — (6, 6).
- Diálogo — *“A fighting game! Looks tough!”* · [Texto](../../../../text/CeladonMart3F.asm#L59)
- Rotina — [Interação](../../../../scripts/CeladonMart3F.asm#L61).

<a id="celadon-mart-3f-celadonmart3fcurrentfloorsigntext"></a>
#### [Placa — Floor](../../../../data/maps/objects/CeladonMart3F.asm#L25)

- Posição — (14, 1).
- Diálogo — *“3F: TV GAME SHOP”* · [Texto](../../../../text/CeladonMart3F.asm#L64)
- Rotina — [Interação](../../../../scripts/CeladonMart3F.asm#L65).

<a id="celadon-mart-3f-celadonmart3fpokemonpostertext"></a>
#### [Poster1](../../../../data/maps/objects/CeladonMart3F.asm#L26)

- Posição — (4, 1).
- Diálogo — *“Red and Blue! Both are Pokémon!”* · [Texto](../../../../text/CeladonMart3F.asm#L68)
- Rotina — [Interação](../../../../scripts/CeladonMart3F.asm#L69).

#### [Poster2](../../../../data/maps/objects/CeladonMart3F.asm#L27)

- Posição — (6, 1).
- Diálogo — *“Red and Blue! Both are Pokémon!”* · [Texto](../../../../text/CeladonMart3F.asm#L68)
- Rotina — [Interação](../../../../scripts/CeladonMart3F.asm#L69).

#### [Poster3](../../../../data/maps/objects/CeladonMart3F.asm#L28)

- Posição — (10, 1).
- Diálogo — *“Red and Blue! Both are Pokémon!”* · [Texto](../../../../text/CeladonMart3F.asm#L68)
- Rotina — [Interação](../../../../scripts/CeladonMart3F.asm#L69).

<a id="celadon-mart-4f"></a>
## Celadon Mart 4F

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeladonMart4F.asm). · [Cabeçalho](../../../../data/maps/headers/CeladonMart4F.asm) · [Script do mapa](../../../../scripts/CeladonMart4F.asm)

### Acessos

- (12, 1) → [Celadon Mart 3F](celadon-city.md#celadon-mart-3f) · entrada 1.
- (16, 1) → [Celadon Mart 5F](celadon-city.md#celadon-mart-5f) · entrada 2.
- (1, 1) → [Celadon Mart Elevator](celadon-city.md#celadon-mart-elevator) · entrada 1.

### NPCs e objetos

#### [Atendente](../../../../data/maps/objects/CeladonMart4F.asm#L2)

- Sprite — [Atendente](../../../../data/maps/objects/CeladonMart4F.asm#L18).
- Posição — (5, 7).
- Interação — [CeladonMart4FClerkText](shared-interactions.md#compartilhada-celadonmart4fclerktext)..

<a id="celadon-mart-4f-celadonmart4fsupernerdtext"></a>
#### [Super Nerd](../../../../data/maps/objects/CeladonMart4F.asm#L3)

- Sprite — [Super Nerd](../../../../data/maps/objects/CeladonMart4F.asm#L19).
- Posição — (15, 5).
- Movimento — Horizontal.
- Diálogo — *“I'm getting a gift for COPYCAT in CERULEAN CITY. It's got to be a # DOLL. They are trendy!”* · [Texto](../../../../text/CeladonMart4F.asm#L1)
- Rotina — [Interação](../../../../scripts/CeladonMart4F.asm#L11).

<a id="celadon-mart-4f-celadonmart4fyoungstertext"></a>
#### [Jovem treinador](../../../../data/maps/objects/CeladonMart4F.asm#L4)

- Sprite — [Jovem treinador](../../../../data/maps/objects/CeladonMart4F.asm#L20).
- Posição — (5, 2).
- Movimento — Horizontal.
- Diálogo — *“I heard something useful. You can run from wild Pokémon by distracting them with a # DOLL!”* · [Texto](../../../../text/CeladonMart4F.asm#L11)
- Rotina — [Interação](../../../../scripts/CeladonMart4F.asm#L15).

### Placas e cenário

<a id="celadon-mart-4f-celadonmart4fcurrentfloorsigntext"></a>
#### [Placa — Floor](../../../../data/maps/objects/CeladonMart4F.asm#L15)

- Posição — (14, 1).
- Diálogo — *“Express yourself with gifts! 4F: WISEMAN GIFTS Evolution Special! Element STONEs on sale now!”* · [Texto](../../../../text/CeladonMart4F.asm#L21)
- Rotina — [Interação](../../../../scripts/CeladonMart4F.asm#L19).

<a id="celadon-mart-roof"></a>
## Celadon Mart Roof

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeladonMartRoof.asm). · [Cabeçalho](../../../../data/maps/headers/CeladonMartRoof.asm) · [Script do mapa](../../../../scripts/CeladonMartRoof.asm)

### Acessos

- (15, 2) → [Celadon Mart 5F](celadon-city.md#celadon-mart-5f) · entrada 1.

### NPCs e objetos

<a id="celadon-mart-roof-celadonmartroofsupernerdtext"></a>
#### [Super Nerd](../../../../data/maps/objects/CeladonMartRoof.asm#L2)

- Sprite — [Super Nerd](../../../../data/maps/objects/CeladonMartRoof.asm#L18).
- Posição — (10, 4).
- Diálogo — *“My sister is a trainer, believe it or not. But, she's so immature, she drives me nuts!”* · [Texto](../../../../text/CeladonMartRoof.asm#L97)
- Rotina — [Interação](../../../../scripts/CeladonMartRoof.asm#L222).

<a id="celadon-mart-roof-celadonmartrooflittlegirltext"></a>
<a id="celadon-mart-roof-celadonmartrooflittlegirlgiveherwhichdrinktext"></a>
<a id="celadon-mart-roof-celadonmartrooflittlegirlyayfreshwatertext"></a>
<a id="celadon-mart-roof-celadonmartrooflittlegirlreceivedtm13text"></a>
<a id="celadon-mart-roof-celadonmartrooflittlegirlyaysodapoptext"></a>
<a id="celadon-mart-roof-celadonmartrooflittlegirlreceivedtm48text"></a>
<a id="celadon-mart-roof-celadonmartrooflittlegirlyaylemonadetext"></a>
<a id="celadon-mart-roof-celadonmartrooflittlegirlreceivedtm49text"></a>
<a id="celadon-mart-roof-celadonmartrooflittlegirlnoroomtext"></a>
<a id="celadon-mart-roof-celadonmartrooflittlegirlimnotthirstytext"></a>
#### [Menina](../../../../data/maps/objects/CeladonMartRoof.asm#L3)

- Sprite — [Menina](../../../../data/maps/objects/CeladonMartRoof.asm#L19).
- Posição — (5, 5).
- Movimento — Livre.
- Diálogo — *“Give her which drink?”* · [Texto](../../../../text/CeladonMartRoof.asm#L1)
- Diálogo — *“Yay! LEMONADE! Thank you! You can have this from me!”* · [Texto](../../../../text/CeladonMartRoof.asm#L63)
- Ao receber — *“&lt;PLAYER&gt; received TM49!”* · [Texto](../../../../text/CeladonMartRoof.asm#L74)
- Após receber o item — *“TM49 contains TRI ATTACK!”* · [Texto](../../../../text/CeladonMartRoof.asm#L79)
- Diálogo — *“Yay! SODA POP! Thank you! You can have this from me!”* · [Texto](../../../../text/CeladonMartRoof.asm#L36)
- Ao receber — *“&lt;PLAYER&gt; received [wStringBuffer] !”* · [Texto](../../../../text/CeladonMartRoof.asm#L47)
- Após receber o item — *“[wStringBuffer] contains ROCK SLIDE!”* · [Texto](../../../../text/CeladonMartRoof.asm#L54)
- Diálogo — *“Yay! FRESH WATER! Thank you! You can have this from me!”* · [Texto](../../../../text/CeladonMartRoof.asm#L6)
- Ao receber — *“&lt;PLAYER&gt; received [wStringBuffer] !”* · [Texto](../../../../text/CeladonMartRoof.asm#L17)
- Após receber o item — *“[wStringBuffer] contains ICE BEAM! It can freeze the target sometimes!”* · [Texto](../../../../text/CeladonMartRoof.asm#L24)
- Sem espaço na mochila — *“You don't have space for this!”* · [Texto](../../../../text/CeladonMartRoof.asm#L86)
- Diálogo — *“No thank you! I'm not thirsty after all!”* · [Texto](../../../../text/CeladonMartRoof.asm#L91)
- Diálogo — *“I'm thirsty! I want something to drink!”* · [Texto](../../../../text/CeladonMartRoof.asm#L107)
- Diálogo — *“I'm thirsty! I want something to drink! Give her a drink?”* · [Texto](../../../../text/CeladonMartRoof.asm#L113)
- Rotina — [Interação](../../../../scripts/CeladonMartRoof.asm#L226).

### Placas e cenário

<a id="celadon-mart-roof-celadonmartroofvendingmachinetext"></a>
#### [Machine1](../../../../data/maps/objects/CeladonMartRoof.asm#L12)

- Posição — (10, 1).
- Rotina — [Interação](../../../../scripts/CeladonMartRoof.asm#L256).

#### [Machine2](../../../../data/maps/objects/CeladonMartRoof.asm#L13)

- Posição — (11, 1).
- Rotina — [Interação](../../../../scripts/CeladonMartRoof.asm#L256).

#### [Machine3](../../../../data/maps/objects/CeladonMartRoof.asm#L14)

- Posição — (12, 2).
- Rotina — [Interação](../../../../scripts/CeladonMartRoof.asm#L256).

<a id="celadon-mart-roof-celadonmartroofcurrentfloorsigntext"></a>
#### [Placa — Floor](../../../../data/maps/objects/CeladonMartRoof.asm#L15)

- Posição — (13, 2).
- Diálogo — *“ROOFTOP SQUARE: VENDING MACHINES”* · [Texto](../../../../text/CeladonMartRoof.asm#L121)
- Rotina — [Interação](../../../../scripts/CeladonMartRoof.asm#L259).

<a id="celadon-mart-elevator"></a>
## Celadon Mart Elevator

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeladonMartElevator.asm). · [Cabeçalho](../../../../data/maps/headers/CeladonMartElevator.asm) · [Script do mapa](../../../../scripts/CeladonMartElevator.asm)

### Acessos

- (1, 3) → [Celadon Mart 1F](celadon-city.md#celadon-mart-1f) · entrada 6.
- (2, 3) → [Celadon Mart 1F](celadon-city.md#celadon-mart-1f) · entrada 6.

### Placas e cenário

<a id="celadon-mart-elevator-celadonmartelevatortext"></a>
#### [Celadonmartelevator](../../../../data/maps/objects/CeladonMartElevator.asm#L9)

- Posição — (3, 0).
- Rotina — [Interação](../../../../scripts/CeladonMartElevator.asm#L68).

<a id="celadon-pokecenter"></a>
## Celadon Pokecenter

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeladonPokecenter.asm). · [Cabeçalho](../../../../data/maps/headers/CeladonPokecenter.asm) · [Script do mapa](../../../../scripts/CeladonPokecenter.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 6.
- (4, 7) → mapa de origem · entrada 6.

### NPCs e objetos

<a id="celadon-pokecenter-celadonpokecenternursetext"></a>
#### [Enfermeira](../../../../data/maps/objects/CeladonPokecenter.asm#L2)

- Sprite — [Enfermeira](../../../../data/maps/objects/CeladonPokecenter.asm#L18).
- Posição — (3, 1).
- Rotina — [Interação](../../../../scripts/CeladonPokecenter.asm#L16).

<a id="celadon-pokecenter-celadonpokecentergentlemantext"></a>
#### [Cavalheiro](../../../../data/maps/objects/CeladonPokecenter.asm#L3)

- Sprite — [Cavalheiro](../../../../data/maps/objects/CeladonPokecenter.asm#L19).
- Posição — (7, 3).
- Diálogo — *“# FLUTE awakens Pokémon with a sound that only they can hear!”* · [Texto](../../../../text/CeladonPokecenter.asm#L1)
- Rotina — [Interação](../../../../scripts/CeladonPokecenter.asm#L19).

<a id="celadon-pokecenter-celadonpokecenterbeautytext"></a>
#### [Dama](../../../../data/maps/objects/CeladonPokecenter.asm#L4)

- Sprite — [Dama](../../../../data/maps/objects/CeladonPokecenter.asm#L20).
- Posição — (10, 5).
- Movimento — Livre.
- Diálogo — *“I rode uphill on CYCLING ROAD from FUCHSIA!”* · [Texto](../../../../text/CeladonPokecenter.asm#L8)
- Rotina — [Interação](../../../../scripts/CeladonPokecenter.asm#L23).

<a id="celadon-pokecenter-celadonpokecenterlinkreceptionisttext"></a>
#### [Recepcionista de conexão](../../../../data/maps/objects/CeladonPokecenter.asm#L5)

- Sprite — [Recepcionista de conexão](../../../../data/maps/objects/CeladonPokecenter.asm#L21).
- Posição — (11, 2).
- Rotina — [Interação](../../../../scripts/CeladonPokecenter.asm#L13).

<a id="celadon-pokecenter-celadonpokecenterchanseytext"></a>
#### [Chansey](../../../../data/maps/objects/CeladonPokecenter.asm#L6)

- Sprite — [Chansey](../../../../data/maps/objects/CeladonPokecenter.asm#L22).
- Posição — (4, 1).
- Rotina — [Interação](../../../../scripts/CeladonPokecenter.asm#L27).


### Interações ocultas e cenário

#### Pessoa no banco

- Posição — (0, 4).
- [Declaração](../../../../data/events/hidden_events.asm#L480) · [Rotina](../../../../engine/events/hidden_events/bench_guys.asm#L1).
- Ação — Fala ao interagir pelo lado indicado.
- *“If I had a BIKE, I would go to CYCLING ROAD!”* · [Texto](../../../../data/text/text_2.asm#L246)

#### Computador do Centro Pokémon

- Posição — (13, 3).
- [Declaração](../../../../data/events/hidden_events.asm#L481) · [Rotina](../../../../engine/events/hidden_events/pokecenter_pc.asm#L1).
- Ação — Abre o menu do computador.

<a id="celadon-gym"></a>
## Celadon Gym

**Equipes de batalha:** [Erika](../teams/leaders/erika.md).

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeladonGym.asm). · [Cabeçalho](../../../../data/maps/headers/CeladonGym.asm) · [Script do mapa](../../../../scripts/CeladonGym.asm)

### Acessos

- (4, 17) → mapa de origem · entrada 7.
- (5, 17) → mapa de origem · entrada 7.

### NPCs e objetos

<a id="celadon-gym-celadongymerikatext"></a>
#### [Funcionária da Silph](../../../../data/maps/objects/CeladonGym.asm#L2)

- Sprite — [Funcionária da Silph](../../../../data/maps/objects/CeladonGym.asm#L21).
- Posição — (4, 3).
- Equipe — Tangela niv. 30, Weepinbell niv. 32, Gloom niv. 32. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Hello. Lovely weather isn't it? It's so pleasant. ...Oh dear... I must have dozed off. Welcome. My name is ERIKA. I am the LEADER of CELADON GYM. I teach the art of flower arranging. My Pokémon are of the grass-type. Oh, I'm sorry, I had no idea that you wished to challenge me. Very well, but I shall not lose.”* · [Texto](../../../../text/CeladonGym.asm#L1)
- Ao receber — *“Oh! I concede defeat. You are remarkably strong. I must confer you the RAINBOWBADGE.”* · [Texto](../../../../text/CeladonGym.asm#L28)
- Diálogo — *“You are cataloging Pokémon? I must say I'm impressed. I would never collect Pokémon if they were unattractive.”* · [Texto](../../../../text/CeladonGym.asm#L39)
- Rotina — [Interação](../../../../scripts/CeladonGym.asm#L106).

<a id="celadon-gym-celadongymcooltrainerf1text"></a>
<a id="celadon-gym-celadongymbattletext2"></a>
<a id="celadon-gym-celadongymendbattletext2"></a>
<a id="celadon-gym-celadongymafterbattletext2"></a>
#### [Treinadora](../../../../data/maps/objects/CeladonGym.asm#L3)

- Sprite — [Treinadora](../../../../data/maps/objects/CeladonGym.asm#L22).
- Posição — (2, 11).
- Equipe — Bellsprout niv. 23, Weepinbell niv. 23. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Hey! You are not allowed in here!”* · [Texto](../../../../text/CeladonGym.asm#L88)
- Ao terminar a batalha — *“You're too rough!”* · [Texto](../../../../text/CeladonGym.asm#L95)
- Após a batalha — *“Bleaah! I hope ERIKA wipes you out!”* · [Texto](../../../../text/CeladonGym.asm#L100)
- Rotina — [Interação](../../../../scripts/CeladonGym.asm#L166).

<a id="celadon-gym-celadongymbeauty1text"></a>
<a id="celadon-gym-celadongymbattletext3"></a>
<a id="celadon-gym-celadongymendbattletext3"></a>
<a id="celadon-gym-celadongymafterbattletext3"></a>
#### [Dama](../../../../data/maps/objects/CeladonGym.asm#L4)

- Sprite — [Dama](../../../../data/maps/objects/CeladonGym.asm#L23).
- Posição — (7, 10).
- Equipe — Oddish niv. 21, Bellsprout niv. 21, Oddish niv. 21, Bellsprout niv. 21. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“I was getting bored.”* · [Texto](../../../../text/CeladonGym.asm#L106)
- Ao terminar a batalha — *“My makeup!”* · [Texto](../../../../text/CeladonGym.asm#L111)
- Após a batalha — *“Grass-type Pokémon are tough against the water-type! They also have an edge on rock and ground Pokémon!”* · [Texto](../../../../text/CeladonGym.asm#L116)
- Rotina — [Interação](../../../../scripts/CeladonGym.asm#L184).

<a id="celadon-gym-celadongymcooltrainerf2text"></a>
<a id="celadon-gym-celadongymbattletext4"></a>
<a id="celadon-gym-celadongymendbattletext4"></a>
<a id="celadon-gym-celadongymafterbattletext4"></a>
#### [Treinadora](../../../../data/maps/objects/CeladonGym.asm#L5)

- Sprite — [Treinadora](../../../../data/maps/objects/CeladonGym.asm#L24).
- Posição — (9, 5).
- Equipe — Bulbasaur niv. 24, Ivysaur niv. 24. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Aren't you the peeping Tom?”* · [Texto](../../../../text/CeladonGym.asm#L126)
- Ao terminar a batalha — *“I'm in shock!”* · [Texto](../../../../text/CeladonGym.asm#L131)
- Após a batalha — *“Oh, you weren't peeping? We get a lot of gawkers!”* · [Texto](../../../../text/CeladonGym.asm#L136)
- Rotina — [Interação](../../../../scripts/CeladonGym.asm#L202).

<a id="celadon-gym-celadongymbeauty2text"></a>
<a id="celadon-gym-celadongymbattletext5"></a>
<a id="celadon-gym-celadongymendbattletext5"></a>
<a id="celadon-gym-celadongymafterbattletext5"></a>
#### [Dama](../../../../data/maps/objects/CeladonGym.asm#L6)

- Sprite — [Dama](../../../../data/maps/objects/CeladonGym.asm#L25).
- Posição — (1, 5).
- Equipe — Bellsprout niv. 24, Bellsprout niv. 24. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Look at my grass Pokémon! They're so easy to raise!”* · [Texto](../../../../text/CeladonGym.asm#L142)
- Ao terminar a batalha — *“No!”* · [Texto](../../../../text/CeladonGym.asm#L150)
- Após a batalha — *“We only use grass- type Pokémon at our GYM! We also use them for making flower arrangements!”* · [Texto](../../../../text/CeladonGym.asm#L154)
- Rotina — [Interação](../../../../scripts/CeladonGym.asm#L220).

<a id="celadon-gym-celadongymcooltrainerf3text"></a>
<a id="celadon-gym-celadongymbattletext6"></a>
<a id="celadon-gym-celadongymendbattletext6"></a>
<a id="celadon-gym-celadongymafterbattletext6"></a>
#### [Treinadora](../../../../data/maps/objects/CeladonGym.asm#L7)

- Sprite — [Treinadora](../../../../data/maps/objects/CeladonGym.asm#L26).
- Posição — (6, 3).
- Equipe — Oddish niv. 23, Gloom niv. 23. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Don't bring any bugs or fire Pokémon in here!”* · [Texto](../../../../text/CeladonGym.asm#L164)
- Ao terminar a batalha — *“Oh! You!”* · [Texto](../../../../text/CeladonGym.asm#L170)
- Após a batalha — *“Our LEADER, ERIKA, might be quiet, but she's also very skilled!”* · [Texto](../../../../text/CeladonGym.asm#L175)
- Rotina — [Interação](../../../../scripts/CeladonGym.asm#L238).

<a id="celadon-gym-celadongymbeauty3text"></a>
<a id="celadon-gym-celadongymbattletext7"></a>
<a id="celadon-gym-celadongymendbattletext7"></a>
<a id="celadon-gym-celadongymafterbattletext7"></a>
#### [Dama](../../../../data/maps/objects/CeladonGym.asm#L8)

- Sprite — [Dama](../../../../data/maps/objects/CeladonGym.asm#L27).
- Posição — (3, 3).
- Equipe — Exeggcute niv. 26. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Pleased to meet you. My hobby is Pokémon training.”* · [Texto](../../../../text/CeladonGym.asm#L182)
- Ao terminar a batalha — *“Oh! Splendid!”* · [Texto](../../../../text/CeladonGym.asm#L188)
- Após a batalha — *“I have a blind date coming up. I have to learn to be polite.”* · [Texto](../../../../text/CeladonGym.asm#L193)
- Rotina — [Interação](../../../../scripts/CeladonGym.asm#L256).

<a id="celadon-gym-celadongymcooltrainerf4text"></a>
<a id="celadon-gym-celadongymbattletext8"></a>
<a id="celadon-gym-celadongymendbattletext8"></a>
<a id="celadon-gym-celadongymafterbattletext8"></a>
#### [Treinadora](../../../../data/maps/objects/CeladonGym.asm#L9)

- Sprite — [Treinadora](../../../../data/maps/objects/CeladonGym.asm#L28).
- Posição — (5, 3).
- Equipe — Weepinbell niv. 24, Gloom niv. 24, Ivysaur niv. 24. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Welcome to CELADON GYM! You better not underestimate girl power!”* · [Texto](../../../../text/CeladonGym.asm#L200)
- Ao terminar a batalha — *“Oh! Beaten!”* · [Texto](../../../../text/CeladonGym.asm#L209)
- Após a batalha — *“I didn't bring my best Pokémon! Wait 'til next time!”* · [Texto](../../../../text/CeladonGym.asm#L214)
- Rotina — [Interação](../../../../scripts/CeladonGym.asm#L274).

### Cenas e interações adicionais

<a id="celadon-gym-celadongymrainbowbadgeinfotext"></a>
#### Rainbow Badge Info

- Diálogo — *“The RAINBOWBADGE will make Pokémon up to L50 obey. It also allows Pokémon to use STRENGTH in and out of battle. Please also take this with you.”* · [Texto](../../../../text/CeladonGym.asm#L50)
- Rotina — [Interação](../../../../scripts/CeladonGym.asm#L152).

<a id="celadon-gym-celadongymreceivedtm21text"></a>
#### Received TM21

- Ao receber — *“&lt;PLAYER&gt; received [wStringBuffer] !”* · [Texto](../../../../text/CeladonGym.asm#L64)
- Após receber o item — *“TM21 contains MEGA DRAIN. Half the damage it inflicts is drained to heal your Pokémon!”* · [Texto](../../../../text/CeladonGym.asm#L71)
- Rotina — [Interação](../../../../scripts/CeladonGym.asm#L156).

<a id="celadon-gym-celadongymtm21noroomtext"></a>
#### TM21 No Room

- Sem espaço na mochila — *“You should make room for this.”* · [Texto](../../../../text/CeladonGym.asm#L83)
- Rotina — [Interação](../../../../scripts/CeladonGym.asm#L162).


### Interações ocultas e cenário

#### Estátua do ginásio

- Posição — (3, 15), (6, 15).
- [Declaração](../../../../data/events/hidden_events.asm#L485) · [Rotina](../../../../engine/events/hidden_events/gym_statues.asm#L1).
- Ação — A mensagem muda após obter a insígnia.
- *“Pokémon GYM LEADER: <br>WINNING TRAINERS: &lt;RIVAL&gt;”* · [Texto](../../../../data/text/text_2.asm#L142)
- *“Pokémon GYM LEADER: <br>WINNING TRAINERS: &lt;RIVAL&gt; &lt;PLAYER&gt;”* · [Texto](../../../../data/text/text_2.asm#L154)

<a id="game-corner"></a>
## Game Co.rner

Mapa — [Objetos e entradas](../../../../data/maps/objects/GameCorner.asm). · [Cabeçalho](../../../../data/maps/headers/GameCorner.asm) · [Script do mapa](../../../../scripts/GameCorner.asm)

### Acessos

- (15, 17) → mapa de origem · entrada 8.
- (16, 17) → mapa de origem · entrada 8.
- (17, 4) → [Rocket Hideout B1F](rocket-hideout.md#rocket-hideout-b1f) · entrada 2.

### NPCs e objetos

<a id="game-corner-gamecornerbeauty1text"></a>
#### [Dama](../../../../data/maps/objects/GameCorner.asm#L2)

- Sprite — [Dama](../../../../data/maps/objects/GameCorner.asm#L26).
- Posição — (2, 6).
- Diálogo — *“Welcome! You can exchange your coins for fabulous prizes next door.”* · [Texto](../../../../text/GameCorner.asm#L1)
- Rotina — [Interação](../../../../scripts/GameCorner.asm#L140).

<a id="game-corner-gamecornerclerktext"></a>
#### [Atendente](../../../../data/maps/objects/GameCorner.asm#L3)

- Sprite — [Atendente](../../../../data/maps/objects/GameCorner.asm#L27).
- Posição — (5, 6).
- Diálogo — *“Welcome to ROCKET GAME CORNER! Do you need some game coins? It's ¥1000 for 50 coins. Would you like some?”* · [Texto](../../../../text/GameCorner.asm#L10)
- Diálogo — *“Thanks! Here are your 50 coins!”* · [Texto](../../../../text/GameCorner.asm#L22)
- Diálogo — *“No? Please come play sometime!”* · [Texto](../../../../text/GameCorner.asm#L27)
- Diálogo — *“You can't afford the coins!”* · [Texto](../../../../text/GameCorner.asm#L32)
- Diálogo — *“Oops! Your COIN CASE is full.”* · [Texto](../../../../text/GameCorner.asm#L37)
- Diálogo — *“You don't have a COIN CASE!”* · [Texto](../../../../text/GameCorner.asm#L42)
- Rotina — [Interação](../../../../scripts/GameCorner.asm#L144).

<a id="game-corner-gamecornermiddleagedman1text"></a>
#### [Homem de meia-idade](../../../../data/maps/objects/GameCorner.asm#L4)

- Sprite — [Homem de meia-idade](../../../../data/maps/objects/GameCorner.asm#L28).
- Posição — (2, 10).
- Diálogo — *“Keep this quiet. It's rumored that this place is run by TEAM ROCKET.”* · [Texto](../../../../text/GameCorner.asm#L47)
- Rotina — [Interação](../../../../scripts/GameCorner.asm#L233).

<a id="game-corner-gamecornerbeauty2text"></a>
#### [Dama](../../../../data/maps/objects/GameCorner.asm#L5)

- Sprite — [Dama](../../../../data/maps/objects/GameCorner.asm#L29).
- Posição — (2, 13).
- Diálogo — *“I think these machines have different odds.”* · [Texto](../../../../text/GameCorner.asm#L55)
- Rotina — [Interação](../../../../scripts/GameCorner.asm#L237).

<a id="game-corner-gamecornerfishingguru1text"></a>
<a id="game-corner-gamecorneroopsforgotcoincasetext"></a>
#### [Mestre da pesca](../../../../data/maps/objects/GameCorner.asm#L6)

- Sprite — [Mestre da pesca](../../../../data/maps/objects/GameCorner.asm#L30).
- Posição — (5, 11).
- Diálogo — *“Oops! Forgot the COIN CASE!”* · [Texto](../../../../text/GameCorner_2.asm#L1)
- Diálogo — *“Kid, do you want to play?”* · [Texto](../../../../text/GameCorner.asm#L61)
- Ao receber — *“&lt;PLAYER&gt; received 10 coins!”* · [Texto](../../../../text/GameCorner.asm#L66)
- Diálogo — *“You don't need my coins!”* · [Texto](../../../../text/GameCorner.asm#L71)
- Diálogo — *“Wins seem to come and go.”* · [Texto](../../../../text/GameCorner.asm#L76)
- Rotina — [Interação](../../../../scripts/GameCorner.asm#L241).

<a id="game-corner-gamecornermiddleagedwomantext"></a>
#### [Mulher de meia-idade](../../../../data/maps/objects/GameCorner.asm#L7)

- Sprite — [Mulher de meia-idade](../../../../data/maps/objects/GameCorner.asm#L31).
- Posição — (8, 11).
- Diálogo — *“I'm having a wonderful time!”* · [Texto](../../../../text/GameCorner.asm#L81)
- Rotina — [Interação](../../../../scripts/GameCorner.asm#L295).

<a id="game-corner-gamecornergymguidetext"></a>
<a id="game-corner-gamecornergymguidechampinmakingtext"></a>
<a id="game-corner-gamecornergymguidetheyofferrarepokemontext"></a>
#### [Guia do ginásio](../../../../data/maps/objects/GameCorner.asm#L8)

- Sprite — [Guia do ginásio](../../../../data/maps/objects/GameCorner.asm#L32).
- Posição — (8, 14).
- Diálogo — *“Hey! You have better things to do, champ in making! CELADON GYM's LEADER is ERIKA! She uses grass- type Pokémon! She might appear docile, but don't be fooled!”* · [Texto](../../../../text/GameCorner.asm#L86)
- Diálogo — *“They offer rare Pokémon that can be exchanged for your coins. But, I just can't seem to win!”* · [Texto](../../../../text/GameCorner.asm#L103)
- Rotina — [Interação](../../../../scripts/GameCorner.asm#L299).

<a id="game-corner-gamecornergamblertext"></a>
#### [Apostador](../../../../data/maps/objects/GameCorner.asm#L9)

- Sprite — [Apostador](../../../../data/maps/objects/GameCorner.asm#L33).
- Posição — (11, 15).
- Diálogo — *“Games are scary! It's so easy to get hooked!”* · [Texto](../../../../text/GameCorner.asm#L113)
- Rotina — [Interação](../../../../scripts/GameCorner.asm#L317).

<a id="game-corner-gamecornermiddleagedman2text"></a>
#### [Homem de meia-idade](../../../../data/maps/objects/GameCorner.asm#L10)

- Sprite — [Homem de meia-idade](../../../../data/maps/objects/GameCorner.asm#L34).
- Posição — (14, 11).
- Diálogo — *“Oops! Forgot the COIN CASE!”* · [Texto](../../../../text/GameCorner_2.asm#L1)
- Diálogo — *“What's up? Want some coins?”* · [Texto](../../../../text/GameCorner.asm#L119)
- Ao receber — *“&lt;PLAYER&gt; received 20 coins!”* · [Texto](../../../../text/GameCorner.asm#L124)
- Diálogo — *“You have lots of coins!”* · [Texto](../../../../text/GameCorner.asm#L129)
- Diálogo — *“Darn! I need more coins for the Pokémon I want!”* · [Texto](../../../../text/GameCorner.asm#L134)
- Rotina — [Interação](../../../../scripts/GameCorner.asm#L321).

<a id="game-corner-gamecornerfishingguru2text"></a>
#### [Mestre da pesca](../../../../data/maps/objects/GameCorner.asm#L11)

- Sprite — [Mestre da pesca](../../../../data/maps/objects/GameCorner.asm#L35).
- Posição — (17, 13).
- Diálogo — *“Oops! Forgot the COIN CASE!”* · [Texto](../../../../text/GameCorner_2.asm#L1)
- Diálogo — *“Hey, what? You're throwing me off! Here are some coins, shoo!”* · [Texto](../../../../text/GameCorner.asm#L140)
- Ao receber — *“&lt;PLAYER&gt; received 20 coins!”* · [Texto](../../../../text/GameCorner.asm#L147)
- Ao receber — *“You've got your own coins!”* · [Texto](../../../../text/GameCorner.asm#L152)
- Diálogo — *“The trick is to watch the reels closely!”* · [Texto](../../../../text/GameCorner.asm#L157)
- Rotina — [Interação](../../../../scripts/GameCorner.asm#L373).

<a id="game-corner-gamecornerrockettext"></a>
<a id="game-corner-gamecornerrocketafterbattletext"></a>
#### [Membro da Rocket](../../../../data/maps/objects/GameCorner.asm#L12)

- Sprite — [Membro da Rocket](../../../../data/maps/objects/GameCorner.asm#L36).
- Posição — (9, 5).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/GameCorner.asm#L108).
- Equipe — Raticate niv. 20, Zubat niv. 20. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Diálogo — *“I'm guarding this poster! Go away, or else!”* · [Texto](../../../../text/GameCorner.asm#L163)
- Diálogo — *“Dang!”* · [Texto](../../../../text/GameCorner.asm#L169)
- Após a batalha — *“Our hideout might be discovered! I better tell BOSS!”* · [Texto](../../../../text/GameCorner.asm#L173)
- Rotina — [Interação](../../../../scripts/GameCorner.asm#L425).

### Placas e cenário

<a id="game-corner-gamecornerpostertext"></a>
#### [Poster](../../../../data/maps/objects/GameCorner.asm#L23)

- Posição — (9, 4).
- Diálogo — *“Hey! A switch behind the poster!? Let's push it!”* · [Texto](../../../../text/GameCorner.asm#L179)
- Rotina — [Interação](../../../../scripts/GameCorner.asm#L459).


### Interações ocultas e cenário

#### Máquina de caça-níqueis

- Posição — (18, 15), (18, 14), (18, 13), (18, 12), (18, 11), (18, 10), (13, 10), (13, 11), (13, 12), (13, 13), (13, 14), (13, 15), (12, 15), (12, 14), (12, 13), (12, 12), (12, 11), (12, 10), (7, 10), (7, 11), (7, 12), (7, 13), (7, 14), (7, 15), (6, 15), (6, 14), (6, 13), (6, 12), (6, 11), (6, 10), (1, 10), (1, 11), (1, 12), (1, 13), (1, 14), (1, 15).
- [Declaração](../../../../data/events/hidden_events.asm#L490).
- Ação — Inicia a máquina de moedas.

#### Moedas ocultas

- Posição — (0, 8), (1, 16), (3, 14), (4, 12), (9, 15), (16, 14), (10, 16), (12, 15).
- [Declaração](../../../../data/events/hidden_events.asm#L527).
- Ação — Quantidade indicada na declaração: 10.

#### Moedas ocultas

- Posição — (3, 11), (9, 12).
- [Declaração](../../../../data/events/hidden_events.asm#L529).
- Ação — Quantidade indicada na declaração: 20.

#### Moedas ocultas

- Posição — (11, 7).
- [Declaração](../../../../data/events/hidden_events.asm#L536).
- Ação — Quantidade indicada na declaração: 40.

#### Moedas ocultas

- Posição — (15, 8).
- [Declaração](../../../../data/events/hidden_events.asm#L537).
- Ação — Quantidade indicada na declaração: 100.

<a id="celadon-mart-5f"></a>
## Celadon Mart 5F

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeladonMart5F.asm). · [Cabeçalho](../../../../data/maps/headers/CeladonMart5F.asm) · [Script do mapa](../../../../scripts/CeladonMart5F.asm)

### Acessos

- (12, 1) → [Celadon Mart Roof](celadon-city.md#celadon-mart-roof) · entrada 1.
- (16, 1) → [Celadon Mart 4F](celadon-city.md#celadon-mart-4f) · entrada 2.
- (1, 1) → [Celadon Mart Elevator](celadon-city.md#celadon-mart-elevator) · entrada 1.

### NPCs e objetos

<a id="celadon-mart-5f-celadonmart5fgentlemantext"></a>
#### [Cavalheiro](../../../../data/maps/objects/CeladonMart5F.asm#L2)

- Sprite — [Cavalheiro](../../../../data/maps/objects/CeladonMart5F.asm#L19).
- Posição — (14, 5).
- Movimento — Vertical.
- Diálogo — *“Pokémon ability enhancers can be bought only here. Use CALCIUM to increase SPECIAL abilities. Use CARBOS to increase SPEED.”* · [Texto](../../../../text/CeladonMart5F.asm#L1)
- Rotina — [Interação](../../../../scripts/CeladonMart5F.asm#L13).

<a id="celadon-mart-5f-celadonmart5fsailortext"></a>
#### [Marinheiro](../../../../data/maps/objects/CeladonMart5F.asm#L3)

- Sprite — [Marinheiro](../../../../data/maps/objects/CeladonMart5F.asm#L20).
- Posição — (2, 6).
- Diálogo — *“I'm here for Pokémon ability enhancers. PROTEIN increases ATTACK power. IRON increases DEFENSE!”* · [Texto](../../../../text/CeladonMart5F.asm#L14)
- Rotina — [Interação](../../../../scripts/CeladonMart5F.asm#L17).

#### [Atendente](../../../../data/maps/objects/CeladonMart5F.asm#L4)

- Sprite — [Atendente](../../../../data/maps/objects/CeladonMart5F.asm#L21).
- Posição — (5, 3).
- Interação — [CeladonMart5FClerk1Text](shared-interactions.md#compartilhada-celadonmart5fclerk1text)..

#### [Atendente](../../../../data/maps/objects/CeladonMart5F.asm#L5)

- Sprite — [Atendente](../../../../data/maps/objects/CeladonMart5F.asm#L22).
- Posição — (6, 3).
- Interação — [CeladonMart5FClerk2Text](shared-interactions.md#compartilhada-celadonmart5fclerk2text)..

### Placas e cenário

<a id="celadon-mart-5f-celadonmart5fcurrentfloorsigntext"></a>
#### [Placa — Floor](../../../../data/maps/objects/CeladonMart5F.asm#L16)

- Posição — (14, 1).
- Diálogo — *“5F: DRUG STORE”* · [Texto](../../../../text/CeladonMart5F.asm#L26)
- Rotina — [Interação](../../../../scripts/CeladonMart5F.asm#L21).

<a id="game-corner-prize-room"></a>
## Game Co.rner Prize Room

Mapa — [Objetos e entradas](../../../../data/maps/objects/GameCornerPrizeRoom.asm). · [Cabeçalho](../../../../data/maps/headers/GameCornerPrizeRoom.asm) · [Script do mapa](../../../../scripts/GameCornerPrizeRoom.asm)

### Acessos

- (4, 7) → mapa de origem · entrada 10.
- (5, 7) → mapa de origem · entrada 10.

### NPCs e objetos

<a id="game-corner-prize-room-gamecornerprizeroombaldingguytext"></a>
#### [Balding Guy](../../../../data/maps/objects/GameCornerPrizeRoom.asm#L2)

- Sprite — [Balding Guy](../../../../data/maps/objects/GameCornerPrizeRoom.asm#L18).
- Posição — (1, 4).
- Diálogo — *“I sure do fancy that PORYGON! But, it's hard to win at slots!”* · [Texto](../../../../text/GameCornerPrizeRoom.asm#L1)
- Rotina — [Interação](../../../../scripts/GameCornerPrizeRoom.asm#L13).

<a id="game-corner-prize-room-gamecornerprizeroomgamblertext"></a>
#### [Apostador](../../../../data/maps/objects/GameCornerPrizeRoom.asm#L3)

- Sprite — [Apostador](../../../../data/maps/objects/GameCornerPrizeRoom.asm#L19).
- Posição — (7, 3).
- Movimento — Horizontal.
- Diálogo — *“I had a major haul today!”* · [Texto](../../../../text/GameCornerPrizeRoom.asm#L9)
- Rotina — [Interação](../../../../scripts/GameCornerPrizeRoom.asm#L17).

### Placas e cenário

<a id="game-corner-prize-room-gamecornerprizeroomprizevendortext"></a>
#### [1](../../../../data/maps/objects/GameCornerPrizeRoom.asm#L13)

- Posição — (2, 2).
- Rotina — [Interação](../../../../scripts/GameCornerPrizeRoom.asm#L21).

#### [2](../../../../data/maps/objects/GameCornerPrizeRoom.asm#L14)

- Posição — (4, 2).
- Rotina — [Interação](../../../../scripts/GameCornerPrizeRoom.asm#L21).

#### [3](../../../../data/maps/objects/GameCornerPrizeRoom.asm#L15)

- Posição — (6, 2).
- Rotina — [Interação](../../../../scripts/GameCornerPrizeRoom.asm#L21).

<a id="celadon-diner"></a>
## Celadon Diner

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeladonDiner.asm). · [Cabeçalho](../../../../data/maps/headers/CeladonDiner.asm) · [Script do mapa](../../../../scripts/CeladonDiner.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 11.
- (4, 7) → mapa de origem · entrada 11.

### NPCs e objetos

<a id="celadon-diner-celadondinercooktext"></a>
#### [Cozinheiro](../../../../data/maps/objects/CeladonDiner.asm#L2)

- Sprite — [Cozinheiro](../../../../data/maps/objects/CeladonDiner.asm#L18).
- Posição — (8, 5).
- Movimento — Horizontal.
- Diálogo — *“Hi! We're taking a break now.”* · [Texto](../../../../text/CeladonDiner.asm#L1)
- Rotina — [Interação](../../../../scripts/CeladonDiner.asm#L13).

<a id="celadon-diner-celadondinermiddleagedwomantext"></a>
#### [Mulher de meia-idade](../../../../data/maps/objects/CeladonDiner.asm#L3)

- Sprite — [Mulher de meia-idade](../../../../data/maps/objects/CeladonDiner.asm#L19).
- Posição — (7, 2).
- Diálogo — *“My Pokémon are weak, so I often have to go to the DRUG STORE.”* · [Texto](../../../../text/CeladonDiner.asm#L8)
- Rotina — [Interação](../../../../scripts/CeladonDiner.asm#L17).

<a id="celadon-diner-celadondinermiddleagedmantext"></a>
#### [Homem de meia-idade](../../../../data/maps/objects/CeladonDiner.asm#L4)

- Sprite — [Homem de meia-idade](../../../../data/maps/objects/CeladonDiner.asm#L20).
- Posição — (1, 4).
- Diálogo — *“Psst! There's a basement under the GAME CORNER.”* · [Texto](../../../../text/CeladonDiner.asm#L15)
- Rotina — [Interação](../../../../scripts/CeladonDiner.asm#L21).

<a id="celadon-diner-celadondinerfishertext"></a>
#### [Pescador](../../../../data/maps/objects/CeladonDiner.asm#L5)

- Sprite — [Pescador](../../../../data/maps/objects/CeladonDiner.asm#L21).
- Posição — (5, 3).
- Diálogo — *“Munch... The man at that table lost it all at the slots.”* · [Texto](../../../../text/CeladonDiner.asm#L21)
- Rotina — [Interação](../../../../scripts/CeladonDiner.asm#L25).

<a id="celadon-diner-celadondinergymguidetext"></a>
#### [Guia do ginásio](../../../../data/maps/objects/CeladonDiner.asm#L6)

- Sprite — [Guia do ginásio](../../../../data/maps/objects/CeladonDiner.asm#L22).
- Posição — (0, 1).
- Diálogo — *“Go ahead! Laugh! I'm flat out busted! No more slots for me! I'm going straight! Here! I won't be needing this any- more!”* · [Texto](../../../../text/CeladonDiner.asm#L29)
- Ao receber — *“&lt;PLAYER&gt; received a [wStringBuffer] !”* · [Texto](../../../../text/CeladonDiner.asm#L44)
- Sem espaço na mochila — *“Make room for this!”* · [Texto](../../../../text/CeladonDiner.asm#L51)
- Diálogo — *“I always thought I was going to win it back...”* · [Texto](../../../../text/CeladonDiner.asm#L56)
- Rotina — [Interação](../../../../scripts/CeladonDiner.asm#L29).

<a id="celadon-chief-house"></a>
## Celadon Chief House

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeladonChiefHouse.asm). · [Cabeçalho](../../../../data/maps/headers/CeladonChiefHouse.asm) · [Script do mapa](../../../../scripts/CeladonChiefHouse.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 12.
- (3, 7) → mapa de origem · entrada 12.

### NPCs e objetos

<a id="celadon-chief-house-celadonchiefhousechieftext"></a>
#### [Senhor idoso](../../../../data/maps/objects/CeladonChiefHouse.asm#L2)

- Sprite — [Senhor idoso](../../../../data/maps/objects/CeladonChiefHouse.asm#L16).
- Posição — (4, 2).
- Diálogo — *“Hehehe! The slots just reel in the dough, big time!”* · [Texto](../../../../text/CeladonChiefHouse.asm#L1)
- Rotina — [Interação](../../../../scripts/CeladonChiefHouse.asm#L11).

<a id="celadon-chief-house-celadonchiefhouserockettext"></a>
#### [Membro da Rocket](../../../../data/maps/objects/CeladonChiefHouse.asm#L3)

- Sprite — [Membro da Rocket](../../../../data/maps/objects/CeladonChiefHouse.asm#L17).
- Posição — (1, 4).
- Movimento — Livre.
- Diálogo — *“CHIEF! We just shipped 2000 Pokémon as slot prizes!”* · [Texto](../../../../text/CeladonChiefHouse.asm#L7)
- Rotina — [Interação](../../../../scripts/CeladonChiefHouse.asm#L15).

<a id="celadon-chief-house-celadonchiefhousesailortext"></a>
#### [Marinheiro](../../../../data/maps/objects/CeladonChiefHouse.asm#L4)

- Sprite — [Marinheiro](../../../../data/maps/objects/CeladonChiefHouse.asm#L18).
- Posição — (5, 6).
- Diálogo — *“Don't touch the poster at the GAME CORNER! There's no secret switch behind it!”* · [Texto](../../../../text/CeladonChiefHouse.asm#L15)
- Rotina — [Interação](../../../../scripts/CeladonChiefHouse.asm#L19).

<a id="celadon-hotel"></a>
## Celadon Hotel

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeladonHotel.asm). · [Cabeçalho](../../../../data/maps/headers/CeladonHotel.asm) · [Script do mapa](../../../../scripts/CeladonHotel.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 13.
- (4, 7) → mapa de origem · entrada 13.

### NPCs e objetos

<a id="celadon-hotel-celadonhotelgrannytext"></a>
#### [Senhora idosa](../../../../data/maps/objects/CeladonHotel.asm#L2)

- Sprite — [Senhora idosa](../../../../data/maps/objects/CeladonHotel.asm#L16).
- Posição — (3, 1).
- Diálogo — *“Pokémon? No, this is a hotel for people. We're full up.”* · [Texto](../../../../text/CeladonHotel.asm#L1)
- Rotina — [Interação](../../../../scripts/CeladonHotel.asm#L10).

<a id="celadon-hotel-celadonhotelbeautytext"></a>
#### [Dama](../../../../data/maps/objects/CeladonHotel.asm#L3)

- Sprite — [Dama](../../../../data/maps/objects/CeladonHotel.asm#L17).
- Posição — (2, 4).
- Diálogo — *“I'm on vacation with my brother and boy friend. CELADON is such a pretty city!”* · [Texto](../../../../text/CeladonHotel.asm#L9)
- Rotina — [Interação](../../../../scripts/CeladonHotel.asm#L14).

<a id="celadon-hotel-celadonhotelsupernerdtext"></a>
#### [Super Nerd](../../../../data/maps/objects/CeladonHotel.asm#L4)

- Sprite — [Super Nerd](../../../../data/maps/objects/CeladonHotel.asm#L18).
- Posição — (8, 4).
- Movimento — Horizontal.
- Diálogo — *“Why did she bring her brother?”* · [Texto](../../../../text/CeladonHotel.asm#L18)
- Rotina — [Interação](../../../../scripts/CeladonHotel.asm#L18).

### Interações ocultas e cenário

#### Pessoa no banco

- Posição — (0, 4).
- [Declaração](../../../../data/events/hidden_events.asm#L466) · [Rotina](../../../../engine/events/hidden_events/bench_guys.asm#L1).
- Ação — Fala ao interagir pelo lado indicado.
- *“My sis brought me on this vacation!”* · [Texto](../../../../data/text/text_2.asm#L286)

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Brilho comercial e suspeita.
**Eventos de referência** — Yellow: Game Corner e esconderijo. Hack: documentos financiam pesquisa genética e Giovanni comenta a fuga de Mew.
**Referências narrativas** — [07-celadon](../acts/07-celadon.md).
**Conhecimento local** — Moradores percebem dinheiro e entregas; os registros internos pertencem à Rocket.
**Continuidade** — O dinheiro liga Mt. Moon ao projeto de Cinnabar e à operação em Saffron.

- [Membro da Rocket](../../../../data/maps/objects/CeladonCity.asm#L50) · Interação existente · [Texto](../../../../text/CeladonCity.asm#L79) · [Rotina](../../../../scripts/CeladonCity.asm#L106). “Os prêmios do Game Corner mudam de lugar toda manhã. Ontem vi uma fila crescer antes de abrirem o balcão.”

- [Senhor idoso](../../../../data/maps/objects/CeladonCity.asm#L46) · Interação existente · [Texto](../../../../text/CeladonCity.asm#L22) · [Rotina](../../../../scripts/CeladonCity.asm#L51). “Ouvi falar de um comprador de fósseis. Pagava mais pelos fragmentos que ninguém queria.”

**Exibição** — Os relatos precedem a derrota de Giovanni. Após a vitória, mencionar a investigação encerrada sem revelar documentos que o morador não leu.

### Variantes por progresso

- **Após a derrota de Giovanni** · [Membro da Rocket](../../../../data/maps/objects/CeladonCity.asm#L50) — “A polícia fez perguntas sobre as entregas do Game Corner. Ninguém aqui sabia ao certo para onde iam.”

Propostas de exibição. As variantes locais usam a interação vinculada; as cenas planejadas dependem dos eventos da hack. Confirmar a presença antes de implementar.

### Expansão de diálogos

Condições narrativas — As falas sobre pagamentos e cartaz cabem aos agentes enquanto a operação estiver ativa. Após a derrota de Giovanni, usar a variante de repercussão quando aplicável. As falas comerciais mantêm os serviços originais.

Propostas adicionais para objetos existentes. Preservar as ações, condições e informações funcionais da rotina original. O trecho proposto substitui a fala de ambientação ou pode ser inserido no ponto indicado após a preservação das mensagens obrigatórias.

- [Membro da Rocket](../../../../data/maps/objects/GameCorner.asm#L36) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/GameCorner.asm#L173) · [Rotina](../../../../scripts/GameCorner.asm#L425). “O cartaz parece comum, mas ninguém pode mexer nele. O chefe mandou vigiar o tempo todo.”
  - Original catalogado — `Our hideout might be discovered! I better tell BOSS!`.
  - Exibição — Interação existente em GameCorner. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Treinadora](../../../../data/maps/objects/CeladonGym.asm#L24) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/CeladonGym.asm#L136) · [Rotina](../../../../scripts/CeladonGym.asm#L202). “Depois do treino, conto as folhas novas. As plantas também precisam de tempo para crescer.”
  - Original catalogado — `Oh, you weren't peeping? We get a lot of gawkers!`.
  - Exibição — Interação existente em CeladonGym. Preservar o estado e a conclusão da batalha.

- [Menina](../../../../data/maps/objects/CeladonCity.asm#L43) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonCity.asm#L1) · [Rotina](../../../../scripts/CeladonCity.asm#L39). “Meu Koffing parecia assustador. Agora ele fica perto de mim quando sente cheiro de comida.”
  - Original catalogado — `I got my KOFFING from my friend! We get along now, because I was very nice to it!`.
  - Exibição — Interação existente em CeladonCity. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cozinheiro](../../../../data/maps/objects/CeladonDiner.asm#L18) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonDiner.asm#L1) · [Rotina](../../../../scripts/CeladonDiner.asm#L13). “Estamos em nosso intervalo. Até o caldo fica melhor depois que a cozinha esfria.”
  - Original catalogado — `Hi! We're taking a break now.`.
  - Exibição — Interação existente em CeladonDiner. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Gameboy Kid](../../../../data/maps/objects/CeladonMart3F.asm#L32) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonMart3F.asm#L1) · [Rotina](../../../../scripts/CeladonMart3F.asm#L29). “O número de identificação fica registrado junto do nome de quem capturou. Trocar de dono não apaga esse registro.”
  - Original catalogado — `Captured Pokémon are registered with an ID No. and OT, the name of the Original Trainer that caught it!`.
  - Exibição — Interação existente em CeladonMart3F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Senhor idoso](../../../../data/maps/objects/CeladonChiefHouse.asm#L16) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonChiefHouse.asm#L1) · [Rotina](../../../../scripts/CeladonChiefHouse.asm#L11). “Ouvi o tilintar das moedas até tarde. O gerente diz que uma boa noite paga a semana inteira.”
  - Original catalogado — `Hehehe! The slots just reel in the dough, big time!`.
  - Exibição — Interação existente em CeladonChiefHouse. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Senhora idosa](../../../../data/maps/objects/CeladonHotel.asm#L16) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonHotel.asm#L1) · [Rotina](../../../../scripts/CeladonHotel.asm#L10). “Os quartos estão cheios. Alguns hóspedes vieram para a feira, outros só querem ver as lojas.”
  - Original catalogado — `Pokémon? No, this is a hotel for people. We're full up.`.
  - Exibição — Interação existente em CeladonHotel. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Homem de meia-idade](../../../../data/maps/objects/CeladonMart2F.asm#L21) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonMart2F.asm#L1) · [Rotina](../../../../scripts/CeladonMart2F.asm#L12). “Comprei Super Repel para voltar pela estrada. Meu parceiro ainda prefere caminhar fora da grama.”
  - Original catalogado — `SUPER REPEL keeps weak Pokémon at bay... Hmm, it's a more powerful REPEL!`.
  - Exibição — Interação existente em CeladonMart2F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Super Nerd](../../../../data/maps/objects/CeladonMart4F.asm#L19) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonMart4F.asm#L1) · [Rotina](../../../../scripts/CeladonMart4F.asm#L11). “Escolher um presente para Copycat é difícil. Ela já conhece todos os modelos de bonecos desta loja.”
  - Original catalogado — `I'm getting a gift for COPYCAT in CERULEAN CITY. It's got to be a # DOLL. They are trendy!`.
  - Exibição — Interação existente em CeladonMart4F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cavalheiro](../../../../data/maps/objects/CeladonMart5F.asm#L19) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonMart5F.asm#L1) · [Rotina](../../../../scripts/CeladonMart5F.asm#L13). “Calcium ajuda a desenvolver a capacidade especial. Leia a etiqueta antes de escolher o suplemento.”
  - Original catalogado — `Pokémon ability enhancers can be bought only here. Use CALCIUM to increase SPECIAL abilities. Use CARBOS to increase SPEED.`.
  - Exibição — Interação existente em CeladonMart5F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Super Nerd](../../../../data/maps/objects/CeladonMartRoof.asm#L18) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonMartRoof.asm#L97) · [Rotina](../../../../scripts/CeladonMartRoof.asm#L222). “Minha irmã sai para treinar cedo. De manhã ela ainda pede que eu amarre os cadarços.”
  - Original catalogado — `My sister is a trainer, believe it or not. But, she's so immature, she drives me nuts!`.
  - Exibição — Interação existente em CeladonMartRoof. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cavalheiro](../../../../data/maps/objects/CeladonPokecenter.asm#L19) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonPokecenter.asm#L1) · [Rotina](../../../../scripts/CeladonPokecenter.asm#L19). “Uma Poké Flute pode despertar Pokémon adormecidos. O som viaja até eles de um jeito curioso.”
  - Original catalogado — `# FLUTE awakens Pokémon with a sound that only they can hear!`.
  - Exibição — Interação existente em CeladonPokecenter. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Apostador](../../../../data/maps/objects/GameCornerPrizeRoom.asm#L19) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/GameCornerPrizeRoom.asm#L9) · [Rotina](../../../../scripts/GameCornerPrizeRoom.asm#L17). “Ganhei moedas suficientes para um prêmio. Passei mais tempo escolhendo do que jogando.”
  - Original catalogado — `I had a major haul today!`.
  - Exibição — Interação existente em GameCornerPrizeRoom. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Dama](../../../../data/maps/objects/GameCorner.asm#L26) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/GameCorner.asm#L1) · [Rotina](../../../../scripts/GameCorner.asm#L140). “As moedas são trocadas por prêmios aqui ao lado. Guarde sua caixa de moedas para fazer a troca.”
  - Original catalogado — `Welcome! You can exchange your coins for fabulous prizes next door.`.
  - Exibição — Interação existente em GameCorner. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Treinadora](../../../../data/maps/objects/CeladonGym.asm#L22) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/CeladonGym.asm#L100) · [Rotina](../../../../scripts/CeladonGym.asm#L166). “No corredor do ginásio, espere sua vez de passar. As flores precisam de espaço também.”
  - Original catalogado — `Bleaah! I hope ERIKA wipes you out!`.
  - Exibição — Interação existente em CeladonGym. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Senhor idoso](../../../../data/maps/objects/CeladonCity.asm#L44) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonCity.asm#L10) · [Rotina](../../../../scripts/CeladonCity.asm#L43). “Venho ao ginásio sentir o perfume das flores. Saio de lá com vontade de cuidar do jardim.”
  - Original catalogado — `Heheh! This GYM is great! It's full of women!`.
  - Exibição — Interação existente em CeladonCity. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Mulher de meia-idade](../../../../data/maps/objects/CeladonDiner.asm#L19) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonDiner.asm#L8) · [Rotina](../../../../scripts/CeladonDiner.asm#L17). “Meu parceiro ficou fraco na subida. Uma visita à loja de remédios nos salvou de voltar carregados.”
  - Original catalogado — `My Pokémon are weak, so I often have to go to the DRUG STORE.`.
  - Exibição — Interação existente em CeladonDiner. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Gameboy Kid](../../../../data/maps/objects/CeladonMart3F.asm#L33) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonMart3F.asm#L11) · [Rotina](../../../../scripts/CeladonMart3F.asm#L33). “Meu amigo quer trocar Graveler por Kangaskhan. Vou perguntar se ele já pensou no tamanho da sala.”
  - Original catalogado — `All right! My buddy's going to trade me his KANGASKHAN for my GRAVELER!`.
  - Exibição — Interação existente em CeladonMart3F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Membro da Rocket](../../../../data/maps/objects/CeladonChiefHouse.asm#L17) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonChiefHouse.asm#L7) · [Rotina](../../../../scripts/CeladonChiefHouse.asm#L15). “As caixas de prêmios saíram com a marca do Game Corner, chefe. O recibo ficou na mesa dos fundos.”
  - Original catalogado — `CHIEF! We just shipped 2000 Pokémon as slot prizes!`.
  - Exibição — Interação existente em CeladonChiefHouse. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Dama](../../../../data/maps/objects/CeladonHotel.asm#L17) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonHotel.asm#L9) · [Rotina](../../../../scripts/CeladonHotel.asm#L14). “Vim com minha família conhecer a cidade. Ainda não conseguimos sair da seção de presentes.”
  - Original catalogado — `I'm on vacation with my brother and boy friend. CELADON is such a pretty city!`.
  - Exibição — Interação existente em CeladonHotel. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Garota](../../../../data/maps/objects/CeladonMart2F.asm#L22) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonMart2F.asm#L10) · [Rotina](../../../../scripts/CeladonMart2F.asm#L16). “Para viagens longas, levo Revive. Confiro a quantidade antes de cada saída.”
  - Original catalogado — `For long outings, you should buy REVIVE.`.
  - Exibição — Interação existente em CeladonMart2F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Jovem treinador](../../../../data/maps/objects/CeladonMart4F.asm#L20) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonMart4F.asm#L11) · [Rotina](../../../../scripts/CeladonMart4F.asm#L15). “Uma Poké Doll pode distrair um Pokémon selvagem e ajudar a fugir. Guardei uma na mochila.”
  - Original catalogado — `I heard something useful. You can run from wild Pokémon by distracting them with a # DOLL!`.
  - Exibição — Interação existente em CeladonMart4F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Marinheiro](../../../../data/maps/objects/CeladonMart5F.asm#L20) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonMart5F.asm#L14) · [Rotina](../../../../scripts/CeladonMart5F.asm#L17). “Protein e Iron têm usos diferentes. Estou comparando os suplementos com o que anotei nos treinos.”
  - Original catalogado — `I'm here for Pokémon ability enhancers. PROTEIN increases ATTACK power. IRON increases DEFENSE!`.
  - Exibição — Interação existente em CeladonMart5F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Menina](../../../../data/maps/objects/CeladonMartRoof.asm#L19) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonMartRoof.asm#L1) · [Rotina](../../../../scripts/CeladonMartRoof.asm#L226). “No terraço, gosto de escolher uma bebida diferente a cada visita. Hoje fiquei olhando a máquina por muito tempo.”
  - Original catalogado — `Give her which drink?`.
  - Exibição — Interação existente em CeladonMartRoof. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Dama](../../../../data/maps/objects/CeladonPokecenter.asm#L20) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonPokecenter.asm#L8) · [Rotina](../../../../scripts/CeladonPokecenter.asm#L23). “Desci de bicicleta até Fuchsia e precisei voltar por outro caminho. Minhas pernas ainda lembram.”
  - Original catalogado — `I rode uphill on CYCLING ROAD from FUCHSIA!`.
  - Exibição — Interação existente em CeladonPokecenter. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Homem de meia-idade](../../../../data/maps/objects/GameCorner.asm#L28) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/GameCorner.asm#L47) · [Rotina](../../../../scripts/GameCorner.asm#L233). “Da rua dá para ouvir as máquinas do Game Corner. O movimento aumenta quando as lojas fecham.”
  - Original catalogado — `Keep this quiet. It's rumored that this place is run by TEAM ROCKET.`.
  - Exibição — Interação existente em GameCorner. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Dama](../../../../data/maps/objects/CeladonGym.asm#L23) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/CeladonGym.asm#L116) · [Rotina](../../../../scripts/CeladonGym.asm#L184). “Fiquei olhando os canteiros do ginásio. Uma folha nova já cobre a marca que fiz ontem.”
  - Original catalogado — `Grass-type Pokémon are tough against the water-type! They also have an edge on rock and ground Pokémon!`.
  - Exibição — Interação existente em CeladonGym. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Garota](../../../../data/maps/objects/CeladonCity.asm#L45) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonCity.asm#L16) · [Rotina](../../../../scripts/CeladonCity.asm#L47). “O ginásio parece uma estufa. Até o chão muda de cheiro depois que regam as plantas.”
  - Original catalogado — `The GAME CORNER is bad for our city's image!`.
  - Exibição — Interação existente em CeladonCity. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Homem de meia-idade](../../../../data/maps/objects/CeladonDiner.asm#L20) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonDiner.asm#L15) · [Rotina](../../../../scripts/CeladonDiner.asm#L21). “Ouvi dizer que há um porão sob o Game Corner. O cozinheiro pediu que eu baixasse a voz.”
  - Original catalogado — `Psst! There's a basement under the GAME CORNER.`.
  - Exibição — Interação existente em CeladonDiner. Manter as condições originais; conferir o ponto de inserção na rotina.
