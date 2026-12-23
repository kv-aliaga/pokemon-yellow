# Viridian City

## Descrição

Cidade entre as rotas 1 e 2, com serviços para treinadores e o ginásio de Viridian.

## Construções

5 prédios com entrada. A contagem considera destinos com entrada no mapa; fachadas decorativas podem existir sem interior acessível. Consulte os acessos abaixo para as coordenadas.


## Narrativa da hack

O ginásio funciona como base da Rocket. Apenas seus membros atuam como treinadores. Giovanni usa Armored Mewtwo como último Pokémon. Esta é a única batalha do jogador contra a forma com armadura. Os atributos e golpes estão em [Mewtwo](../characters/mewtwo.md).

Após o dano que reduziria o HP de Mewtwo a zero, a armadura começa a rachar. O mesmo ocorre se o dano letal for residual, inclusive sob efeitos de status.

> MEWTWO: Passei a vida ouvindo que minha força lhes pertencia.
>
> MEWTWO: Se ainda me resta alguma coisa que seja minha, será a escolha do meu próximo passo.

A armadura se parte. Mewtwo foge em direção à região de Cerulean. Giovanni observa o equipamento destruído, recolhe o que pode e desaparece da história por enquanto. O jogador conclui a batalha e recebe a insígnia.

Giovanni perde a fala por um instante antes de tentar ordenar que Mewtwo volte. A ordem se perde no ruído da armadura. A captura segue a restrição normal de batalhas contra treinadores.

## Atos relacionados

- [Ato 10-viridian-gym](../acts/10-viridian-gym.md)

<a id="viridian-city"></a>
## Viridian City

Mapa — [Objetos e entradas](../../../../data/maps/objects/ViridianCity.asm). · [Cabeçalho](../../../../data/maps/headers/ViridianCity.asm) · [Script do mapa](../../../../scripts/ViridianCity.asm)

### Acessos

