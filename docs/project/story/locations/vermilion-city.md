# Vermilion City

## Descrição

Cidade portuária com ginásio, Clube Pokémon e doca do SS Anne.

## Construções

7 prédios com entrada, além da doca. A contagem considera destinos com entrada no mapa; fachadas decorativas podem existir sem interior acessível. Consulte os acessos abaixo para as coordenadas.


## Atos relacionados

- [Ato 05-vermilion](../acts/05-vermilion.md)

## Explicação sobre HMs em Vermilion

> Once a Pokémon
> learns an HM, the
> technique can't
> be replaced.
>
> Better think care-
> fully before you
> teach HM moves.

[Fonte](../../../../data/text/text_6.asm) · [Interação](../../../../scripts/VermilionTradeHouse.asm).

## Encontros especiais

### Caminhão da doca

A interação com o caminhão verifica se Mew já foi enfrentado ou consta como capturado. O encontro é iniciado pelo evento oculto da doca. A condição narrativa de vitória contra Giovanni em Celadon permanece registrada no Ato VII e nas notas de implementação.

[Evento da doca](../../../../scripts/VermilionDock.asm) · [Notas da hack](../implementation-notes.md).

<a id="vermilion-city"></a>
## Vermilion City

Mapa — [Objetos e entradas](../../../../data/maps/objects/VermilionCity.asm). · [Cabeçalho](../../../../data/maps/headers/VermilionCity.asm) · [Script do mapa](../../../../scripts/VermilionCity.asm)

### Acessos

