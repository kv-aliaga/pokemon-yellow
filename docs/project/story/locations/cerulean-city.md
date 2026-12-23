# Cerulean City

## Descrição

Cidade ligada às rotas ao norte, ao sul e a leste. A casa vandalizada conecta a investigação à Rocket.

## Construções

7 prédios com entrada; a caverna é registrada separadamente. A contagem considera destinos com entrada no mapa; fachadas decorativas podem existir sem interior acessível. Consulte os acessos abaixo para as coordenadas.


## Narrativa da hack

A casa vandalizada e o roubo de tecnologia dão continuidade à atividade da Rocket. Bill reconhece um comportamento de transformação incomum em um relato. A organização procura informações sobre Poké Balls e captura de Pokémon raros.

Bill observa que uma transformação aparentemente perfeita ainda conserva algo do original. O comentário ganha outro significado ao longo da história. A Cerulean Cave permanece reservada ao pós-jogo.

## Atos relacionados

- [Ato 04-cerulean](../acts/04-cerulean.md)

<a id="cerulean-city"></a>
## Cerulean City

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeruleanCity.asm). · [Cabeçalho](../../../../data/maps/headers/CeruleanCity.asm) · [Script do mapa](../../../../scripts/CeruleanCity.asm)

### Acessos

- Norte — [Route 24](routes/route-24.md#route-24).
- Sul — [Route 5](routes/route-05.md#route-5).
- Oeste — [Route 4](routes/route-04.md#route-4).
- Leste — [Route 9](routes/route-09.md#route-9).
- (27, 11) → [Cerulean Trashed House](cerulean-city.md#cerulean-trashed-house) · entrada 1.
- (13, 15) → [Cerulean Melanies House](cerulean-city.md#cerulean-melanies-house) · entrada 1.
- (19, 17) → [Cerulean Pokecenter](cerulean-city.md#cerulean-pokecenter) · entrada 1.
- (30, 19) → [Cerulean Gym](cerulean-city.md#cerulean-gym) · entrada 1.
- (13, 25) → [Bike Shop](cerulean-city.md#bike-shop) · entrada 1.
- (25, 25) → [Cerulean Mart](cerulean-city.md#cerulean-mart) · entrada 1.
- (4, 11) → [Cerulean Cave 1F](cerulean-cave.md#cerulean-cave-1f) · entrada 1.
- (27, 9) → [Cerulean Trashed House](cerulean-city.md#cerulean-trashed-house) · entrada 3.
- (9, 11) → [Cerulean Badge House](cerulean-city.md#cerulean-badge-house) · entrada 2.
- (9, 9) → [Cerulean Badge House](cerulean-city.md#cerulean-badge-house) · entrada 1.

### NPCs e objetos

<a id="cerulean-city-ceruleancityrivaltext"></a>
<a id="cerulean-city-ceruleancityrivaldefeatedtext"></a>
<a id="cerulean-city-ceruleancityrivalvictorytext"></a>
<a id="cerulean-city-ceruleancityrivaliwenttobillstext"></a>
#### [Blue](../../../../data/maps/objects/CeruleanCity.asm#L2)

- Sprite — [Blue](../../../../data/maps/objects/CeruleanCity.asm#L38).
- Posição — (20, 2).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/CeruleanCity.asm#L7).
- Presença — Aparece durante [esta cena](../../../../scripts/CeruleanCity.asm#L38).
- Presença — Desaparece durante [esta cena](../../../../scripts/CeruleanCity.asm#L202).
- Diálogo — *“&lt;RIVAL&gt;: Hey, guess what? I went to BILL's and got him to show me his rare Pokémon! That added a lot of pages to my Pokédex! After all, BILL's world famous as a #MANIAC! He invented the Pokémon Storage System on PC! Since you're using his system, go thank him! Well, I better get rolling! Smell ya later!”* · [Texto](../../../../text/CeruleanCity.asm#L31)
- Antes da batalha — *“&lt;RIVAL&gt;: Yo! &lt;PLAYER&gt;! You're still struggling along back here? I'm doing great! I caught a bunch of strong and smart Pokémon! Here, let me see what you caught, &lt;PLAYER&gt;!”* · [Texto](../../../../text/CeruleanCity.asm#L1)
- Diálogo — *“Hey! Take it easy! You won already!”* · [Texto](../../../../text/CeruleanCity.asm#L19)
- Diálogo — *“Heh! You're no match for my genius!”* · [Texto](../../../../text/CeruleanCity.asm#L25)
- Rotina — [Interação](../../../../scripts/CeruleanCity.asm#L236).

<a id="cerulean-city-ceruleancityrockettext"></a>
#### [Membro da Rocket](../../../../data/maps/objects/CeruleanCity.asm#L3)

- Sprite — [Membro da Rocket](../../../../data/maps/objects/CeruleanCity.asm#L39).
- Posição — (30, 8).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/CeruleanCity_2.asm#L1).
- Equipe — Machop niv. 17, Drowzee niv. 17. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Diálogo — *“Hey! Stay out! It's not your yard! Huh? Me? I'm an innocent bystander! Don't you believe me?”* · [Texto](../../../../text/CeruleanCity.asm#L61)
- Ao receber — *“&lt;PLAYER&gt; recovered TM28!”* · [Texto](../../../../text/CeruleanCity.asm#L71)
- Diálogo — *“I better get moving! Bye!”* · [Texto](../../../../text/CeruleanCity.asm#L76)
- Sem espaço na mochila — *“Make room for this! I can't run until I give it to you!”* · [Texto](../../../../text/CeruleanCity.asm#L83)
- Diálogo — *“Stop! I give up! I'll leave quietly!”* · [Texto](../../../../text/CeruleanCity.asm#L91)
- Diálogo — *“OK! I'll return the TM I stole!”* · [Texto](../../../../text/CeruleanCity.asm#L97)
- Rotina — [Interação](../../../../scripts/CeruleanCity.asm#L267).

<a id="cerulean-city-ceruleancitycooltrainermtext"></a>
#### [Treinador (masculino)](../../../../data/maps/objects/CeruleanCity.asm#L4)

- Sprite — [Treinador (masculino)](../../../../data/maps/objects/CeruleanCity.asm#L40).
- Posição — (31, 20).
- Diálogo — *“You're a trainer too? Collecting, fighting, it's a tough life.”* · [Texto](../../../../text/CeruleanCity.asm#L102)
- Rotina — [Interação](../../../../scripts/CeruleanCity.asm#L327).

<a id="cerulean-city-ceruleancitysupernerd1text"></a>
#### [Super Nerd](../../../../data/maps/objects/CeruleanCity.asm#L5)

- Sprite — [Super Nerd](../../../../data/maps/objects/CeruleanCity.asm#L41).
- Posição — (15, 18).
- Movimento — Vertical.
- Diálogo — *“That bush in front of the shop is in the way. There might be a way around.”* · [Texto](../../../../text/CeruleanCity.asm#L109)
- Rotina — [Interação](../../../../scripts/CeruleanCity.asm#L331).

<a id="cerulean-city-ceruleancitysupernerd2text"></a>
#### [Super Nerd](../../../../data/maps/objects/CeruleanCity.asm#L6)

- Sprite — [Super Nerd](../../../../data/maps/objects/CeruleanCity.asm#L42).
- Posição — (9, 21).
- Movimento — Horizontal.
- Diálogo — *“You're making an encyclopedia on Pokémon? That sounds amusing.”* · [Texto](../../../../text/CeruleanCity.asm#L118)
- Rotina — [Interação](../../../../scripts/CeruleanCity.asm#L335).

<a id="cerulean-city-ceruleancityguardtext"></a>
#### [Officer Jenny](../../../../data/maps/objects/CeruleanCity.asm#L7)

- Sprite — [Officer Jenny](../../../../data/maps/objects/CeruleanCity.asm#L43).
- Posição — (28, 12).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Aparece durante [esta cena](../../../../scripts/BillsHouse_2.asm#L31).
- Presença — Aparece durante [esta cena](../../../../scripts/CeruleanCity_2.asm#L1).
- Diálogo — *“These poor people here were robbed. We're positive that TEAM ROCKET is behind this terrible deed. Even our POLICE FORCE has trouble with the ROCKETs!”* · [Texto](../../../../text/CeruleanCity.asm#L125)
- Rotina — [Interação](../../../../scripts/CeruleanCity.asm#L339).

<a id="cerulean-city-ceruleancitycooltrainerf1text"></a>
#### [Treinadora](../../../../data/maps/objects/CeruleanCity.asm#L8)

- Sprite — [Treinadora](../../../../data/maps/objects/CeruleanCity.asm#L44).
- Posição — (29, 26).
- Diálogo — *“OK! ELECTRODE! Use SONICBOOM! Please ELECTRODE, pay attention!”* · [Texto](../../../../text/CeruleanCity.asm#L139)
- Diálogo — *“ELECTRODE, TACKLE! No! You blew it again!”* · [Texto](../../../../text/CeruleanCity.asm#L146)
- Diálogo — *“ELECTRODE, SWIFT! No! That's wrong! Training Pokémon is difficult! Your Pokémon's obedience depends on your abilities as a trainer!”* · [Texto](../../../../text/CeruleanCity.asm#L152)
- Rotina — [Interação](../../../../scripts/CeruleanCity.asm#L343).

<a id="cerulean-city-ceruleancityelectrodetext"></a>
#### [Item no chão](../../../../data/maps/objects/CeruleanCity.asm#L9)

- Sprite — [Poké Ball](../../../../data/maps/objects/CeruleanCity.asm#L45).
- Posição — (28, 26).
- Diálogo — *“ELECTRODE took a snooze...”* · [Texto](../../../../text/CeruleanCity.asm#L165)
- Diálogo — *“ELECTRODE is loafing around...”* · [Texto](../../../../text/CeruleanCity.asm#L170)
- Diálogo — *“ELECTRODE turned away...”* · [Texto](../../../../text/CeruleanCity.asm#L175)
- Diálogo — *“ELECTRODE ignored orders...”* · [Texto](../../../../text/CeruleanCity.asm#L180)
- Rotina — [Interação](../../../../scripts/CeruleanCity.asm#L376).

<a id="cerulean-city-ceruleancitycooltrainerf2text"></a>
#### [Treinadora](../../../../data/maps/objects/CeruleanCity.asm#L10)

- Sprite — [Treinadora](../../../../data/maps/objects/CeruleanCity.asm#L46).
- Posição — (9, 27).
- Movimento — Horizontal.
- Diálogo — *“I want a bright red BICYCLE! I'll keep it at home, so it won't get dirty!”* · [Texto](../../../../text/CeruleanCity.asm#L185)
- Rotina — [Interação](../../../../scripts/CeruleanCity.asm#L419).

<a id="cerulean-city-ceruleancitysupernerd3text"></a>
#### [Super Nerd](../../../../data/maps/objects/CeruleanCity.asm#L11)

- Sprite — [Super Nerd](../../../../data/maps/objects/CeruleanCity.asm#L47).
- Posição — (4, 12).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/HallOfFame.asm#L78).
- Diálogo — *“This is CERULEAN CAVE! Horribly strong Pokémon live in there! The Pokémon LEAGUE champion is the only person who is allowed in!”* · [Texto](../../../../text/CeruleanCity.asm#L194)
- Rotina — [Interação](../../../../scripts/CeruleanCity.asm#L423).

#### [Officer Jenny](../../../../data/maps/objects/CeruleanCity.asm#L12)

- Sprite — [Officer Jenny](../../../../data/maps/objects/CeruleanCity.asm#L48).
- Posição — (27, 12).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/BillsHouse_2.asm#L31).
- Presença — Desaparece durante [esta cena](../../../../scripts/CeruleanCity_2.asm#L1).
- Diálogo — *“These poor people here were robbed. We're positive that TEAM ROCKET is behind this terrible deed. Even our POLICE FORCE has trouble with the ROCKETs!”* · [Texto](../../../../text/CeruleanCity.asm#L125)
- Rotina — [Interação](../../../../scripts/CeruleanCity.asm#L339).

### Placas e cenário

<a id="cerulean-city-ceruleancitysigntext"></a>
#### [Placa](../../../../data/maps/objects/CeruleanCity.asm#L30)

- Posição — (23, 19).
- Diálogo — *“CERULEAN CITY A Mysterious, Blue Aura Surrounds It”* · [Texto](../../../../text/CeruleanCity.asm#L206)
- Rotina — [Interação](../../../../scripts/CeruleanCity.asm#L427).

<a id="cerulean-city-ceruleancitytrainertipstext"></a>
#### [Tips](../../../../data/maps/objects/CeruleanCity.asm#L31)

- Posição — (17, 29).
- Diálogo — *“TRAINER TIPS Pressing B Button during evolution cancels the whole process.”* · [Texto](../../../../text/CeruleanCity.asm#L213)
- Rotina — [Interação](../../../../scripts/CeruleanCity.asm#L431).

#### [Placa — Mart](../../../../data/maps/objects/CeruleanCity.asm#L32)

- Posição — (26, 25).
- Interação — [MartSignText](shared-interactions.md#compartilhada-martsigntext).

#### [Placa — Pokecenter](../../../../data/maps/objects/CeruleanCity.asm#L33)

- Posição — (20, 17).
- Interação — [PokeCenterSignText](shared-interactions.md#compartilhada-pokecentersigntext).

<a id="cerulean-city-ceruleancitybikeshopsign"></a>
#### [Placa — Bikeshop](../../../../data/maps/objects/CeruleanCity.asm#L34)

- Posição — (11, 25).
- Diálogo — *“Grass and caves handled easily! BIKE SHOP”* · [Texto](../../../../text/CeruleanCity.asm#L222)
- Rotina — [Interação](../../../../scripts/CeruleanCity.asm#L435).

<a id="cerulean-city-ceruleancitygymsign"></a>
#### [Placa — Gym](../../../../data/maps/objects/CeruleanCity.asm#L35)

- Posição — (27, 21).
- Diálogo — *“CERULEAN CITY Pokémon GYM LEADER: MISTY The Tomboyish Mermaid!”* · [Texto](../../../../text/CeruleanCity.asm#L228)
- Rotina — [Interação](../../../../scripts/CeruleanCity.asm#L439).


### Interações ocultas e cenário

#### Item oculto — Rare Candy

- Posição — (15, 8).
- [Declaração](../../../../data/events/hidden_events.asm#L376).
- Ação — Pode ser recolhido ao interagir com o cenário.

### Encontros selvagens

#### Super Rod
Distribuição após a fisgada.
[Tabela](../../../../data/wild/super_rod.asm) · [Seleção](../../../../engine/items/super_rod.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Goldeen | 25, 30 | 178/256 (69,53%) |
| Seaking | 30, 40 | 78/256 (30,47%) |

<a id="cerulean-trashed-house"></a>
## Cerulean Trashed House

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeruleanTrashedHouse.asm). · [Cabeçalho](../../../../data/maps/headers/CeruleanTrashedHouse.asm) · [Script do mapa](../../../../scripts/CeruleanTrashedHouse.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 1.
- (3, 7) → mapa de origem · entrada 1.
- (3, 0) → mapa de origem · entrada 8.

### NPCs e objetos

<a id="cerulean-trashed-house-ceruleantrashedhousefishinggurutext"></a>
#### [Mestre da pesca](../../../../data/maps/objects/CeruleanTrashedHouse.asm#L2)

- Sprite — [Mestre da pesca](../../../../data/maps/objects/CeruleanTrashedHouse.asm#L17).
- Posição — (2, 1).
- Diálogo — *“Those miserable ROCKETs! Look what they did here! They stole a TM for teaching Pokémon how to DIG holes! That cost me a bundle, it did!”* · [Texto](../../../../text/CeruleanTrashedHouse.asm#L1)
- Diálogo — *“I figure what's lost is lost! I decided to teach DIGLETT how to DIG without a TM!”* · [Texto](../../../../text/CeruleanTrashedHouse.asm#L17)
- Rotina — [Interação](../../../../scripts/CeruleanTrashedHouse.asm#L11).

<a id="cerulean-trashed-house-ceruleantrashedhousegirltext"></a>
#### [Garota](../../../../data/maps/objects/CeruleanTrashedHouse.asm#L3)

- Sprite — [Garota](../../../../data/maps/objects/CeruleanTrashedHouse.asm#L18).
- Posição — (5, 6).
- Movimento — Horizontal.
- Diálogo — *“TEAM ROCKET must be trying to DIG their way into no good!”* · [Texto](../../../../text/CeruleanTrashedHouse.asm#L26)
- Rotina — [Interação](../../../../scripts/CeruleanTrashedHouse.asm#L34).

### Placas e cenário

<a id="cerulean-trashed-house-ceruleantrashedhousewallholetext"></a>
#### [Hole](../../../../data/maps/objects/CeruleanTrashedHouse.asm#L14)

- Posição — (3, 0).
- Diálogo — *“TEAM ROCKET left a way out!”* · [Texto](../../../../text/CeruleanTrashedHouse.asm#L33)
- Rotina — [Interação](../../../../scripts/CeruleanTrashedHouse.asm#L38).

<a id="cerulean-melanies-house"></a>
## Cerulean Melanies House

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeruleanMelaniesHouse.asm). · [Cabeçalho](../../../../data/maps/headers/CeruleanMelaniesHouse.asm) · [Script do mapa](../../../../scripts/CeruleanMelaniesHouse.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 2.
- (3, 7) → mapa de origem · entrada 2.

### NPCs e objetos

<a id="cerulean-melanies-house-ceruleanmelanieshousemelanietext"></a>
<a id="cerulean-melanies-house-melanietext1"></a>
<a id="cerulean-melanies-house-melanietext2"></a>
<a id="cerulean-melanies-house-melanietext3"></a>
<a id="cerulean-melanies-house-melanietext4"></a>
<a id="cerulean-melanies-house-melanietext5"></a>
#### [Garota](../../../../data/maps/objects/CeruleanMelaniesHouse.asm#L2)

- Sprite — [Garota](../../../../data/maps/objects/CeruleanMelaniesHouse.asm#L17).
- Posição — (3, 1).
- Diálogo — *“I take care of injured Pokémon. I nursed this BULBASAUR back to health. It needs a good trainer to take care of it now.”* · [Texto](../../../../text/CeruleanMelaniesHouse.asm#L1)
- Diálogo — *“I know! Would you take care of this BULBASAUR?”* · [Texto](../../../../text/CeruleanMelaniesHouse.asm#L14)
- Diálogo — *“Please take care of BULBASAUR!”* · [Texto](../../../../text/CeruleanMelaniesHouse.asm#L20)
- Diálogo — *“Oh... That's too bad...”* · [Texto](../../../../text/CeruleanMelaniesHouse.asm#L30)
- Diálogo — *“Is BULBASAUR doing well?”* · [Texto](../../../../text/CeruleanMelaniesHouse.asm#L25)
- Rotina — [Interação](../../../../scripts/CeruleanMelaniesHouse.asm#L12).

<a id="cerulean-melanies-house-ceruleanmelanieshousebulbasaurtext"></a>
#### [Bulbasaur](../../../../data/maps/objects/CeruleanMelaniesHouse.asm#L3)

- Sprite — [Bulbasaur](../../../../data/maps/objects/CeruleanMelaniesHouse.asm#L18).
- Posição — (4, 1).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/CeruleanMelaniesHouse.asm#L12).
- Diálogo — *“BULBASAUR: Bubba! Zoar!”* · [Texto](../../../../text/CeruleanMelaniesHouse.asm#L35)
- Rotina — [Interação](../../../../scripts/CeruleanMelaniesHouse.asm#L88).

<a id="cerulean-melanies-house-ceruleanmelanieshouseoddishtext"></a>
#### [Oddish](../../../../data/maps/objects/CeruleanMelaniesHouse.asm#L4)

- Sprite — [Oddish](../../../../data/maps/objects/CeruleanMelaniesHouse.asm#L19).
- Posição — (1, 4).
- Diálogo — *“ODDISH: Orddissh!”* · [Texto](../../../../text/CeruleanMelaniesHouse.asm#L40)
- Rotina — [Interação](../../../../scripts/CeruleanMelaniesHouse.asm#L95).

<a id="cerulean-melanies-house-ceruleanmelanieshousesandshrewtext"></a>
#### [Sandshrew](../../../../data/maps/objects/CeruleanMelaniesHouse.asm#L5)

- Sprite — [Sandshrew](../../../../data/maps/objects/CeruleanMelaniesHouse.asm#L20).
- Posição — (5, 3).
- Diálogo — *“SANDSHREW: Pikii!”* · [Texto](../../../../text/CeruleanMelaniesHouse.asm#L44)
- Rotina — [Interação](../../../../scripts/CeruleanMelaniesHouse.asm#L102).

<a id="cerulean-pokecenter"></a>
## Cerulean Pokecenter

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeruleanPokecenter.asm). · [Cabeçalho](../../../../data/maps/headers/CeruleanPokecenter.asm) · [Script do mapa](../../../../scripts/CeruleanPokecenter.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 3.
- (4, 7) → mapa de origem · entrada 3.

### NPCs e objetos

<a id="cerulean-pokecenter-ceruleanpokecenternursetext"></a>
#### [Enfermeira](../../../../data/maps/objects/CeruleanPokecenter.asm#L2)

- Sprite — [Enfermeira](../../../../data/maps/objects/CeruleanPokecenter.asm#L18).
- Posição — (3, 1).
- Rotina — [Interação](../../../../scripts/CeruleanPokecenter.asm#L16).

<a id="cerulean-pokecenter-ceruleanpokecentersupernerdtext"></a>
#### [Super Nerd](../../../../data/maps/objects/CeruleanPokecenter.asm#L3)

- Sprite — [Super Nerd](../../../../data/maps/objects/CeruleanPokecenter.asm#L19).
- Posição — (10, 5).
- Movimento — Livre.
- Diálogo — *“That BILL! I heard that he'll do whatever it takes to get rare Pokémon!”* · [Texto](../../../../text/CeruleanPokecenter.asm#L1)
- Rotina — [Interação](../../../../scripts/CeruleanPokecenter.asm#L19).

<a id="cerulean-pokecenter-ceruleanpokecentergentlemantext"></a>
#### [Cavalheiro](../../../../data/maps/objects/CeruleanPokecenter.asm#L4)

- Sprite — [Cavalheiro](../../../../data/maps/objects/CeruleanPokecenter.asm#L20).
- Posição — (4, 3).
- Diálogo — *“Have you heard about BILL? Everyone calls him a #MANIAC! I think people are just jealous of BILL, though. Who wouldn't want to boast about their Pokémon?”* · [Texto](../../../../text/CeruleanPokecenter.asm#L10)
- Rotina — [Interação](../../../../scripts/CeruleanPokecenter.asm#L23).

<a id="cerulean-pokecenter-ceruleanpokecenterlinkreceptionisttext"></a>
#### [Recepcionista de conexão](../../../../data/maps/objects/CeruleanPokecenter.asm#L5)

- Sprite — [Recepcionista de conexão](../../../../data/maps/objects/CeruleanPokecenter.asm#L21).
- Posição — (11, 2).
- Rotina — [Interação](../../../../scripts/CeruleanPokecenter.asm#L13).

<a id="cerulean-pokecenter-ceruleanpokecenterchanseytext"></a>
#### [Chansey](../../../../data/maps/objects/CeruleanPokecenter.asm#L6)

- Sprite — [Chansey](../../../../data/maps/objects/CeruleanPokecenter.asm#L22).
- Posição — (4, 1).
- Rotina — [Interação](../../../../scripts/CeruleanPokecenter.asm#L27).


### Interações ocultas e cenário

#### Pessoa no banco

- Posição — (0, 4).
- [Declaração](../../../../data/events/hidden_events.asm#L380) · [Rotina](../../../../engine/events/hidden_events/bench_guys.asm#L1).
- Ação — Fala ao interagir pelo lado indicado.
- *“BILL has lots of Pokémon!<br>He collects rare ones too!”* · [Texto](../../../../data/text/text_2.asm#L185)

#### Computador do Centro Pokémon

- Posição — (13, 3).
- [Declaração](../../../../data/events/hidden_events.asm#L381) · [Rotina](../../../../engine/events/hidden_events/pokecenter_pc.asm#L1).
- Ação — Abre o menu do computador.

<a id="cerulean-gym"></a>
## Cerulean Gym

**Equipes de batalha:** [Misty](../teams/leaders/misty.md).

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeruleanGym.asm). · [Cabeçalho](../../../../data/maps/headers/CeruleanGym.asm) · [Script do mapa](../../../../scripts/CeruleanGym.asm)

### Acessos

- (4, 13) → mapa de origem · entrada 4.
- (5, 13) → mapa de origem · entrada 4.

### NPCs e objetos

<a id="cerulean-gym-ceruleangymmistytext"></a>
<a id="cerulean-gym-ceruleangymmistycascadebadgeinfotext"></a>
<a id="cerulean-gym-ceruleangymmistyreceivedtm11text"></a>
<a id="cerulean-gym-ceruleangymmistytm11noroomtext"></a>
<a id="cerulean-gym-ceruleangymmistyreceivedcascadebadgetext"></a>
#### [Brunette Girl](../../../../data/maps/objects/CeruleanGym.asm#L2)

- Sprite — [Brunette Girl](../../../../data/maps/objects/CeruleanGym.asm#L17).
- Posição — (4, 2).
- Equipe — Staryu niv. 18, Starmie niv. 21. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Ao receber — *“I can't believe I lost! All right! You can have the CASCADEBADGE to show you beat me!”* · [Texto](../../../../text/CeruleanGym.asm#L60)
- Antes da batalha — *“Hi, you're a new face! What's your policy on Pokémon? What is your approach? My policy is an all-out offensive with water-type Pokémon! MISTY, the world- famous beauty, is your host! Are you ready, sweetie?”* · [Texto](../../../../text/CeruleanGym.asm#L1)
- Após receber o item — *“TM11 teaches BUBBLEBEAM! Use it on an aquatic Pokémon!”* · [Texto](../../../../text/CeruleanGym.asm#L22)
- Diálogo — *“The CASCADEBADGE makes all Pokémon up to L30 obey! That includes even outsiders! There's more, you can now use CUT anytime! You can CUT down small bushes to open new paths! You can also have my favorite TM!”* · [Texto](../../../../text/CeruleanGym.asm#L30)
- Ao receber — *“&lt;PLAYER&gt; received TM11!”* · [Texto](../../../../text/CeruleanGym.asm#L50)
- Sem espaço na mochila — *“You better make room for this!”* · [Texto](../../../../text/CeruleanGym.asm#L55)
- Rotina — [Interação](../../../../scripts/CeruleanGym.asm#L92).

<a id="cerulean-gym-ceruleangymcooltrainerftext"></a>
<a id="cerulean-gym-ceruleangymbattletext1"></a>
<a id="cerulean-gym-ceruleangymendbattletext1"></a>
<a id="cerulean-gym-ceruleangymafterbattletext1"></a>
#### [Treinadora](../../../../data/maps/objects/CeruleanGym.asm#L3)

- Sprite — [Treinadora](../../../../data/maps/objects/CeruleanGym.asm#L18).
- Posição — (2, 3).
- Equipe — Goldeen niv. 19. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“I'm more than good enough for you! MISTY can wait!”* · [Texto](../../../../text/CeruleanGym.asm#L71)
- Ao terminar a batalha — *“You overwhelmed me!”* · [Texto](../../../../text/CeruleanGym.asm#L78)
- Após a batalha — *“You have to face other trainers to find out how good you really are.”* · [Texto](../../../../text/CeruleanGym.asm#L83)
- Rotina — [Interação](../../../../scripts/CeruleanGym.asm#L152).

<a id="cerulean-gym-ceruleangymswimmertext"></a>
<a id="cerulean-gym-ceruleangymbattletext2"></a>
<a id="cerulean-gym-ceruleangymendbattletext2"></a>
<a id="cerulean-gym-ceruleangymafterbattletext2"></a>
#### [Nadador](../../../../data/maps/objects/CeruleanGym.asm#L4)

- Sprite — [Nadador](../../../../data/maps/objects/CeruleanGym.asm#L19).
- Posição — (8, 7).
- Equipe — Horsea niv. 16, Shellder niv. 16. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Splash! I'm first up! Let's do it!”* · [Texto](../../../../text/CeruleanGym.asm#L90)
- Ao terminar a batalha — *“That can't be!”* · [Texto](../../../../text/CeruleanGym.asm#L97)
- Após a batalha — *“MISTY is going to keep improving! She won't lose to someone like you!”* · [Texto](../../../../text/CeruleanGym.asm#L102)
- Rotina — [Interação](../../../../scripts/CeruleanGym.asm#L170).

<a id="cerulean-gym-ceruleangymgymguidetext"></a>
#### [Guia do ginásio](../../../../data/maps/objects/CeruleanGym.asm#L5)

- Sprite — [Guia do ginásio](../../../../data/maps/objects/CeruleanGym.asm#L20).
- Posição — (7, 10).
- Diálogo — *“Yo! Champ in making! Here's my advice! The LEADER, MISTY, is a pro who uses water Pokémon! You can drain all their water with plant Pokémon! Or, zap them with electricity!”* · [Texto](../../../../text/CeruleanGym.asm#L110)
- Diálogo — *“You beat MISTY! What'd I tell ya? You and me, kid, we make a pretty darn good team!”* · [Texto](../../../../text/CeruleanGym.asm#L128)
- Rotina — [Interação](../../../../scripts/CeruleanGym.asm#L188).


### Interações ocultas e cenário

#### Estátua do ginásio

- Posição — (3, 11), (6, 11).
- [Declaração](../../../../data/events/hidden_events.asm#L385) · [Rotina](../../../../engine/events/hidden_events/gym_statues.asm#L1).
- Ação — A mensagem muda após obter a insígnia.
- *“Pokémon GYM LEADER: <br>WINNING TRAINERS: &lt;RIVAL&gt;”* · [Texto](../../../../data/text/text_2.asm#L142)
- *“Pokémon GYM LEADER: <br>WINNING TRAINERS: &lt;RIVAL&gt; &lt;PLAYER&gt;”* · [Texto](../../../../data/text/text_2.asm#L154)

<a id="bike-shop"></a>
## Bike Shop

Mapa — [Objetos e entradas](../../../../data/maps/objects/BikeShop.asm). · [Cabeçalho](../../../../data/maps/headers/BikeShop.asm) · [Script do mapa](../../../../scripts/BikeShop.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 5.
- (3, 7) → mapa de origem · entrada 5.

### NPCs e objetos

<a id="bike-shop-bikeshopclerktext"></a>
<a id="bike-shop-bikeshopclerkwelcometext"></a>
<a id="bike-shop-bikeshopclerkdoyoulikeittext"></a>
<a id="bike-shop-bikeshopcantaffordtext"></a>
<a id="bike-shop-bikeshopclerkohthatsavouchertext"></a>
<a id="bike-shop-bikeshopexchangedvouchertext"></a>
<a id="bike-shop-bikeshopcomeagaintext"></a>
<a id="bike-shop-bikeshopclerkhowdoyoulikeyourbicycletext"></a>
<a id="bike-shop-bikeshopbagfulltext"></a>
#### [Bike Shop Clerk](../../../../data/maps/objects/BikeShop.asm#L2)

- Sprite — [Bike Shop Clerk](../../../../data/maps/objects/BikeShop.asm#L16).
- Posição — (6, 2).
- Diálogo — *“How do you like your new BICYCLE? You can take it on CYCLING ROAD and in caves!”* · [Texto](../../../../text/BikeShop.asm#L38)
- Diálogo — *“Oh, that's... A BIKE VOUCHER! OK! Here you go!”* · [Texto](../../../../text/BikeShop.asm#L19)
- Diálogo — *“&lt;PLAYER&gt; exchanged the BIKE VOUCHER for a BICYCLE.”* · [Texto](../../../../text/BikeShop.asm#L27)
- Sem espaço na mochila — *“You better make room for this!”* · [Texto](../../../../text/BikeShop.asm#L47)
- Diálogo — *“Hi! Welcome to our BIKE SHOP. Have we got just the BIKE for you!”* · [Texto](../../../../text/BikeShop.asm#L1)
- Diálogo — *“It's a cool BIKE! Do you want it?”* · [Texto](../../../../text/BikeShop.asm#L9)
- Diálogo — *“Sorry! You can't afford it!”* · [Texto](../../../../text/BikeShop.asm#L14)
- Diálogo — *“Come back again sometime!”* · [Texto](../../../../text/BikeShop.asm#L33)
- Rotina — [Interação](../../../../scripts/BikeShop.asm#L11).

<a id="bike-shop-bikeshopmiddleagedwomantext"></a>
#### [Mulher de meia-idade](../../../../data/maps/objects/BikeShop.asm#L3)

- Sprite — [Mulher de meia-idade](../../../../data/maps/objects/BikeShop.asm#L17).
- Posição — (5, 6).
- Movimento — Vertical.
- Diálogo — *“A plain city BIKE is good enough for me! You can't put a shopping basket on an MTB!”* · [Texto](../../../../text/BikeShop.asm#L52)
- Rotina — [Interação](../../../../scripts/BikeShop.asm#L123).

<a id="bike-shop-bikeshopyoungstertext"></a>
#### [Jovem treinador](../../../../data/maps/objects/BikeShop.asm#L4)

- Sprite — [Jovem treinador](../../../../data/maps/objects/BikeShop.asm#L18).
- Posição — (1, 3).
- Diálogo — *“These BIKEs are cool, but they're way expensive!”* · [Texto](../../../../text/BikeShop.asm#L62)
- Diálogo — *“Wow. Your BIKE is really cool!”* · [Texto](../../../../text/BikeShop.asm#L68)
- Rotina — [Interação](../../../../scripts/BikeShop.asm#L133).


### Interações ocultas e cenário

#### Bicicleta em exposição

- Posição — (1, 0), (2, 1), (1, 2), (3, 2), (0, 4), (1, 5).
- [Declaração](../../../../data/events/hidden_events.asm#L390) · [Rotina](../../../../engine/events/hidden_events/new_bike.asm#L1).
- *“A shiny new BICYCLE!”* · [Texto](../../../../data/text/text_2.asm#L296)

<a id="cerulean-mart"></a>
## Cerulean Mart

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeruleanMart.asm). · [Cabeçalho](../../../../data/maps/headers/CeruleanMart.asm) · [Script do mapa](../../../../scripts/CeruleanMart.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 6.
- (4, 7) → mapa de origem · entrada 6.

### NPCs e objetos

#### [Atendente](../../../../data/maps/objects/CeruleanMart.asm#L2)

- Sprite — [Atendente](../../../../data/maps/objects/CeruleanMart.asm#L16).
- Posição — (0, 5).
- Interação — [CeruleanMartClerkText](shared-interactions.md#compartilhada-ceruleanmartclerktext)..

<a id="cerulean-mart-ceruleanmartcooltrainermtext"></a>
#### [Treinador (masculino)](../../../../data/maps/objects/CeruleanMart.asm#L3)

- Sprite — [Treinador (masculino)](../../../../data/maps/objects/CeruleanMart.asm#L17).
- Posição — (3, 4).
- Movimento — Vertical.
- Diálogo — *“Use REPEL to keep bugs and weak Pokémon away. Put your strongest Pokémon at the top of the list for best results!”* · [Texto](../../../../text/CeruleanMart.asm#L1)
- Rotina — [Interação](../../../../scripts/CeruleanMart.asm#L10).

<a id="cerulean-mart-ceruleanmartcooltrainerftext"></a>
#### [Treinadora](../../../../data/maps/objects/CeruleanMart.asm#L4)

- Sprite — [Treinadora](../../../../data/maps/objects/CeruleanMart.asm#L18).
- Posição — (6, 2).
- Movimento — Horizontal.
- Diálogo — *“Have you seen any RARE CANDY? It's supposed to make Pokémon go up one level!”* · [Texto](../../../../text/CeruleanMart.asm#L12)
- Rotina — [Interação](../../../../scripts/CeruleanMart.asm#L14).

<a id="cerulean-badge-house"></a>
## Cerulean Badge House

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeruleanBadgeHouse.asm). · [Cabeçalho](../../../../data/maps/headers/CeruleanBadgeHouse.asm) · [Script do mapa](../../../../scripts/CeruleanBadgeHouse.asm)

### Acessos

- (2, 0) → mapa de origem · entrada 10.
- (2, 7) → mapa de origem · entrada 9.
- (3, 7) → mapa de origem · entrada 9.

### NPCs e objetos

<a id="cerulean-badge-house-ceruleanbadgehousemiddleagedmantext"></a>
<a id="cerulean-badge-house-ceruleanbadgehouseboulderbadgetext"></a>
<a id="cerulean-badge-house-ceruleanbadgehousecascadebadgetext"></a>
<a id="cerulean-badge-house-ceruleanbadgehousethunderbadgetext"></a>
<a id="cerulean-badge-house-ceruleanbadgehouserainbowbadgetext"></a>
<a id="cerulean-badge-house-ceruleanbadgehousesoulbadgetext"></a>
<a id="cerulean-badge-house-ceruleanbadgehousemarshbadgetext"></a>
<a id="cerulean-badge-house-ceruleanbadgehousevolcanobadgetext"></a>
<a id="cerulean-badge-house-ceruleanbadgehouseearthbadgetext"></a>
#### [Homem de meia-idade](../../../../data/maps/objects/CeruleanBadgeHouse.asm#L2)

- Sprite — [Homem de meia-idade](../../../../data/maps/objects/CeruleanBadgeHouse.asm#L15).
- Posição — (5, 3).
- Diálogo — *“The ATTACK of all Pokémon increases a little bit. It also lets you use FLASH any- time you desire.”* · [Texto](../../../../text/CeruleanBadgeHouse.asm#L26)
- Diálogo — *“Pokémon up to L30 will obey you. Any higher, they become unruly! It also lets you use CUT outside of battle.”* · [Texto](../../../../text/CeruleanBadgeHouse.asm#L36)
- Diálogo — *“The SPEED of all Pokémon increases a little bit. It also lets you use FLY outside of battle.”* · [Texto](../../../../text/CeruleanBadgeHouse.asm#L48)
- Diálogo — *“Pokémon up to L50 will obey you. Any higher, they become unruly! It also lets you use STRENGTH out- side of battle.”* · [Texto](../../../../text/CeruleanBadgeHouse.asm#L58)
- Diálogo — *“The DEFENSE of all Pokémon increases a little bit. It also lets you use SURF outside of battle.”* · [Texto](../../../../text/CeruleanBadgeHouse_2.asm#L1)
- Diálogo — *“Pokémon up to L70 will obey you. Any higher, they become unruly!”* · [Texto](../../../../text/CeruleanBadgeHouse_2.asm#L11)
- Diálogo — *“Your Pokémon's SPECIAL abilities increase a bit.”* · [Texto](../../../../text/CeruleanBadgeHouse_2.asm#L19)
- Diálogo — *“All Pokémon will obey you!”* · [Texto](../../../../text/CeruleanBadgeHouse_2.asm#L25)
- Diálogo — *“Pokémon BADGEs are owned only by skilled trainers. I see you have at least one. Those BADGEs have amazing secrets!”* · [Texto](../../../../text/CeruleanBadgeHouse.asm#L1)
- Diálogo — *“Now then... Which of the 8 BADGEs should I describe?”* · [Texto](../../../../text/CeruleanBadgeHouse.asm#L13)
- Diálogo — *“Come visit me any- time you wish.”* · [Texto](../../../../text/CeruleanBadgeHouse.asm#L21)
- Rotina — [Interação](../../../../scripts/CeruleanBadgeHouse.asm#L12).

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Curiosidade inquieta.
**Eventos de referência** — Yellow: casa vandalizada, Bill e Misty. Hack: roubo de dados de captura e revelação de Mew na ponte.
**Referências narrativas** — [04-cerulean](../acts/04-cerulean.md).
**Conhecimento local** — Moradores viram a casa revirada; Bill conhece seu próprio experimento.
**Continuidade** — A pesquisa de transformação antecipa a Mansion; a ponte liga fósseis a Mew.

- [Officer Jenny](../../../../data/maps/objects/CeruleanCity.asm#L43) · Interação existente · [Texto](../../../../text/CeruleanCity.asm#L125) · [Rotina](../../../../scripts/CeruleanCity.asm#L339). “A casa foi revirada. Estou registrando as perdas para comparar com outras queixas.”

- [Super Nerd](../../../../data/maps/objects/CeruleanCity.asm#L41) · Interação existente · [Texto](../../../../text/CeruleanCity.asm#L109) · [Rotina](../../../../scripts/CeruleanCity.asm#L331). “Os pesquisadores pediram que eu registrasse tudo o que faltava na casa. Ainda estou comparando as listas.”

**Exibição** — A fala sobre Bill pressupõe que o jogador já o ajudou. Usar fala neutra antes; confirmar flag de conclusão ou registrar pendência.

### Variantes por progresso

- **Antes de ajudar Bill** · [Officer Jenny](../../../../data/maps/objects/CeruleanCity.asm#L43) — “Bill costuma trabalhar na casa além da ponte. Pouca gente entende as pesquisas dele.”
- **Após ajudar Bill** · [Officer Jenny](../../../../data/maps/objects/CeruleanCity.asm#L43) — “Bill mudou de forma e voltou ao normal. Será que ele pensava do mesmo jeito enquanto estava diferente?”

Propostas de exibição. As variantes locais usam a interação vinculada; as cenas planejadas dependem dos eventos da hack. Confirmar a presença antes de implementar.

### Expansão de diálogos

Condições narrativas — A lista da casa vandalizada pressupõe o roubo. As falas sobre Bill e a técnica Cut dependem de seus respectivos acontecimentos ou da posse da insígnia. Preservar as verificações existentes e registrar flags novas se necessárias.

Propostas adicionais para objetos existentes. Preservar as ações, condições e informações funcionais da rotina original. O trecho proposto substitui a fala de ambientação ou pode ser inserido no ponto indicado após a preservação das mensagens obrigatórias.

- [Membro da Rocket](../../../../data/maps/objects/CeruleanCity.asm#L39) · Antes da batalha; preservar o início do desafio · [Texto](../../../../text/CeruleanCity.asm#L61) · [Rotina](../../../../scripts/CeruleanCity.asm#L267). “Só estava olhando a rua. Se alguém perguntar pela casa, eu nem vi quem entrou.”
  - Original catalogado — `Hey! Stay out! It's not your yard! Huh? Me? I'm an innocent bystander! Don't you believe me?`.
  - Exibição — Interação existente em CeruleanCity. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Nadador](../../../../data/maps/objects/CeruleanGym.asm#L19) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/CeruleanGym.asm#L102) · [Rotina](../../../../scripts/CeruleanGym.asm#L170). “Na piscina, meu parceiro muda de direção mais rápido que eu. Ainda estou aprendendo a acompanhá-lo.”
  - Original catalogado — `MISTY is going to keep improving! She won't lose to someone like you!`.
  - Exibição — Interação existente em CeruleanGym. Preservar o estado e a conclusão da batalha.

- [Mulher de meia-idade](../../../../data/maps/objects/BikeShop.asm#L17) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/BikeShop.asm#L52) · [Rotina](../../../../scripts/BikeShop.asm#L123). “Uma cesta cabe na bicicleta da cidade. Na minha mountain bike, ela fica batendo no guidão.”
  - Original catalogado — `A plain city BIKE is good enough for me! You can't put a shopping basket on an MTB!`.
  - Exibição — Interação existente em BikeShop. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Treinador (masculino)](../../../../data/maps/objects/CeruleanMart.asm#L17) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeruleanMart.asm#L1) · [Rotina](../../../../scripts/CeruleanMart.asm#L10). “Repel ajuda a afastar encontros na estrada. Ainda assim, deixo meu parceiro mais forte à frente.”
  - Original catalogado — `Use REPEL to keep bugs and weak Pokémon away. Put your strongest Pokémon at the top of the list for best results!`.
  - Exibição — Interação existente em CeruleanMart. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Super Nerd](../../../../data/maps/objects/CeruleanPokecenter.asm#L19) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeruleanPokecenter.asm#L1) · [Rotina](../../../../scripts/CeruleanPokecenter.asm#L19). “Bill estuda Pokémon raros na casa além da ponte. As visitas deixam pilhas de anotações.”
  - Original catalogado — `That BILL! I heard that he'll do whatever it takes to get rare Pokémon!`.
  - Exibição — Interação existente em CeruleanPokecenter. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Mestre da pesca](../../../../data/maps/objects/CeruleanTrashedHouse.asm#L17) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeruleanTrashedHouse.asm#L1) · [Rotina](../../../../scripts/CeruleanTrashedHouse.asm#L11). “Levaram a técnica Dig da minha casa. Estou fazendo uma lista do que sumiu para entregar à polícia.”
  - Original catalogado — `Those miserable ROCKETs! Look what they did here! They stole a TM for teaching Pokémon how to DIG holes! That cost me a bundle, it did!`.
  - Exibição — Interação existente em CeruleanTrashedHouse. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Homem de meia-idade](../../../../data/maps/objects/CeruleanBadgeHouse.asm#L15) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeruleanBadgeHouse.asm#L26) · [Rotina](../../../../scripts/CeruleanBadgeHouse.asm#L12). “A insígnia Cascade ajuda o ataque e permite usar Cut fora da batalha. Guardei a técnica para uma árvore no caminho.”
  - Original catalogado — `The ATTACK of all Pokémon increases a little bit. It also lets you use FLASH any- time you desire.`.
  - Exibição — Interação existente em CeruleanBadgeHouse. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Garota](../../../../data/maps/objects/CeruleanMelaniesHouse.asm#L17) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeruleanMelaniesHouse.asm#L1) · [Rotina](../../../../scripts/CeruleanMelaniesHouse.asm#L12). “Cuido dos Pokémon feridos que chegam aqui. Bulbasaur já se recuperou e precisa de alguém que o acompanhe.”
  - Original catalogado — `I take care of injured Pokémon. I nursed this BULBASAUR back to health. It needs a good trainer to take care of it now.`.
  - Exibição — Interação existente em CeruleanMelaniesHouse. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Treinador (masculino)](../../../../data/maps/objects/CeruleanCity.asm#L40) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeruleanCity.asm#L102) · [Rotina](../../../../scripts/CeruleanCity.asm#L327). “Ser treinador é escolher entre treinar e deixar o parceiro descansar. Hoje escolhi descansar.”
  - Original catalogado — `You're a trainer too? Collecting, fighting, it's a tough life.`.
  - Exibição — Interação existente em CeruleanCity. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Treinadora](../../../../data/maps/objects/CeruleanGym.asm#L18) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/CeruleanGym.asm#L83) · [Rotina](../../../../scripts/CeruleanGym.asm#L152). “Quando Misty observa a água do tanque, sei que a próxima troca de Pokémon vai surpreender.”
  - Original catalogado — `You have to face other trainers to find out how good you really are.`.
  - Exibição — Interação existente em CeruleanGym. Manter as condições originais; conferir o ponto de inserção na rotina.