- Norte — [Route 2](routes/route-02.md#route-2).
- Sul — [Route 1](routes/route-01.md#route-1).
- Oeste — [Route 22](routes/route-22.md#route-22).
- (23, 25) → [Viridian Pokecenter](viridian-city.md#viridian-pokecenter) · entrada 1.
- (29, 19) → [Viridian Mart](viridian-city.md#viridian-mart) · entrada 1.
- (21, 15) → [Viridian School House](viridian-city.md#viridian-school-house) · entrada 1.
- (21, 9) → [Viridian Nickname House](viridian-city.md#viridian-nickname-house) · entrada 1.
- (32, 7) → [Viridian Gym](viridian-city.md#viridian-gym) · entrada 1.

### NPCs e objetos

<a id="viridian-city-viridiancityyoungster1text"></a>
#### [Jovem treinador](../../../../data/maps/objects/ViridianCity.asm#L2)

- Sprite — [Jovem treinador](../../../../data/maps/objects/ViridianCity.asm#L30).
- Posição — (13, 20).
- Movimento — Livre.
- Diálogo — *“Those Poké Balls at your waist! You have Pokémon! It's great that you can carry and use Pokémon any- time, anywhere!”* · [Texto](../../../../text/ViridianCity.asm#L38)
- Rotina — [Interação](../../../../scripts/ViridianCity.asm#L277).

<a id="viridian-city-viridiancitygambler1text"></a>
#### [Apostador](../../../../data/maps/objects/ViridianCity.asm#L3)

- Sprite — [Apostador](../../../../data/maps/objects/ViridianCity.asm#L31).
- Posição — (30, 8).
- Diálogo — *“This Pokémon GYM is always closed. I wonder who the LEADER is?”* · [Texto](../../../../text/ViridianCity.asm#L49)
- Diálogo — *“VIRIDIAN GYM's LEADER returned!”* · [Texto](../../../../text/ViridianCity.asm#L57)
- Rotina — [Interação](../../../../scripts/ViridianCity.asm#L282).

<a id="viridian-city-viridiancityyoungster2text"></a>
#### [Jovem treinador](../../../../data/maps/objects/ViridianCity.asm#L4)

- Sprite — [Jovem treinador](../../../../data/maps/objects/ViridianCity.asm#L32).
- Posição — (30, 25).
- Movimento — Livre.
- Diálogo — *“You want to know about the 2 kinds of caterpillar Pokémon?”* · [Texto](../../../../text/ViridianCity.asm#L62)
- Diálogo — *“Oh, OK then!”* · [Texto](../../../../text/ViridianCity.asm#L69)
- Diálogo — *“CATERPIE has no poison, but WEEDLE does. Watch out for its POISON STING!”* · [Texto](../../../../text/ViridianCity.asm#L73)
- Rotina — [Interação](../../../../scripts/ViridianCity.asm#L287).

<a id="viridian-city-viridiancitygirltext"></a>
#### [Garota](../../../../data/maps/objects/ViridianCity.asm#L5)

- Sprite — [Garota](../../../../data/maps/objects/ViridianCity.asm#L33).
- Posição — (17, 9).
- Diálogo — *“Oh Grandpa! Don't be so mean! He hasn't had his coffee yet.”* · [Texto](../../../../text/ViridianCity.asm#L82)
- Diálogo — *“When I go shop in PEWTER CITY, I have to take the winding trail in VIRIDIAN FOREST.”* · [Texto](../../../../text/ViridianCity.asm#L89)
- Rotina — [Interação](../../../../scripts/ViridianCity.asm#L292).

<a id="viridian-city-viridiancityoldmansleepytext"></a>
#### [Gambler Asleep](../../../../data/maps/objects/ViridianCity.asm#L6)

- Sprite — [Gambler Asleep](../../../../data/maps/objects/ViridianCity.asm#L37).
- Posição — (18, 9).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/OaksLab.asm#L541).
- Diálogo — *“You can't go through here! This is private property!”* · [Texto](../../../../text/ViridianCity.asm#L97)
- Rotina — [Interação](../../../../scripts/ViridianCity.asm#L297).

<a id="viridian-city-viridiancityfishertext"></a>
#### [Pescador](../../../../data/maps/objects/ViridianCity.asm#L7)

- Sprite — [Pescador](../../../../data/maps/objects/ViridianCity.asm#L35).
- Posição — (6, 23).
- Diálogo — *“Yawn! I must have dozed off in the sun. I had this dream about a DROWZEE eating my dream. What's this? Where did this TM come from? This is spooky! Here, you can have this TM.”* · [Texto](../../../../text/ViridianCity.asm#L105)
- Ao receber — *“&lt;PLAYER&gt; received TM42!”* · [Texto](../../../../text/ViridianCity.asm#L122)
- Após receber o item — *“TM42 contains DREAM EATER... ...Snore...”* · [Texto](../../../../text/ViridianCity.asm#L127)
- Sem espaço na mochila — *“You have too much stuff already.”* · [Texto](../../../../text/ViridianCity.asm#L133)
- Rotina — [Interação](../../../../scripts/ViridianCity.asm#L302).

<a id="viridian-city-viridiancityoldmantext"></a>
<a id="viridian-city-viridiancityoldmanyouneedtoweakenthetargettext"></a>
#### [Apostador](../../../../data/maps/objects/ViridianCity.asm#L8)

- Sprite — [Apostador](../../../../data/maps/objects/ViridianCity.asm#L36).
- Posição — (17, 5).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Aparece durante [esta cena](../../../../scripts/ViridianMart.asm#L64).
- Movimento — Horizontal.
- Diálogo — *“Hmm? You want me to show you how to catch Pokémon again?”* · [Texto](../../../../text/ViridianCity.asm#L138)
- Diálogo — *“Dandy! Watch what I do closely now!”* · [Texto](../../../../text/ViridianCity.asm#L145)
- Diálogo — *“Oh... I'm not good enough for you.”* · [Texto](../../../../text/ViridianCity.asm#L150)
- Diálogo — *“First, you need to weaken the target Pokémon.”* · [Texto](../../../../text/ViridianCity.asm#L1)
- Rotina — [Interação](../../../../scripts/ViridianCity.asm#L307).

<a id="viridian-city-viridiancityoldman2text"></a>
#### [Apostador](../../../../data/maps/objects/ViridianCity.asm#L9)

- Sprite — [Apostador](../../../../data/maps/objects/ViridianCity.asm#L37).
- Posição — (18, 9).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/ViridianCity.asm#L245).
- Presença — Desaparece durante [esta cena](../../../../scripts/ViridianMart.asm#L64).
- Presença — Aparece durante [esta cena](../../../../scripts/OaksLab.asm#L541).
- Diálogo — *“Ahh, I've had my coffee now and I feel great! Sure, you can go through! I'm sorry I was so rude to you! I see you're using a Pokédex. I'll show you how to catch Pokémon as my apology.”* · [Texto](../../../../text/ViridianCity.asm#L7)
- Diálogo — *“That didn't work! I must be losing my touch. I've run out of Poké Balls too. I have to get some at Pokémon MART.”* · [Texto](../../../../text/ViridianCity.asm#L26)
- Rotina — [Interação](../../../../scripts/ViridianCity.asm#L316).

### Placas e cenário

<a id="viridian-city-viridiancitysigntext"></a>
#### [Placa](../../../../data/maps/objects/ViridianCity.asm#L22)

- Posição — (17, 17).
- Diálogo — *“VIRIDIAN CITY The Eternally Green Paradise”* · [Texto](../../../../text/ViridianCity.asm#L155)
- Rotina — [Interação](../../../../scripts/ViridianCity.asm#L342).

<a id="viridian-city-viridiancitytrainertips1text"></a>
#### [Tips1](../../../../data/maps/objects/ViridianCity.asm#L23)

- Posição — (19, 1).
- Diálogo — *“TRAINER TIPS Catch Pokémon and expand your collection! The more you have, the easier it is to fight!”* · [Texto](../../../../text/ViridianCity.asm#L161)
- Rotina — [Interação](../../../../scripts/ViridianCity.asm#L347).

<a id="viridian-city-viridiancitytrainertips2text"></a>
#### [Tips2](../../../../data/maps/objects/ViridianCity.asm#L24)

- Posição — (21, 29).
- Diálogo — *“TRAINER TIPS The battle moves of Pokémon are limited by their POWER POINTs, PP. To replenish PP, rest your tired Pokémon at a Pokémon CENTER!”* · [Texto](../../../../text/ViridianCity.asm#L173)
- Rotina — [Interação](../../../../scripts/ViridianCity.asm#L352).

#### [Placa — Mart](../../../../data/maps/objects/ViridianCity.asm#L25)

- Posição — (30, 19).
- Interação — [MartSignText](shared-interactions.md#compartilhada-martsigntext).

#### [Placa — Pokecenter](../../../../data/maps/objects/ViridianCity.asm#L26)

- Posição — (24, 25).
- Interação — [PokeCenterSignText](shared-interactions.md#compartilhada-pokecentersigntext).

<a id="viridian-city-viridiancitygymsigntext"></a>
#### [Placa — Gym](../../../../data/maps/objects/ViridianCity.asm#L27)

- Posição — (27, 7).
- Diálogo — *“VIRIDIAN CITY Pokémon GYM”* · [Texto](../../../../text/ViridianCity.asm#L187)
- Rotina — [Interação](../../../../scripts/ViridianCity.asm#L357).

### Cenas e interações adicionais

<a id="viridian-city-viridiancitygymlockedtext"></a>
#### Gym Locked

- Diálogo — *“The GYM's doors are locked...”* · [Texto](../../../../text/ViridianCity.asm#L192)
- Rotina — [Interação](../../../../scripts/ViridianCity.asm#L362).


### Interações ocultas e cenário

#### Item oculto — Potion

- Posição — (14, 4).
- [Declaração](../../../../data/events/hidden_events.asm#L342).
- Ação — Pode ser recolhido ao interagir com o cenário.

### Encontros selvagens

#### Super Rod
Distribuição após a fisgada.
[Tabela](../../../../data/wild/super_rod.asm) · [Seleção](../../../../engine/items/super_rod.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Poliwag | 5, 10, 15 | 256/256 (100,00%) |

<a id="viridian-pokecenter"></a>
## Viridian Pokecenter

Mapa — [Objetos e entradas](../../../../data/maps/objects/ViridianPokecenter.asm). · [Cabeçalho](../../../../data/maps/headers/ViridianPokecenter.asm) · [Script do mapa](../../../../scripts/ViridianPokecenter.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 1.
- (4, 7) → mapa de origem · entrada 1.

### NPCs e objetos

<a id="viridian-pokecenter-viridianpokecenternursetext"></a>
#### [Enfermeira](../../../../data/maps/objects/ViridianPokecenter.asm#L2)

- Sprite — [Enfermeira](../../../../data/maps/objects/ViridianPokecenter.asm#L18).
- Posição — (3, 1).
- Rotina — [Interação](../../../../scripts/ViridianPokecenter.asm#L13).

<a id="viridian-pokecenter-viridianpokecentergentlemantext"></a>
#### [Cavalheiro](../../../../data/maps/objects/ViridianPokecenter.asm#L3)

- Sprite — [Cavalheiro](../../../../data/maps/objects/ViridianPokecenter.asm#L19).
- Posição — (10, 5).
- Movimento — Vertical.
- Diálogo — *“You can use that PC in the corner. The receptionist told me. So kind!”* · [Texto](../../../../text/ViridianPokecenter.asm#L1)
- Rotina — [Interação](../../../../scripts/ViridianPokecenter.asm#L16).

<a id="viridian-pokecenter-viridianpokecentercooltrainermtext"></a>
#### [Treinador (masculino)](../../../../data/maps/objects/ViridianPokecenter.asm#L4)

- Sprite — [Treinador (masculino)](../../../../data/maps/objects/ViridianPokecenter.asm#L20).
- Posição — (4, 3).
- Diálogo — *“There's a Pokémon CENTER in every town ahead. They don't charge any money either!”* · [Texto](../../../../text/ViridianPokecenter.asm#L9)
- Rotina — [Interação](../../../../scripts/ViridianPokecenter.asm#L20).

<a id="viridian-pokecenter-viridianpokecenterlinkreceptionisttext"></a>
#### [Recepcionista de conexão](../../../../data/maps/objects/ViridianPokecenter.asm#L5)

- Sprite — [Recepcionista de conexão](../../../../data/maps/objects/ViridianPokecenter.asm#L21).
- Posição — (11, 2).
- Rotina — [Interação](../../../../scripts/ViridianPokecenter.asm#L24).

<a id="viridian-pokecenter-viridianpokecenterchanseytext"></a>
#### [Chansey](../../../../data/maps/objects/ViridianPokecenter.asm#L6)

- Sprite — [Chansey](../../../../data/maps/objects/ViridianPokecenter.asm#L22).
- Posição — (4, 1).
- Rotina — [Interação](../../../../scripts/ViridianPokecenter.asm#L27).


### Interações ocultas e cenário

#### Pessoa no banco

- Posição — (0, 4).
- [Declaração](../../../../data/events/hidden_events.asm#L346) · [Rotina](../../../../engine/events/hidden_events/bench_guys.asm#L1).
- Ação — Fala ao interagir pelo lado indicado.
- *“Pokémon CENTERs heal your tired, hurt or fainted Pokémon!”* · [Texto](../../../../data/text/text_2.asm#L167)

#### Computador do Centro Pokémon

- Posição — (13, 3).
- [Declaração](../../../../data/events/hidden_events.asm#L347) · [Rotina](../../../../engine/events/hidden_events/pokecenter_pc.asm#L1).
- Ação — Abre o menu do computador.

<a id="viridian-mart"></a>
## Viridian Mart

Mapa — [Objetos e entradas](../../../../data/maps/objects/ViridianMart.asm). · [Cabeçalho](../../../../data/maps/headers/ViridianMart.asm) · [Script do mapa](../../../../scripts/ViridianMart.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 2.
- (4, 7) → mapa de origem · entrada 2.

### NPCs e objetos

#### [Atendente](../../../../data/maps/objects/ViridianMart.asm#L2)

- Sprite — [Atendente](../../../../data/maps/objects/ViridianMart.asm#L16).
- Posição — (0, 5).
- Interação — [ViridianMartClerkText](shared-interactions.md#compartilhada-viridianmartclerktext)..

<a id="viridian-mart-viridianmartyoungstertext"></a>
#### [Jovem treinador](../../../../data/maps/objects/ViridianMart.asm#L3)

- Sprite — [Jovem treinador](../../../../data/maps/objects/ViridianMart.asm#L17).
- Posição — (5, 5).
- Movimento — Vertical.
- Diálogo — *“This shop sells a lot of PARLYZ HEALs.”* · [Texto](../../../../text/ViridianMart.asm#L23)
- Rotina — [Interação](../../../../scripts/ViridianMart.asm#L105).

<a id="viridian-mart-viridianmartcooltrainermtext"></a>
#### [Treinador (masculino)](../../../../data/maps/objects/ViridianMart.asm#L4)

- Sprite — [Treinador (masculino)](../../../../data/maps/objects/ViridianMart.asm#L18).
- Posição — (3, 3).
- Diálogo — *“The shop finally has some POTIONs in stock.”* · [Texto](../../../../text/ViridianMart.asm#L29)
- Rotina — [Interação](../../../../scripts/ViridianMart.asm#L109).

### Cenas e interações adicionais

<a id="viridian-mart-viridianmartclerkyoucamefrompallettowntext"></a>
#### Clerk You Came From Pallet Town

- Diálogo — *“Hey! You came from PALLET TOWN?”* · [Texto](../../../../text/ViridianMart.asm#L6)
- Rotina — [Interação](../../../../scripts/ViridianMart.asm#L96).

<a id="viridian-mart-viridianmartclerkparcelquesttext"></a>
#### Clerk Parcel Quest

- Diálogo — *“You know PROF. OAK, right? His order came in. Will you take it to him? &lt;PLAYER&gt; got OAK's PARCEL!”* · [Texto](../../../../text/ViridianMart.asm#L11)
- Rotina — [Interação](../../../../scripts/ViridianMart.asm#L100).

<a id="viridian-mart-viridianmartclerksayhitooaktext"></a>
#### Clerk Say Hi To Oak

- Diálogo — *“Okay! Say hi to PROF.OAK for me!”* · [Texto](../../../../text/ViridianMart.asm#L1)
- Rotina — [Interação](../../../../scripts/ViridianMart.asm#L92).

<a id="viridian-school-house"></a>
## Viridian School House

Mapa — [Objetos e entradas](../../../../data/maps/objects/ViridianSchoolHouse.asm). · [Cabeçalho](../../../../data/maps/headers/ViridianSchoolHouse.asm) · [Script do mapa](../../../../scripts/ViridianSchoolHouse.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 3.
- (3, 7) → mapa de origem · entrada 3.

### NPCs e objetos

<a id="viridian-school-house-viridianschoolhousebrunettegirltext"></a>
#### [Brunette Girl](../../../../data/maps/objects/ViridianSchoolHouse.asm#L2)

- Sprite — [Brunette Girl](../../../../data/maps/objects/ViridianSchoolHouse.asm#L16).
- Posição — (3, 5).
- Diálogo — *“Whew! I'm trying to memorize all my notes.”* · [Texto](../../../../text/ViridianSchoolHouse.asm#L1)
- Rotina — [Interação](../../../../scripts/ViridianSchoolHouse.asm#L11).

<a id="viridian-school-house-viridianschoolhousecooltrainerftext"></a>
#### [Treinadora](../../../../data/maps/objects/ViridianSchoolHouse.asm#L3)

- Sprite — [Treinadora](../../../../data/maps/objects/ViridianSchoolHouse.asm#L17).
- Posição — (4, 1).
- Diálogo — *“Okay! Be sure to read the blackboard carefully!”* · [Texto](../../../../text/ViridianSchoolHouse.asm#L14)
- Rotina — [Interação](../../../../scripts/ViridianSchoolHouse.asm#L15).

<a id="viridian-school-house-viridianschoolhouselittlegirltext"></a>
#### [Menina](../../../../data/maps/objects/ViridianSchoolHouse.asm#L4)

- Sprite — [Menina](../../../../data/maps/objects/ViridianSchoolHouse.asm#L18).
- Posição — (4, 5).
- Diálogo — *“Sis says Pokémon will become tame if you treat them nicely.”* · [Texto](../../../../text/ViridianSchoolHouse.asm#L7)
- Rotina — [Interação](../../../../scripts/ViridianSchoolHouse.asm#L20).


### Interações ocultas e cenário

#### Caderno

- Posição — (3, 4).
- [Declaração](../../../../data/events/hidden_events.asm#L351) · [Rotina](../../../../engine/events/hidden_events/school_notebooks.asm#L1).
- *“Looked at the notebook!<br>First page...<br>Poké Balls are used to catch Pokémon.<br>Up to 6 Pokémon can be carried.<br>People who raise and make Pokémon fight are called Pokémon trainers.”* · [Texto](../../../../data/text/text_2.asm#L534)
- *“Second page...<br>A healthy Pokémon may be hard to catch, so weaken it first!<br>Poison, burns and other damage are effective!”* · [Texto](../../../../data/text/text_2.asm#L553)
- *“Third page...<br>Pokémon trainers seek others to engage in Pokémon fights.<br>Battles are constantly fought at Pokémon GYMs.”* · [Texto](../../../../data/text/text_2.asm#L566)
- *“Fourth page...<br>The goal for Pokémon trainers is to beat the  top 8 Pokémon GYM LEADERs.<br>Do so to earn the right to face...<br>The ELITE FOUR of Pokémon LEAGUE!”* · [Texto](../../../../data/text/text_2.asm#L579)
- *“GIRL: Hey! Don't look at my notes!”* · [Texto](../../../../data/text/text_2.asm#L529)

#### Quadro

- Posição — (3, 0).
- [Declaração](../../../../data/events/hidden_events.asm#L352) · [Rotina](../../../../engine/events/hidden_events/school_blackboard.asm#L1).
- *“TRAINER TIPS<br>Using a Game Link Cable”* · [Texto](../../../../data/text/text_2.asm#L650)
- *“Which heading do you want to read?”* · [Texto](../../../../data/text/text_2.asm#L657)

<a id="viridian-nickname-house"></a>
## Viridian Nickname House

Mapa — [Objetos e entradas](../../../../data/maps/objects/ViridianNicknameHouse.asm). · [Cabeçalho](../../../../data/maps/headers/ViridianNicknameHouse.asm) · [Script do mapa](../../../../scripts/ViridianNicknameHouse.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 4.
- (3, 7) → mapa de origem · entrada 4.

### NPCs e objetos

<a id="viridian-nickname-house-viridiannicknamehousebaldingguytext"></a>
#### [Balding Guy](../../../../data/maps/objects/ViridianNicknameHouse.asm#L2)

- Sprite — [Balding Guy](../../../../data/maps/objects/ViridianNicknameHouse.asm#L17).
- Posição — (5, 3).
- Diálogo — *“Coming up with nicknames is fun, but hard. Simple names are the easiest to remember.”* · [Texto](../../../../text/ViridianNicknameHouse.asm#L1)
- Rotina — [Interação](../../../../scripts/ViridianNicknameHouse.asm#L11).

<a id="viridian-nickname-house-viridiannicknamehouselittlegirltext"></a>
#### [Menina](../../../../data/maps/objects/ViridianNicknameHouse.asm#L3)

- Sprite — [Menina](../../../../data/maps/objects/ViridianNicknameHouse.asm#L18).
- Posição — (1, 4).
- Movimento — Vertical.
- Diálogo — *“My Daddy loves Pokémon too.”* · [Texto](../../../../text/ViridianNicknameHouse.asm#L11)
- Rotina — [Interação](../../../../scripts/ViridianNicknameHouse.asm#L15).

<a id="viridian-nickname-house-viridiannicknamehousespearowtext"></a>
#### [Bird](../../../../data/maps/objects/ViridianNicknameHouse.asm#L4)

- Sprite — [Bird](../../../../data/maps/objects/ViridianNicknameHouse.asm#L19).
- Posição — (5, 5).
- Movimento — Horizontal.
- Diálogo — *“SPEARY: Tetweet!”* · [Texto](../../../../text/ViridianNicknameHouse.asm#L16)
- Rotina — [Interação](../../../../scripts/ViridianNicknameHouse.asm#L19).

<a id="viridian-nickname-house-viridiannicknamehousespearysigntext"></a>
#### [Clipboard](../../../../data/maps/objects/ViridianNicknameHouse.asm#L5)

- Sprite — [Clipboard](../../../../data/maps/objects/ViridianNicknameHouse.asm#L20).
- Posição — (4, 0).
- Diálogo — *“SPEAROW Name: SPEARY”* · [Texto](../../../../text/ViridianNicknameHouse.asm#L20)
- Rotina — [Interação](../../../../scripts/ViridianNicknameHouse.asm#L32).

<a id="viridian-gym"></a>
## Viridian Gym

**Equipes de batalha:** [Ginásio de Viridian](../teams/leaders/viridian.md).

Mapa — [Objetos e entradas](../../../../data/maps/objects/ViridianGym.asm). · [Cabeçalho](../../../../data/maps/headers/ViridianGym.asm) · [Script do mapa](../../../../scripts/ViridianGym.asm)

### Acessos

- (16, 17) → mapa de origem · entrada 5.
- (17, 17) → mapa de origem · entrada 5.

### NPCs e objetos

<a id="viridian-gym-viridiangymgiovannitext"></a>
<a id="viridian-gym-viridiangymgiovanniearthbadgeinfotext"></a>
<a id="viridian-gym-viridiangymgiovannireceivedtm27text"></a>
<a id="viridian-gym-viridiangymgiovannitm27noroomtext"></a>
<a id="viridian-gym-viridiangymgiovannitm27explanationtext"></a>
#### [Giovanni](../../../../data/maps/objects/ViridianGym.asm#L2)

- Sprite — [Giovanni](../../../../data/maps/objects/ViridianGym.asm#L24).
- Posição — (2, 1).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/ViridianGym.asm#L207).
- Equipe — Dugtrio niv. 50, Persian niv. 53, Nidoqueen niv. 53, Nidoking niv. 55, Rhydon niv. 55. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Fwahahaha! This is my hideout! I planned to resurrect TEAM ROCKET here! But, you have caught me again! So be it! This time, I'm not holding back! Once more, you shall face GIOVANNI, the greatest trainer!”* · [Texto](../../../../text/ViridianGym.asm#L1)
- Ao receber — *“Ha! That was a truly intense fight! You have won! As proof, here is the EARTHBADGE!”* · [Texto](../../../../text/ViridianGym.asm#L21)
- Diálogo — *“Having lost, I cannot face my underlings! TEAM ROCKET is finished forever! I will dedicate my life to the study of Pokémon! Let us meet again someday! Farewell!”* · [Texto](../../../../text/ViridianGym.asm#L30)
- Diálogo — *“The EARTHBADGE makes Pokémon of any level obey! It is evidence of your mastery as a Pokémon trainer! With it, you can enter the Pokémon LEAGUE! It is my gift for your Pokémon LEAGUE challenge!”* · [Texto](../../../../text/ViridianGym.asm#L46)
- Ao receber — *“&lt;PLAYER&gt; received TM27!”* · [Texto](../../../../text/ViridianGym.asm#L64)
- Sem espaço na mochila — *“You do not have space for this!”* · [Texto](../../../../text/ViridianGym.asm#L82)
- Após receber o item — *“TM27 is FISSURE! It will take out Pokémon with just one hit! I made it when I ran the GYM here, too long ago...”* · [Texto](../../../../text/ViridianGym.asm#L69)
- Rotina — [Interação](../../../../scripts/ViridianGym.asm#L207).

<a id="viridian-gym-viridiangymcooltrainerm1text"></a>
<a id="viridian-gym-viridiangymcooltrainerm1battletext"></a>
<a id="viridian-gym-viridiangymcooltrainerm1endbattletext"></a>
<a id="viridian-gym-viridiangymcooltrainerm1afterbattletext"></a>
#### [Treinador (masculino)](../../../../data/maps/objects/ViridianGym.asm#L3)

- Sprite — [Treinador (masculino)](../../../../data/maps/objects/ViridianGym.asm#L25).
- Posição — (12, 7).
- Equipe — Sandslash niv. 39, Dugtrio niv. 39. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Heh! You must be running out of steam by now!”* · [Texto](../../../../text/ViridianGym.asm#L87)
- Ao terminar a batalha — *“I ran out of gas!”* · [Texto](../../../../text/ViridianGym.asm#L93)
- Após a batalha — *“You need power to keep up with our GYM LEADER!”* · [Texto](../../../../text/ViridianGym.asm#L98)
- Rotina — [Interação](../../../../scripts/ViridianGym.asm#L279).

<a id="viridian-gym-viridiangymhiker1text"></a>
<a id="viridian-gym-viridiangymhiker1battletext"></a>
<a id="viridian-gym-viridiangymhiker1endbattletext"></a>
<a id="viridian-gym-viridiangymhiker1afterbattletext"></a>
#### [Montanhista](../../../../data/maps/objects/ViridianGym.asm#L4)

- Sprite — [Montanhista](../../../../data/maps/objects/ViridianGym.asm#L26).
- Posição — (11, 11).
- Equipe — Machop niv. 40, Machoke niv. 40. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Rrrroar! I'm working myself into a rage!”* · [Texto](../../../../text/ViridianGym.asm#L104)
- Ao terminar a batalha — *“Wargh!”* · [Texto](../../../../text/ViridianGym.asm#L110)
- Após a batalha — *“I'm still not worthy!”* · [Texto](../../../../text/ViridianGym.asm#L114)
- Rotina — [Interação](../../../../scripts/ViridianGym.asm#L297).

<a id="viridian-gym-viridiangymrocker1text"></a>
<a id="viridian-gym-viridiangymrocker1battletext"></a>
<a id="viridian-gym-viridiangymrocker1endbattletext"></a>
<a id="viridian-gym-viridiangymrocker1afterbattletext"></a>
#### [Roqueiro](../../../../data/maps/objects/ViridianGym.asm#L5)

- Sprite — [Roqueiro](../../../../data/maps/objects/ViridianGym.asm#L27).
- Posição — (10, 7).
- Equipe — Rhyhorn niv. 43. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Pokémon and I, we make wonderful music together!”* · [Texto](../../../../text/ViridianGym.asm#L119)
- Ao terminar a batalha — *“You are in perfect harmony!”* · [Texto](../../../../text/ViridianGym.asm#L125)
- Após a batalha — *“Do you know the identity of our GYM LEADER?”* · [Texto](../../../../text/ViridianGym.asm#L130)
- Rotina — [Interação](../../../../scripts/ViridianGym.asm#L315).

<a id="viridian-gym-viridiangymhiker2text"></a>
<a id="viridian-gym-viridiangymhiker2battletext"></a>
<a id="viridian-gym-viridiangymhiker2endbattletext"></a>
<a id="viridian-gym-viridiangymhiker2afterbattletext"></a>
#### [Montanhista](../../../../data/maps/objects/ViridianGym.asm#L6)

- Sprite — [Montanhista](../../../../data/maps/objects/ViridianGym.asm#L28).
- Posição — (3, 7).
- Equipe — Machoke niv. 43. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Karate is the ultimate form of martial arts!”* · [Texto](../../../../text/ViridianGym.asm#L136)
- Ao terminar a batalha — *“Atcho!”* · [Texto](../../../../text/ViridianGym.asm#L142)
- Após a batalha — *“If my Pokémon were as good at Karate as I...”* · [Texto](../../../../text/ViridianGym.asm#L146)
- Rotina — [Interação](../../../../scripts/ViridianGym.asm#L333).

<a id="viridian-gym-viridiangymcooltrainerm2text"></a>
<a id="viridian-gym-viridiangymcooltrainerm2battletext"></a>
<a id="viridian-gym-viridiangymcooltrainerm2endbattletext"></a>
<a id="viridian-gym-viridiangymcooltrainerm2afterbattletext"></a>
#### [Treinador (masculino)](../../../../data/maps/objects/ViridianGym.asm#L7)

- Sprite — [Treinador (masculino)](../../../../data/maps/objects/ViridianGym.asm#L29).
- Posição — (13, 5).
- Equipe — Rhyhorn niv. 43. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“The truly talented win with style!”* · [Texto](../../../../text/ViridianGym.asm#L152)
- Ao terminar a batalha — *“I lost my grip!”* · [Texto](../../../../text/ViridianGym.asm#L157)
- Após a batalha — *“The LEADER will scold me!”* · [Texto](../../../../text/ViridianGym.asm#L162)
- Rotina — [Interação](../../../../scripts/ViridianGym.asm#L351).

<a id="viridian-gym-viridiangymhiker3text"></a>
<a id="viridian-gym-viridiangymhiker3battletext"></a>
<a id="viridian-gym-viridiangymhiker3endbattletext"></a>
<a id="viridian-gym-viridiangymhiker3afterbattletext"></a>
#### [Montanhista](../../../../data/maps/objects/ViridianGym.asm#L8)

- Sprite — [Montanhista](../../../../data/maps/objects/ViridianGym.asm#L30).
- Posição — (10, 1).
- Equipe — Machoke niv. 38, Machop niv. 38, Machoke niv. 38. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“I'm the KARATE KING! Your fate rests with me!”* · [Texto](../../../../text/ViridianGym.asm#L167)
- Ao terminar a batalha — *“Ayah!”* · [Texto](../../../../text/ViridianGym.asm#L173)
- Após a batalha — *“Pokémon LEAGUE? You? Don't get cocky!”* · [Texto](../../../../text/ViridianGym.asm#L177)
- Rotina — [Interação](../../../../scripts/ViridianGym.asm#L369).

<a id="viridian-gym-viridiangymrocker2text"></a>
<a id="viridian-gym-viridiangymrocker2battletext"></a>
<a id="viridian-gym-viridiangymrocker2endbattletext"></a>
<a id="viridian-gym-viridiangymrocker2afterbattletext"></a>
#### [Roqueiro](../../../../data/maps/objects/ViridianGym.asm#L9)

- Sprite — [Roqueiro](../../../../data/maps/objects/ViridianGym.asm#L31).
- Posição — (2, 16).
- Equipe — Arbok niv. 39, Tauros niv. 39. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Your Pokémon will cower at the crack of my whip!”* · [Texto](../../../../text/ViridianGym.asm#L183)
- Ao terminar a batalha — *“Yowch! Whiplash!”* · [Texto](../../../../text/ViridianGym.asm#L189)
- Após a batalha — *“Wait! I was just careless!”* · [Texto](../../../../text/ViridianGym.asm#L194)
- Rotina — [Interação](../../../../scripts/ViridianGym.asm#L387).

<a id="viridian-gym-viridiangymcooltrainerm3text"></a>
<a id="viridian-gym-viridiangymcooltrainerm3battletext"></a>
<a id="viridian-gym-viridiangymcooltrainerm3endbattletext"></a>
<a id="viridian-gym-viridiangymcooltrainerm3afterbattletext"></a>
#### [Treinador (masculino)](../../../../data/maps/objects/ViridianGym.asm#L10)

- Sprite — [Treinador (masculino)](../../../../data/maps/objects/ViridianGym.asm#L32).
- Posição — (6, 5).
- Equipe — Nidorino niv. 39, Nidoking niv. 39. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“VIRIDIAN GYM was closed for a long time, but now our LEADER is back!”* · [Texto](../../../../text/ViridianGym.asm#L199)
- Ao terminar a batalha — *“I was beaten?”* · [Texto](../../../../text/ViridianGym.asm#L206)
- Após a batalha — *“You can go on to Pokémon LEAGUE only by defeating our GYM LEADER!”* · [Texto](../../../../text/ViridianGym.asm#L211)
- Rotina — [Interação](../../../../scripts/ViridianGym.asm#L405).

<a id="viridian-gym-viridiangymgymguidetext"></a>
<a id="viridian-gym-viridiangymguideprebattletext"></a>
<a id="viridian-gym-viridiangymguidepostbattletext"></a>
#### [Guia do ginásio](../../../../data/maps/objects/ViridianGym.asm#L11)

- Sprite — [Guia do ginásio](../../../../data/maps/objects/ViridianGym.asm#L33).
- Posição — (16, 15).
- Antes da batalha — *“Yo! Champ in making! Even I don't know VIRIDIAN LEADER's identity! This will be the toughest of all the GYM LEADERs! I heard that the trainers here like ground-type Pokémon!”* · [Texto](../../../../text/ViridianGym.asm#L218)
- Antes da batalha — *“Blow me away! GIOVANNI was the GYM LEADER here?”* · [Texto](../../../../text/ViridianGym.asm#L236)
- Rotina — [Interação](../../../../scripts/ViridianGym.asm#L423).

#### [Item no chão](../../../../data/maps/objects/ViridianGym.asm#L12)

- Sprite — [Poké Ball](../../../../data/maps/objects/ViridianGym.asm#L34).
- Posição — (16, 9).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Revive.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

### Interações ocultas e cenário

#### Estátua do ginásio

- Posição — (15, 15), (18, 15).
- [Declaração](../../../../data/events/hidden_events.asm#L356) · [Rotina](../../../../engine/events/hidden_events/gym_statues.asm#L1).
- Ação — A mensagem muda após obter a insígnia.
- *“Pokémon GYM LEADER: <br>WINNING TRAINERS: &lt;RIVAL&gt;”* · [Texto](../../../../data/text/text_2.asm#L142)
- *“Pokémon GYM LEADER: <br>WINNING TRAINERS: &lt;RIVAL&gt; &lt;PLAYER&gt;”* · [Texto](../../../../data/text/text_2.asm#L154)

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Desconfiança e silêncio.
**Eventos de referência** — Yellow: ginásio fechado no início. Hack: base da Rocket e confronto com Giovanni; Blue assume após a Liga.
**Referências narrativas** — [02-viridian-pewter](../acts/02-viridian-pewter.md) · [10-viridian-gym](../acts/10-viridian-gym.md).
**Conhecimento local** — Moradores observam entradas e saídas sem conhecer o projeto de Giovanni.
**Continuidade** — Mt. Moon mostra o que a organização procura; a volta ao ginásio revela quem o controla.

- [Jovem treinador](../../../../data/maps/objects/ViridianCity.asm#L30) · Interação existente · [Texto](../../../../text/ViridianCity.asm#L38) · [Rotina](../../../../scripts/ViridianCity.asm#L277). “O ginásio continua fechado. Mesmo assim, vi gente entrando pela porta da frente.”

- [Garota](../../../../data/maps/objects/ViridianCity.asm#L33) · Interação existente · [Texto](../../../../text/ViridianCity.asm#L82) · [Rotina](../../../../scripts/ViridianCity.asm#L292). “Carregavam caixas cobertas. Perguntei pelo líder e ninguém respondeu.”

**Exibição** — As falas sobre caixas são rumores anteriores à revelação de Giovanni. Após a Liga, revisar para refletir Blue como líder. Variantes dependem de eventos da hack.

### Variantes por progresso

- **Após a primeira Liga, com Blue no ginásio** · [Jovem treinador](../../../../data/maps/objects/ViridianCity.asm#L30) — “O ginásio voltou a receber desafios. Ouvi dizer que Blue assumiu o lugar.”

Propostas de exibição. As variantes locais usam a interação vinculada; as cenas planejadas dependem dos eventos da hack. Confirmar a presença antes de implementar.

### Expansão de diálogos

Condições narrativas — Os relatos de entradas no ginásio cabem antes da revelação de Giovanni. Após a primeira Liga, usar a variante de Blue. Preservar os testes de acesso ao ginásio.

Propostas adicionais para objetos existentes. Preservar as ações, condições e informações funcionais da rotina original. O trecho proposto substitui a fala de ambientação ou pode ser inserido no ponto indicado após a preservação das mensagens obrigatórias.

- [Treinador (masculino)](../../../../data/maps/objects/ViridianGym.asm#L25) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/ViridianGym.asm#L98) · [Rotina](../../../../scripts/ViridianGym.asm#L279). “Atrás do escudo, espero o adversário decidir para onde vai. Você demorou a encontrar meu parceiro.”
  - Original catalogado — `You need power to keep up with our GYM LEADER!`.
  - Exibição — Interação existente em ViridianGym. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Apostador](../../../../data/maps/objects/ViridianCity.asm#L31) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/ViridianCity.asm#L49) · [Rotina](../../../../scripts/ViridianCity.asm#L282). “No ginásio fechado, ouvi passos no piso de cima. O cartaz da porta continua sem nome.”
  - Original catalogado — `This Pokémon GYM is always closed. I wonder who the LEADER is?`.
  - Exibição — Interação existente em ViridianCity. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Brunette Girl](../../../../data/maps/objects/ViridianSchoolHouse.asm#L16) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/ViridianSchoolHouse.asm#L1) · [Rotina](../../../../scripts/ViridianSchoolHouse.asm#L11). “Estou tentando decorar o que cada espécie aprende. A professora sempre manda conferir o quadro.”
  - Original catalogado — `Whew! I'm trying to memorize all my notes.`.
  - Exibição — Interação existente em ViridianSchoolHouse. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Jovem treinador](../../../../data/maps/objects/ViridianMart.asm#L17) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/ViridianMart.asm#L23) · [Rotina](../../../../scripts/ViridianMart.asm#L105). “A loja voltou a receber itens. Hoje procurei uma Parlyz Heal para a viagem.”
  - Original catalogado — `This shop sells a lot of PARLYZ HEALs.`.
  - Exibição — Interação existente em ViridianMart. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cavalheiro](../../../../data/maps/objects/ViridianPokecenter.asm#L19) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/ViridianPokecenter.asm#L1) · [Rotina](../../../../scripts/ViridianPokecenter.asm#L16). “Aquele PC do Centro permite acessar seus itens. A recepcionista me mostrou onde fica.”
  - Original catalogado — `You can use that PC in the corner. The receptionist told me. So kind!`.
  - Exibição — Interação existente em ViridianPokecenter. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Menina](../../../../data/maps/objects/ViridianNicknameHouse.asm#L18) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/ViridianNicknameHouse.asm#L11) · [Rotina](../../../../scripts/ViridianNicknameHouse.asm#L15). “Meu pai gosta de dar apelidos. Às vezes escolhe um antes de descobrir a espécie.”
  - Original catalogado — `My Daddy loves Pokémon too.`.
  - Exibição — Interação existente em ViridianNicknameHouse. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Montanhista](../../../../data/maps/objects/ViridianGym.asm#L26) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/ViridianGym.asm#L114) · [Rotina](../../../../scripts/ViridianGym.asm#L297). “Atrás daquela parede, meu parceiro espera o adversário escolher por onde passar.”
  - Original catalogado — `I'm still not worthy!`.
  - Exibição — Interação existente em ViridianGym. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Jovem treinador](../../../../data/maps/objects/ViridianCity.asm#L32) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/ViridianCity.asm#L62) · [Rotina](../../../../scripts/ViridianCity.asm#L287). “Há dois tipos de Pokémon parecidos com lagartas por aqui. Olhe a cabeça para distinguir os dois.”
  - Original catalogado — `You want to know about the 2 kinds of caterpillar Pokémon?`.
  - Exibição — Interação existente em ViridianCity. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Treinadora](../../../../data/maps/objects/ViridianSchoolHouse.asm#L17) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/ViridianSchoolHouse.asm#L14) · [Rotina](../../../../scripts/ViridianSchoolHouse.asm#L15). “O quadro mostra a diferença entre ganhar experiência e subir de nível. Confira a última linha.”
  - Original catalogado — `Okay! Be sure to read the blackboard carefully!`.
  - Exibição — Interação existente em ViridianSchoolHouse. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Treinador (masculino)](../../../../data/maps/objects/ViridianMart.asm#L18) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/ViridianMart.asm#L29) · [Rotina](../../../../scripts/ViridianMart.asm#L109). “Vim buscar Potion para a estrada. Sempre separo uma para o parceiro que anda à frente.”
  - Original catalogado — `The shop finally has some POTIONs in stock.`.
  - Exibição — Interação existente em ViridianMart. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Treinador (masculino)](../../../../data/maps/objects/ViridianPokecenter.asm#L20) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/ViridianPokecenter.asm#L9) · [Rotina](../../../../scripts/ViridianPokecenter.asm#L20). “Nos Centros Pokémon, recuperar a equipe não custa nada. Eu devia ter parado no último.”
  - Original catalogado — `There's a Pokémon CENTER in every town ahead. They don't charge any money either!`.
  - Exibição — Interação existente em ViridianPokecenter. Manter as condições originais; conferir o ponto de inserção na rotina.