- Norte — [Route 6](routes/route-06.md#route-6).
- Leste — [Route 11](routes/route-11.md#route-11).
- (11, 3) → [Vermilion Pokecenter](vermilion-city.md#vermilion-pokecenter) · entrada 1.
- (9, 13) → [Pokemon Fan Club](vermilion-city.md#pokemon-fan-club) · entrada 1.
- (23, 13) → [Vermilion Mart](vermilion-city.md#vermilion-mart) · entrada 1.
- (12, 19) → [Vermilion Gym](vermilion-city.md#vermilion-gym) · entrada 1.
- (23, 19) → [Vermilion Pidgey House](vermilion-city.md#vermilion-pidgey-house) · entrada 1.
- (18, 31) → [Vermilion Dock](vermilion-city.md#vermilion-dock) · entrada 1.
- (19, 31) → [Vermilion Dock](vermilion-city.md#vermilion-dock) · entrada 1.
- (15, 13) → [Vermilion Trade House](vermilion-city.md#vermilion-trade-house) · entrada 1.
- (7, 3) → [Vermilion Old Rod House](vermilion-city.md#vermilion-old-rod-house) · entrada 1.

### NPCs e objetos

<a id="vermilion-city-vermilioncitybeautytext"></a>
#### [Treinadora](../../../../data/maps/objects/VermilionCity.asm#L2)

- Sprite — [Treinadora](../../../../data/maps/objects/VermilionCity.asm#L34).
- Posição — (19, 7).
- Movimento — Horizontal.
- Diálogo — *“We're careful about pollution! We've heard GRIMER multiplies in toxic sludge!”* · [Texto](../../../../text/VermilionCity.asm#L1)
- Rotina — [Interação](../../../../scripts/VermilionCity.asm#L153).

<a id="vermilion-city-vermilioncitygambler1text"></a>
#### [Apostador](../../../../data/maps/objects/VermilionCity.asm#L3)

- Sprite — [Apostador](../../../../data/maps/objects/VermilionCity.asm#L35).
- Posição — (14, 6).
- Diálogo — *“Did you see S.S. ANNE moored in the harbor?”* · [Texto](../../../../text/VermilionCity.asm#L10)
- Diálogo — *“So, S.S.ANNE has departed! She'll be back in about a year.”* · [Texto](../../../../text/VermilionCity.asm#L16)
- Rotina — [Interação](../../../../scripts/VermilionCity.asm#L157).

<a id="vermilion-city-vermilioncitysailor1text"></a>
#### [Marinheiro](../../../../data/maps/objects/VermilionCity.asm#L4)

- Sprite — [Marinheiro](../../../../data/maps/objects/VermilionCity.asm#L36).
- Posição — (19, 30).
- Diálogo — *“Welcome to S.S. ANNE!”* · [Texto](../../../../text/VermilionCity.asm#L24)
- Diálogo — *“Welcome to S.S. ANNE! Excuse me, do you have a ticket?”* · [Texto](../../../../text/VermilionCity.asm#L29)
- Diálogo — *“&lt;PLAYER&gt; flashed the S.S.TICKET! Great! Welcome to S.S.ANNE!”* · [Texto](../../../../text/VermilionCity.asm#L37)
- Diálogo — *“&lt;PLAYER&gt; doesn't have the needed S.S.TICKET. Sorry! You need a ticket to get aboard.”* · [Texto](../../../../text/VermilionCity.asm#L45)
- Diálogo — *“The ship set sail.”* · [Texto](../../../../text/VermilionCity.asm#L56)
- Rotina — [Interação](../../../../scripts/VermilionCity.asm#L178).

<a id="vermilion-city-vermilioncitygambler2text"></a>
#### [Apostador](../../../../data/maps/objects/VermilionCity.asm#L5)

- Sprite — [Apostador](../../../../data/maps/objects/VermilionCity.asm#L37).
- Posição — (30, 7).
- Diálogo — *“I'm putting up a building on this plot of land. My Pokémon is tamping the land.”* · [Texto](../../../../text/VermilionCity.asm#L60)
- Rotina — [Interação](../../../../scripts/VermilionCity.asm#L240).

<a id="vermilion-city-vermilioncitymachoptext"></a>
#### [Pokémon](../../../../data/maps/objects/VermilionCity.asm#L6)

- Sprite — [Pokémon](../../../../data/maps/objects/VermilionCity.asm#L38).
- Posição — (29, 9).
- Movimento — Vertical.
- Diálogo — *“MACHOP: Guoh! Gogogoh!”* · [Texto](../../../../text/VermilionCity.asm#L69)
- Diálogo — *“A MACHOP is stomping the land flat.”* · [Texto](../../../../text/VermilionCity.asm#L74)
- Rotina — [Interação](../../../../scripts/VermilionCity.asm#L244).

<a id="vermilion-city-vermilioncitysailor2text"></a>
#### [Marinheiro](../../../../data/maps/objects/VermilionCity.asm#L7)

- Sprite — [Marinheiro](../../../../data/maps/objects/VermilionCity.asm#L39).
- Posição — (25, 27).
- Movimento — Horizontal.
- Diálogo — *“S.S.ANNE is a famous luxury cruise ship. We visit VERMILION once a year.”* · [Texto](../../../../text/VermilionCity.asm#L82)
- Rotina — [Interação](../../../../scripts/VermilionCity.asm#L257).

<a id="vermilion-city-vermilioncityofficerjennytext"></a>
#### [Officer Jenny](../../../../data/maps/objects/VermilionCity.asm#L8)

- Sprite — [Officer Jenny](../../../../data/maps/objects/VermilionCity.asm#L40).
- Posição — (19, 15).
- Diálogo — *“I just caught a SQUIRTLE that was always getting into mischief. I think it needs a good trainer to set it straight.”* · [Texto](../../../../text/VermilionCity.asm#L91)
- Diálogo — *“You have the THUNDERBADGE!? You must be a good trainer! I just caught a SQUIRTLE that was always getting into mischief. Would you take good care of it?”* · [Texto](../../../../text/VermilionCity.asm#L102)
- Diálogo — *“OK! Please treat SQUIRTLE right!”* · [Texto](../../../../text/VermilionCity.asm#L118)
- Diálogo — *“Oh... What am I to do now?”* · [Texto](../../../../text/VermilionCity.asm#L123)
- Diálogo — *“How is SQUIRTLE doing?”* · [Texto](../../../../text/VermilionCity.asm#L128)
- Rotina — [Interação](../../../../scripts/VermilionCity.asm#L286).

### Placas e cenário

<a id="vermilion-city-vermilioncitysigntext"></a>
#### [Placa](../../../../data/maps/objects/VermilionCity.asm#L25)

- Posição — (27, 3).
- Diálogo — *“VERMILION CITY The Port of Exquisite Sunsets”* · [Texto](../../../../text/VermilionCity.asm#L133)
- Rotina — [Interação](../../../../scripts/VermilionCity.asm#L261).

<a id="vermilion-city-vermilioncitynoticesigntext"></a>
#### [Placa — Notice](../../../../data/maps/objects/VermilionCity.asm#L26)

- Posição — (37, 13).
- Diálogo — *“NOTICE! ROUTE 12 may be blocked off by a sleeping Pokémon. Detour through ROCK TUNNEL to LAVENDER TOWN. VERMILION POLICE”* · [Texto](../../../../text/VermilionCity.asm#L139)
- Rotina — [Interação](../../../../scripts/VermilionCity.asm#L266).

#### [Placa — Mart](../../../../data/maps/objects/VermilionCity.asm#L27)

- Posição — (24, 13).
- Interação — [MartSignText](shared-interactions.md#compartilhada-martsigntext).

#### [Placa — Pokecenter](../../../../data/maps/objects/VermilionCity.asm#L28)

- Posição — (12, 3).
- Interação — [PokeCenterSignText](shared-interactions.md#compartilhada-pokecentersigntext).

<a id="vermilion-city-vermilioncitypokemonfanclubsigntext"></a>
#### [Placa — Club](../../../../data/maps/objects/VermilionCity.asm#L29)

- Posição — (7, 13).
- Diálogo — *“Pokémon FAN CLUB All Pokémon fans welcome!”* · [Texto](../../../../text/VermilionCity.asm#L153)
- Rotina — [Interação](../../../../scripts/VermilionCity.asm#L271).

<a id="vermilion-city-vermilioncitygymsigntext"></a>
#### [Placa — Gym](../../../../data/maps/objects/VermilionCity.asm#L30)

- Posição — (7, 19).
- Diálogo — *“VERMILION CITY Pokémon GYM LEADER: LT.SURGE The Lightning Unovan!”* · [Texto](../../../../text/VermilionCity.asm#L159)
- Rotina — [Interação](../../../../scripts/VermilionCity.asm#L276).

<a id="vermilion-city-vermilioncityharborsigntext"></a>
#### [Placa — Harbor](../../../../data/maps/objects/VermilionCity.asm#L31)

- Posição — (29, 15).
- Diálogo — *“VERMILION HARBOR”* · [Texto](../../../../text/VermilionCity.asm#L168)
- Rotina — [Interação](../../../../scripts/VermilionCity.asm#L281).


### Interações ocultas e cenário

#### Item oculto — Max Ether

- Posição — (14, 11).
- [Declaração](../../../../data/events/hidden_events.asm#L418).
- Ação — Pode ser recolhido ao interagir com o cenário.

### Encontros selvagens

#### Super Rod
Distribuição após a fisgada.
[Tabela](../../../../data/wild/super_rod.asm) · [Seleção](../../../../engine/items/super_rod.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Tentacool | 10, 15, 20 | 229/256 (89,45%) |
| Horsea | 5 | 27/256 (10,55%) |

<a id="vermilion-pokecenter"></a>
## Vermilion Pokecenter

Mapa — [Objetos e entradas](../../../../data/maps/objects/VermilionPokecenter.asm). · [Cabeçalho](../../../../data/maps/headers/VermilionPokecenter.asm) · [Script do mapa](../../../../scripts/VermilionPokecenter.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 1.
- (4, 7) → mapa de origem · entrada 1.

### NPCs e objetos

<a id="vermilion-pokecenter-vermilionpokecenternursetext"></a>
#### [Enfermeira](../../../../data/maps/objects/VermilionPokecenter.asm#L2)

- Sprite — [Enfermeira](../../../../data/maps/objects/VermilionPokecenter.asm#L18).
- Posição — (3, 1).
- Rotina — [Interação](../../../../scripts/VermilionPokecenter.asm#L13).

<a id="vermilion-pokecenter-vermilionpokecenterfishinggurutext"></a>
#### [Mestre da pesca](../../../../data/maps/objects/VermilionPokecenter.asm#L3)

- Sprite — [Mestre da pesca](../../../../data/maps/objects/VermilionPokecenter.asm#L19).
- Posição — (10, 5).
- Diálogo — *“Even if they are the same level, Pokémon can have very different abilities. A Pokémon raised by a trainer is stronger than one in the wild.”* · [Texto](../../../../text/VermilionPokecenter.asm#L1)
- Rotina — [Interação](../../../../scripts/VermilionPokecenter.asm#L16).

<a id="vermilion-pokecenter-vermilionpokecentersailortext"></a>
#### [Marinheiro](../../../../data/maps/objects/VermilionPokecenter.asm#L4)

- Sprite — [Marinheiro](../../../../data/maps/objects/VermilionPokecenter.asm#L20).
- Posição — (5, 4).
- Diálogo — *“My Pokémon was poisoned! It fainted while we were walking!”* · [Texto](../../../../text/VermilionPokecenter.asm#L14)
- Rotina — [Interação](../../../../scripts/VermilionPokecenter.asm#L20).

<a id="vermilion-pokecenter-vermilionpokecenterlinkreceptionisttext"></a>
#### [Recepcionista de conexão](../../../../data/maps/objects/VermilionPokecenter.asm#L5)

- Sprite — [Recepcionista de conexão](../../../../data/maps/objects/VermilionPokecenter.asm#L21).
- Posição — (11, 2).
- Rotina — [Interação](../../../../scripts/VermilionPokecenter.asm#L24).

<a id="vermilion-pokecenter-vermilionpokecenterchanseytext"></a>
#### [Chansey](../../../../data/maps/objects/VermilionPokecenter.asm#L6)

- Sprite — [Chansey](../../../../data/maps/objects/VermilionPokecenter.asm#L22).
- Posição — (4, 1).
- Rotina — [Interação](../../../../scripts/VermilionPokecenter.asm#L27).


### Interações ocultas e cenário

#### Computador do Centro Pokémon

- Posição — (13, 3).
- [Declaração](../../../../data/events/hidden_events.asm#L430) · [Rotina](../../../../engine/events/hidden_events/pokecenter_pc.asm#L1).
- Ação — Abre o menu do computador.

#### Pessoa no banco

- Posição — (0, 4).
- [Declaração](../../../../data/events/hidden_events.asm#L431) · [Rotina](../../../../engine/events/hidden_events/bench_guys.asm#L1).
- Ação — Fala ao interagir pelo lado indicado.
- *“It is true that a higher level Pokémon will be more powerful...<br>But, all Pokémon will have weak points against specific types.<br>So, there is no universally strong Pokémon.”* · [Texto](../../../../data/text/text_2.asm#L230)

<a id="pokemon-fan-club"></a>
## Pokémon Fan Club

Mapa — [Objetos e entradas](../../../../data/maps/objects/PokemonFanClub.asm). · [Cabeçalho](../../../../data/maps/headers/PokemonFanClub.asm) · [Script do mapa](../../../../scripts/PokemonFanClub.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 2.
- (3, 7) → mapa de origem · entrada 2.

### NPCs e objetos

<a id="pokemon-fan-club-pokemonfanclubclefairyfantext"></a>
#### [Pescador](../../../../data/maps/objects/PokemonFanClub.asm#L2)

- Sprite — [Pescador](../../../../data/maps/objects/PokemonFanClub.asm#L19).
- Posição — (6, 3).
- Diálogo — *“Won't you admire my CLEFAIRY's adorable tail?”* · [Texto](../../../../text/PokemonFanClub.asm#L1)
- Diálogo — *“Humph! My CLEFAIRY is twice as cute as that one!”* · [Texto](../../../../text/PokemonFanClub.asm#L7)
- Diálogo — *“Our CHAIRMAN's new hobby is taking Pokémon photos. He gave me a nice PRINT of my cute CLEFAIRY.”* · [Texto](../../../../text/PokemonFanClub.asm#L13)
- Rotina — [Interação](../../../../scripts/PokemonFanClub.asm#L82).

<a id="pokemon-fan-club-pokemonfanclubseelfantext"></a>
#### [Garota](../../../../data/maps/objects/PokemonFanClub.asm#L3)

- Sprite — [Garota](../../../../data/maps/objects/PokemonFanClub.asm#L20).
- Posição — (1, 3).
- Diálogo — *“I just love my SEEL! It squeals when I hug it!”* · [Texto](../../../../text/PokemonFanClub.asm#L23)
- Diálogo — *“Oh dear! My SEEL is far more attractive!”* · [Texto](../../../../text/PokemonFanClub.asm#L31)
- Diálogo — *“I'm going to hook up the cable to get a photo PRINT of my SEEL!”* · [Texto](../../../../text/PokemonFanClub.asm#L38)
- Rotina — [Interação](../../../../scripts/PokemonFanClub.asm#L116).

<a id="pokemon-fan-club-pokemonfanclubclefairytext"></a>
#### [Clefairy](../../../../data/maps/objects/PokemonFanClub.asm#L4)

- Sprite — [Clefairy](../../../../data/maps/objects/PokemonFanClub.asm#L21).
- Posição — (6, 4).
- Diálogo — *“CLEFAIRY: Pippii!”* · [Texto](../../../../text/PokemonFanClub.asm#L45)
- Rotina — [Interação](../../../../scripts/PokemonFanClub.asm#L150).

<a id="pokemon-fan-club-pokemonfanclubseeltext"></a>
#### [Seel](../../../../data/maps/objects/PokemonFanClub.asm#L5)

- Sprite — [Seel](../../../../data/maps/objects/PokemonFanClub.asm#L22).
- Posição — (1, 4).
- Diálogo — *“SEEL: Kyuoo!”* · [Texto](../../../../text/PokemonFanClub.asm#L49)
- Rotina — [Interação](../../../../scripts/PokemonFanClub.asm#L163).

<a id="pokemon-fan-club-pokemonfanclubchairmantext"></a>
#### [Cavalheiro](../../../../data/maps/objects/PokemonFanClub.asm#L6)

- Sprite — [Cavalheiro](../../../../data/maps/objects/PokemonFanClub.asm#L23).
- Posição — (3, 1).
- Diálogo — *“I chair the Pokémon Fan Club! I have more than 100 Pokémon. I love them all! I'm very fussy when it comes to Pokémon! So... Did you come to hear me brag about my Pokémon?”* · [Texto](../../../../text/PokemonFanClub.asm#L53)
- Diálogo — *“Good! Then listen up! My favorite RAPIDASH... It...cute... lovely...smart... plus...amazing... you think so?... oh yes...it... stunning... kindly... love it! Hug it...when... sleeping...warm and cuddly... spectacular... ravishing... ...Oops! Look at the time! I kept you too long! Thanks for hearing me out! I want you to have this!”* · [Texto](../../../../text/PokemonFanClub.asm#L72)
- Ao receber — *“&lt;PLAYER&gt; received a [wStringBuffer] !”* · [Texto](../../../../text/PokemonFanClub.asm#L102)
- Diálogo — *“Exchange that for a BICYCLE! Don't worry, my FEAROW will FLY me anywhere! So, I don't need a BICYCLE! I hope you like cycling!”* · [Texto](../../../../text/PokemonFanClub.asm#L109)
- Diálogo — *“Oh. Come back when you want to hear my story!”* · [Texto](../../../../text/PokemonFanClub.asm#L126)
- Diálogo — *“Hello, &lt;PLAYER&gt;! Did you come see me about my Pokémon again? No? Too bad!”* · [Texto](../../../../text/PokemonFanClub.asm#L132)
- Sem espaço na mochila — *“Make room for this!”* · [Texto](../../../../text/PokemonFanClub.asm#L142)
- Diálogo — *“Hi there, &lt;PLAYER&gt;! Have you seen my Pokémon photos? I have them framed up on that wall. Ah, I know! Would you like me to take a photo of your Pokémon?”* · [Texto](../../../../text/PokemonFanClub.asm#L147)
- Diálogo — *“No? That's really disappointing.”* · [Texto](../../../../text/PokemonFanClub.asm#L162)
- Diálogo — *“OK, I'm done.”* · [Texto](../../../../text/PokemonFanClub.asm#L167)
- Diálogo — *“Maybe we won't PRINT this now.”* · [Texto](../../../../text/PokemonFanClub.asm#L171)
- Rotina — [Interação](../../../../scripts/PokemonFanClub.asm#L176).

<a id="pokemon-fan-club-pokemonfanclubreceptionisttext"></a>
#### [Recepcionista de conexão](../../../../data/maps/objects/PokemonFanClub.asm#L7)

- Sprite — [Recepcionista de conexão](../../../../data/maps/objects/PokemonFanClub.asm#L24).
- Posição — (5, 1).
- Diálogo — *“Our CHAIRMAN is very vocal about Pokémon.”* · [Texto](../../../../text/PokemonFanClub.asm#L176)
- Rotina — [Interação](../../../../scripts/PokemonFanClub.asm#L302).


### Interações ocultas e cenário

#### Quadro do fã-clube

- Posição — (1, 0).
- [Declaração](../../../../data/events/hidden_events.asm#L435) · [Rotina](../../../../engine/events/hidden_events/fanclub_pictures.asm#L1).

#### Quadro do fã-clube

- Posição — (6, 0).
- [Declaração](../../../../data/events/hidden_events.asm#L436) · [Rotina](../../../../engine/events/hidden_events/fanclub_pictures.asm#L13).

<a id="vermilion-mart"></a>
## Vermilion Mart

Mapa — [Objetos e entradas](../../../../data/maps/objects/VermilionMart.asm). · [Cabeçalho](../../../../data/maps/headers/VermilionMart.asm) · [Script do mapa](../../../../scripts/VermilionMart.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 3.
- (4, 7) → mapa de origem · entrada 3.

### NPCs e objetos

#### [Atendente](../../../../data/maps/objects/VermilionMart.asm#L2)

- Sprite — [Atendente](../../../../data/maps/objects/VermilionMart.asm#L16).
- Posição — (0, 5).
- Interação — [VermilionMartClerkText](shared-interactions.md#compartilhada-vermilionmartclerktext)..

<a id="vermilion-mart-vermilionmartcooltrainermtext"></a>
#### [Treinador (masculino)](../../../../data/maps/objects/VermilionMart.asm#L3)

- Sprite — [Treinador (masculino)](../../../../data/maps/objects/VermilionMart.asm#L17).
- Posição — (5, 6).
- Diálogo — *“There are evil people who will use Pokémon for criminal acts. TEAM ROCKET traffics in rare Pokémon. They also abandon Pokémon that they consider not to be popular or useful.”* · [Texto](../../../../text/VermilionMart.asm#L1)
- Rotina — [Interação](../../../../scripts/VermilionMart.asm#L10).

<a id="vermilion-mart-vermilionmartcooltrainerftext"></a>
#### [Treinadora](../../../../data/maps/objects/VermilionMart.asm#L4)

- Sprite — [Treinadora](../../../../data/maps/objects/VermilionMart.asm#L18).
- Posição — (3, 3).
- Movimento — Horizontal.
- Diálogo — *“I think Pokémon can be good or evil. It depends on the trainer.”* · [Texto](../../../../text/VermilionMart.asm#L18)
- Rotina — [Interação](../../../../scripts/VermilionMart.asm#L14).

<a id="vermilion-gym"></a>
## Vermilion Gym

**Equipes de batalha:** [Lt. Surge](../teams/leaders/lt-surge.md).

Mapa — [Objetos e entradas](../../../../data/maps/objects/VermilionGym.asm). · [Cabeçalho](../../../../data/maps/headers/VermilionGym.asm) · [Script do mapa](../../../../scripts/VermilionGym.asm)

### Acessos

- (4, 17) → mapa de origem · entrada 4.
- (5, 17) → mapa de origem · entrada 4.

### NPCs e objetos

<a id="vermilion-gym-vermiliongymltsurgetext"></a>
<a id="vermilion-gym-vermiliongymltsurgethunderbadgeinfotext"></a>
<a id="vermilion-gym-vermiliongymltsurgereceivedtm24text"></a>
<a id="vermilion-gym-vermiliongymltsurgetm24noroomtext"></a>
<a id="vermilion-gym-vermiliongymltsurgereceivedthunderbadgetext"></a>
#### [Roqueiro](../../../../data/maps/objects/VermilionGym.asm#L2)

- Sprite — [Roqueiro](../../../../data/maps/objects/VermilionGym.asm#L18).
- Posição — (5, 1).
- Equipe — Raichu niv. 28. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Ao receber — *“Whoa! You're the real deal, kid! Fine then, take the THUNDERBADGE!”* · [Texto](../../../../text/VermilionGym.asm#L70)
- Antes da batalha — *“Ten-hut! Welcome to VERMILION GYM! Will you look at that, a pint-size challenger! Hahaha! You've got big and brassy nerves to take me on with your puny power! A Pokémon battle is war! I'll show you, civilian! I'll shock you into surrender!”* · [Texto](../../../../text/VermilionGym.asm#L1)
- Diálogo — *“A little word of advice, kid! Electricity is sure powerful! But, it's useless against ground- type Pokémon!”* · [Texto](../../../../text/VermilionGym.asm#L23)
- Diálogo — *“The THUNDERBADGE cranks up your Pokémon's SPEED! It also lets your Pokémon FLY any- time, kid! You're special, kid! Take this!”* · [Texto](../../../../text/VermilionGym.asm#L35)
- Ao receber — *“&lt;PLAYER&gt; received [wStringBuffer] !”* · [Texto](../../../../text/VermilionGym.asm#L48)
- Após receber o item — *“TM24 contains THUNDERBOLT! Teach it to an electric Pokémon!”* · [Texto](../../../../text/VermilionGym.asm#L55)
- Sem espaço na mochila — *“Yo kid, make room in your pack!”* · [Texto](../../../../text/VermilionGym.asm#L65)
- Rotina — [Interação](../../../../scripts/VermilionGym.asm#L114).

<a id="vermilion-gym-vermiliongymgentlemantext"></a>
<a id="vermilion-gym-vermiliongymgentlemanbattletext"></a>
<a id="vermilion-gym-vermiliongymgentlemanendbattletext"></a>
<a id="vermilion-gym-vermiliongymgentlemanafterbattletext"></a>
#### [Cavalheiro](../../../../data/maps/objects/VermilionGym.asm#L3)

- Sprite — [Cavalheiro](../../../../data/maps/objects/VermilionGym.asm#L19).
- Posição — (9, 6).
- Equipe — Voltorb niv. 22, Magnemite niv. 22. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“When I was in the Army, LT.SURGE was my strict CO!”* · [Texto](../../../../text/VermilionGym.asm#L80)
- Ao terminar a batalha — *“Stop! You're very good!”* · [Texto](../../../../text/VermilionGym.asm#L86)
- Após a batalha — *“The door won't open? LT.SURGE always was cautious!”* · [Texto](../../../../text/VermilionGym.asm#L91)
- Rotina — [Interação](../../../../scripts/VermilionGym.asm#L176).

<a id="vermilion-gym-vermiliongymsupernerdtext"></a>
<a id="vermilion-gym-vermiliongymsupernerdbattletext"></a>
<a id="vermilion-gym-vermiliongymsupernerdendbattletext"></a>
<a id="vermilion-gym-vermiliongymsupernerdafterbattletext"></a>
#### [Super Nerd](../../../../data/maps/objects/VermilionGym.asm#L4)

- Sprite — [Super Nerd](../../../../data/maps/objects/VermilionGym.asm#L20).
- Posição — (3, 8).
- Equipe — Voltorb niv. 20, Voltorb niv. 20, Voltorb niv. 20. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“I'm a lightweight, but I'm good with electricity!”* · [Texto](../../../../text/VermilionGym.asm#L99)
- Ao terminar a batalha — *“Fried!”* · [Texto](../../../../text/VermilionGym.asm#L105)
- Após a batalha — *“OK, I'll talk! LT.SURGE said he hid door switches inside something!”* · [Texto](../../../../text/VermilionGym.asm#L109)
- Rotina — [Interação](../../../../scripts/VermilionGym.asm#L194).

<a id="vermilion-gym-vermiliongymsailortext"></a>
<a id="vermilion-gym-vermiliongymsailorbattletext"></a>
<a id="vermilion-gym-vermiliongymsailorendbattletext"></a>
<a id="vermilion-gym-vermiliongymsailorafterbattletext"></a>
#### [Marinheiro](../../../../data/maps/objects/VermilionGym.asm#L5)

- Sprite — [Marinheiro](../../../../data/maps/objects/VermilionGym.asm#L21).
- Posição — (0, 10).
- Equipe — Magnemite niv. 24. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“This is no place for kids!”* · [Texto](../../../../text/VermilionGym.asm#L117)
- Ao terminar a batalha — *“Wow! Surprised me!”* · [Texto](../../../../text/VermilionGym.asm#L122)
- Após a batalha — *“LT.SURGE set up double locks! Here's a hint! When you open the 1st lock, the 2nd lock is right next to it!”* · [Texto](../../../../text/VermilionGym.asm#L127)
- Rotina — [Interação](../../../../scripts/VermilionGym.asm#L212).

<a id="vermilion-gym-vermiliongymgymguidetext"></a>
#### [Guia do ginásio](../../../../data/maps/objects/VermilionGym.asm#L6)

- Sprite — [Guia do ginásio](../../../../data/maps/objects/VermilionGym.asm#L22).
- Posição — (4, 14).
- Diálogo — *“Yo! Champ in making! LT.SURGE has a nickname. People refer to him as the Lightning Unovan! He's an expert on electric Pokémon! Birds and water Pokémon are at risk! Beware of paralysis too! LT.SURGE is very cautious! You'll have to break a code to get to him!”* · [Texto](../../../../text/VermilionGym.asm#L138)
- Diálogo — *“Whew! That match was electric!”* · [Texto](../../../../text/VermilionGym.asm#L164)
- Rotina — [Interação](../../../../scripts/VermilionGym.asm#L230).


### Interações ocultas e cenário

#### Estátua do ginásio

- Posição — (3, 14), (6, 14).
- [Declaração](../../../../data/events/hidden_events.asm#L440) · [Rotina](../../../../engine/events/hidden_events/gym_statues.asm#L1).
- Ação — A mensagem muda após obter a insígnia.
- *“Pokémon GYM LEADER: <br>WINNING TRAINERS: &lt;RIVAL&gt;”* · [Texto](../../../../data/text/text_2.asm#L142)
- *“Pokémon GYM LEADER: <br>WINNING TRAINERS: &lt;RIVAL&gt; &lt;PLAYER&gt;”* · [Texto](../../../../data/text/text_2.asm#L154)

#### Lixeira

- Posição — (6, 1).
- [Declaração](../../../../data/events/hidden_events.asm#L442) · [Rotina](../../../../engine/events/hidden_events/vermilion_gym_trash.asm#L1).
- Ação — Examina a lixeira.

#### Lixeira do ginásio

- Posição — (1, 7), (1, 9), (1, 11), (3, 7), (3, 9), (3, 11), (5, 7), (5, 9), (5, 11), (7, 7), (7, 9), (7, 11), (9, 7), (9, 9), (9, 11).
- [Declaração](../../../../data/events/hidden_events.asm#L444) · [Rotina](../../../../engine/events/hidden_events/vermilion_gym_trash.asm#L9).
- Ação — A primeira e a segunda fechaduras dependem da posição dos interruptores.

<a id="vermilion-pidgey-house"></a>
## Vermilion Pidgey House

Mapa — [Objetos e entradas](../../../../data/maps/objects/VermilionPidgeyHouse.asm). · [Cabeçalho](../../../../data/maps/headers/VermilionPidgeyHouse.asm) · [Script do mapa](../../../../scripts/VermilionPidgeyHouse.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 5.
- (3, 7) → mapa de origem · entrada 5.

### NPCs e objetos

<a id="vermilion-pidgey-house-vermilionpidgeyhouseyoungstertext"></a>
#### [Jovem treinador](../../../../data/maps/objects/VermilionPidgeyHouse.asm#L2)

- Sprite — [Jovem treinador](../../../../data/maps/objects/VermilionPidgeyHouse.asm#L16).
- Posição — (5, 3).
- Diálogo — *“I'm getting my PIDGEY to fly a letter to SAFFRON in the north!”* · [Texto](../../../../text/VermilionPidgeyHouse.asm#L1)
- Rotina — [Interação](../../../../scripts/VermilionPidgeyHouse.asm#L11).

<a id="vermilion-pidgey-house-vermilionpidgeyhousepidgeytext"></a>
#### [Bird](../../../../data/maps/objects/VermilionPidgeyHouse.asm#L3)

- Sprite — [Bird](../../../../data/maps/objects/VermilionPidgeyHouse.asm#L17).
- Posição — (3, 5).
- Movimento — Horizontal.
- Diálogo — *“PIDGEY: Kurukkoo!”* · [Texto](../../../../text/VermilionPidgeyHouse.asm#L8)
- Rotina — [Interação](../../../../scripts/VermilionPidgeyHouse.asm#L15).

<a id="vermilion-pidgey-house-vermilionpidgeyhouselettertext"></a>
#### [Paper](../../../../data/maps/objects/VermilionPidgeyHouse.asm#L4)

- Sprite — [Paper](../../../../data/maps/objects/VermilionPidgeyHouse.asm#L18).
- Posição — (4, 3).
- Diálogo — *“Dear PIPPI, I hope to see you soon. I heard SAFFRON has problems with TEAM ROCKET. VERMILION appears to be safe.”* · [Texto](../../../../text/VermilionPidgeyHouse.asm#L12)
- Rotina — [Interação](../../../../scripts/VermilionPidgeyHouse.asm#L23).

<a id="vermilion-dock"></a>
## Vermilion Dock

Mapa — [Objetos e entradas](../../../../data/maps/objects/VermilionDock.asm). · [Cabeçalho](../../../../data/maps/headers/VermilionDock.asm) · [Script do mapa](../../../../scripts/VermilionDock.asm)

### Acessos

- (14, 0) → mapa de origem · entrada 6.
- (14, 2) → [SS Anne 1F](ss-anne.md#ss-anne-1f) · entrada 2.

### Cenas e interações adicionais

<a id="vermilion-dock-vermiliondockmewtext"></a>
#### Mew

- Diálogo — *“MEW leaps out from under the truck!”* · [Texto](../../../../scripts/VermilionDock.asm#L271)
- Rotina — [Interação](../../../../scripts/VermilionDock.asm#L271).

<a id="vermilion-dock-vermiliondockneedspartytext"></a>
#### Needs Party

- Diálogo — *“You need a POKéMON to face MEW.”* · [Texto](../../../../scripts/VermilionDock.asm#L265)
- Rotina — [Interação](../../../../scripts/VermilionDock.asm#L265).


### Interações ocultas e cenário

#### Caminhão

- Posição — (20, 0), (21, 0), (20, 1), (21, 1).
- [Declaração](../../../../data/events/hidden_events.asm#L423) · [Rotina](../../../../scripts/VermilionDock.asm#L280).
- Ação — A interação depende da posição e da direção do jogador. O evento verifica as condições do encontro com Mew.

### Encontros selvagens

#### Super Rod
Distribuição após a fisgada.
[Tabela](../../../../data/wild/super_rod.asm) · [Seleção](../../../../engine/items/super_rod.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Tentacool | 10, 15 | 178/256 (69,53%) |
| Staryu | 15 | 51/256 (19,92%) |
| Shellder | 10 | 27/256 (10,55%) |

<a id="vermilion-old-rod-house"></a>
## Vermilion Old Rod House

Mapa — [Objetos e entradas](../../../../data/maps/objects/VermilionOldRodHouse.asm). · [Cabeçalho](../../../../data/maps/headers/VermilionOldRodHouse.asm) · [Script do mapa](../../../../scripts/VermilionOldRodHouse.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 9.
- (3, 7) → mapa de origem · entrada 9.

### NPCs e objetos

<a id="vermilion-old-rod-house-vermilionoldrodhousefishinggurutext"></a>
#### [Mestre da pesca](../../../../data/maps/objects/VermilionOldRodHouse.asm#L2)

- Sprite — [Mestre da pesca](../../../../data/maps/objects/VermilionOldRodHouse.asm#L14).
- Posição — (2, 4).
- Diálogo — *“I'm the FISHING GURU! I simply Looove fishing! Do you like to fish?”* · [Texto](../../../../text/VermilionOldRodHouse.asm#L1)
- Diálogo — *“Grand! I like your style! Take this and fish, young one! &lt;PLAYER&gt; received an [wStringBuffer] !”* · [Texto](../../../../text/VermilionOldRodHouse.asm#L12)
- Diálogo — *“Fishing is a way of life! From the seas to rivers, go out and land the big one, young one!”* · [Texto](../../../../text/VermilionOldRodHouse.asm#L25)
- Diálogo — *“Oh... That's so disappointing...”* · [Texto](../../../../text/VermilionOldRodHouse.asm#L37)
- Diálogo — *“Hello there, &lt;PLAYER&gt;! How are the fish biting?”* · [Texto](../../../../text/VermilionOldRodHouse.asm#L42)
- Sem espaço na mochila — *“Oh no! You have no room for my gift!”* · [Texto](../../../../text/VermilionOldRodHouse.asm#L50)
- Rotina — [Interação](../../../../scripts/VermilionOldRodHouse.asm#L8).

<a id="vermilion-trade-house"></a>
## Vermilion Trade House

Mapa — [Objetos e entradas](../../../../data/maps/objects/VermilionTradeHouse.asm). · [Cabeçalho](../../../../data/maps/headers/VermilionTradeHouse.asm) · [Script do mapa](../../../../scripts/VermilionTradeHouse.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 8.
- (3, 7) → mapa de origem · entrada 8.

### NPCs e objetos

<a id="vermilion-trade-house-vermiliontradehousegentlemantext"></a>
#### [Cavalheiro](../../../../data/maps/objects/VermilionTradeHouse.asm#L2)

- Sprite — [Cavalheiro](../../../../data/maps/objects/VermilionTradeHouse.asm#L14).
- Posição — (3, 5).
- Rotina — [Interação](../../../../scripts/VermilionTradeHouse.asm#L8).

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Insegurança portuária.
**Eventos de referência** — Yellow: SS Anne atracado e acesso ao navio. Hack: assalto, encontro com Giovanni, Old Amber e Mew após Celadon.
**Referências narrativas** — [05-vermilion](../acts/05-vermilion.md).
**Conhecimento local** — Marinheiros e passageiros conhecem a interrupção da viagem.
**Continuidade** — Celadon explica a operação; a doca guarda uma pista para o retorno.

- [Marinheiro](../../../../data/maps/objects/VermilionCity.asm#L36) · Interação existente · [Texto](../../../../text/VermilionCity.asm#L24) · [Rotina](../../../../scripts/VermilionCity.asm#L178). “O navio devia ter partido. A tripulação ainda está conferindo a carga.”

- [Marinheiro](../../../../data/maps/objects/VermilionCity.asm#L39) · Interação existente · [Texto](../../../../text/VermilionCity.asm#L82) · [Rotina](../../../../scripts/VermilionCity.asm#L257). “Ouvi os passageiros falando de gente procurando alguma coisa nos quartos.”

**Exibição** — Usar durante o assalto planejado. Após a resolução, substituir pelo relato da partida. A flag da hack precisa ser implementada.

### Variantes por progresso

- **Após a resolução planejada do assalto** · [Marinheiro](../../../../data/maps/objects/VermilionCity.asm#L36) — “A viagem terminou. Ainda estamos conferindo o que levaram do navio.”
- **Após derrotar Giovanni em Celadon** · [Marinheiro](../../../../data/maps/objects/VermilionCity.asm#L36) — “Ouvi dizer que alguém voltou para examinar aquele caminhão da doca.”

Propostas de exibição. As variantes locais usam a interação vinculada; as cenas planejadas dependem dos eventos da hack. Confirmar a presença antes de implementar.

### Expansão de diálogos

Condições narrativas — As referências ao assalto exigem o estado planejado do SS Anne. Após a resolução, usar as variantes de partida. Preservar as condições do cais e dos serviços.

Propostas adicionais para objetos existentes. Preservar as ações, condições e informações funcionais da rotina original. O trecho proposto substitui a fala de ambientação ou pode ser inserido no ponto indicado após a preservação das mensagens obrigatórias.

- [Super Nerd](../../../../data/maps/objects/VermilionGym.asm#L20) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/VermilionGym.asm#L109) · [Rotina](../../../../scripts/VermilionGym.asm#L194). “Passei a treinar com um cronômetro. Perco tempo pensando na troca quando o adversário acelera.”
  - Original catalogado — `OK, I'll talk! LT.SURGE said he hid door switches inside something!`.
  - Exibição — Interação existente em VermilionGym. Preservar o estado e a conclusão da batalha.

- [Treinadora](../../../../data/maps/objects/VermilionCity.asm#L34) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/VermilionCity.asm#L1) · [Rotina](../../../../scripts/VermilionCity.asm#L153). “Na água do porto aparecem manchas estranhas. Evito levar meus Pokémon até lá.”
  - Original catalogado — `We're careful about pollution! We've heard GRIMER multiplies in toxic sludge!`.
  - Exibição — Interação existente em VermilionCity. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Pescador](../../../../data/maps/objects/PokemonFanClub.asm#L19) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/PokemonFanClub.asm#L1) · [Rotina](../../../../scripts/PokemonFanClub.asm#L82). “Venha conhecer a cauda da minha Clefairy. Ela a balança assim quando gosta de alguém.”
  - Original catalogado — `Won't you admire my CLEFAIRY's adorable tail?`.
  - Exibição — Interação existente em PokemonFanClub. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Treinador (masculino)](../../../../data/maps/objects/VermilionMart.asm#L17) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/VermilionMart.asm#L1) · [Rotina](../../../../scripts/VermilionMart.asm#L10). “A Rocket negocia Pokémon raros. Vi gente perguntando por treinadores que viajavam sozinhos.”
  - Original catalogado — `There are evil people who will use Pokémon for criminal acts. TEAM ROCKET traffics in rare Pokémon. They also abandon Pokémon that they consider not to be popular or useful.`.
  - Exibição — Interação existente em VermilionMart. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Mestre da pesca](../../../../data/maps/objects/VermilionPokecenter.asm#L19) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/VermilionPokecenter.asm#L1) · [Rotina](../../../../scripts/VermilionPokecenter.asm#L16). “Dois Pokémon do mesmo nível podem ter capacidades diferentes. O treino deixa marcas nas estatísticas.”
  - Original catalogado — `Even if they are the same level, Pokémon can have very different abilities. A Pokémon raised by a trainer is stronger than one in the wild.`.
  - Exibição — Interação existente em VermilionPokecenter. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Mestre da pesca](../../../../data/maps/objects/VermilionOldRodHouse.asm#L14) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/VermilionOldRodHouse.asm#L1) · [Rotina](../../../../scripts/VermilionOldRodHouse.asm#L8). “Com uma Old Rod, até um trecho pequeno da margem pode render uma boa pescaria. Quer uma?”
  - Original catalogado — `I'm the FISHING GURU! I simply Looove fishing! Do you like to fish?`.
  - Exibição — Interação existente em VermilionOldRodHouse. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Jovem treinador](../../../../data/maps/objects/VermilionPidgeyHouse.asm#L16) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/VermilionPidgeyHouse.asm#L1) · [Rotina](../../../../scripts/VermilionPidgeyHouse.asm#L11). “Prendi a carta à pata do meu Pidgey com cuidado. Ele recusou sair até eu afrouxar o nó.”
  - Original catalogado — `I'm getting my PIDGEY to fly a letter to SAFFRON in the north!`.
  - Exibição — Interação existente em VermilionPidgeyHouse. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cavalheiro](../../../../data/maps/objects/VermilionGym.asm#L19) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/VermilionGym.asm#L91) · [Rotina](../../../../scripts/VermilionGym.asm#L176). “Servi sob o comando de Lt. Surge. Ele cobrava disciplina até na hora de preparar a equipe.”
  - Original catalogado — `The door won't open? LT.SURGE always was cautious!`.
  - Exibição — Interação existente em VermilionGym. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Apostador](../../../../data/maps/objects/VermilionCity.asm#L35) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/VermilionCity.asm#L10) · [Rotina](../../../../scripts/VermilionCity.asm#L157). “Gosto de ouvir o apito do SS Anne. Faz tempo que não escuto o sinal de partida.”
  - Original catalogado — `Did you see S.S. ANNE moored in the harbor?`.
  - Exibição — Interação existente em VermilionCity. Manter as condições originais; conferir o ponto de inserção na rotina.
