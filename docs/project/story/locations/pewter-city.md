# Pewter City

## Descrição

Cidade ligada à entrada da região de Mt. Moon e à pesquisa de fósseis. O museu e o ginásio ficam na cidade.

## Construções

6 prédios com entrada, incluindo o museu. A contagem considera destinos com entrada no mapa; fachadas decorativas podem existir sem interior acessível. Consulte os acessos abaixo para as coordenadas.


## Narrativa da hack

O Ginásio de Viridian está fechado. O jogador segue para Pewter, enfrenta Brock e aprende a lidar com uma batalha que exige preparação. A cidade oferece uma conversa breve sobre a antiga atividade científica em Kanto.

Uma notícia antiga na cidade cita uma expedição à região de onde vieram fósseis. A leitura é opcional.

## Atos relacionados

- [Ato 02-viridian-pewter](../acts/02-viridian-pewter.md)

<a id="pewter-city"></a>
## Pewter City

Mapa — [Objetos e entradas](../../../../data/maps/objects/PewterCity.asm). · [Cabeçalho](../../../../data/maps/headers/PewterCity.asm) · [Script do mapa](../../../../scripts/PewterCity.asm)

### Acessos

- Sul — [Route 2](routes/route-02.md#route-2).
- Leste — [Route 3](routes/route-03.md#route-3).
- (14, 7) → [Museum 1F](pewter-city.md#museum-1f) · entrada 1.
- (19, 5) → [Museum 1F](pewter-city.md#museum-1f) · entrada 3.
- (16, 17) → [Pewter Gym](pewter-city.md#pewter-gym) · entrada 1.
- (29, 13) → [Pewter Nidoran House](pewter-city.md#pewter-nidoran-house) · entrada 1.
- (23, 17) → [Pewter Mart](pewter-city.md#pewter-mart) · entrada 1.
- (7, 29) → [Pewter Speech House](pewter-city.md#pewter-speech-house) · entrada 1.
- (13, 25) → [Pewter Pokecenter](pewter-city.md#pewter-pokecenter) · entrada 1.

### NPCs e objetos

<a id="pewter-city-pewtercitycooltrainerftext"></a>
#### [Treinadora](../../../../data/maps/objects/PewterCity.asm#L2)

- Sprite — [Treinadora](../../../../data/maps/objects/PewterCity.asm#L30).
- Posição — (8, 15).
- Diálogo — *“It's rumored that CLEFAIRYs came from the moon! They appeared after MOON STONE fell on MT.MOON.”* · [Texto](../../../../text/PewterCity.asm#L1)
- Rotina — [Interação](../../../../scripts/PewterCity.asm#L201).

<a id="pewter-city-pewtercitycooltrainermtext"></a>
#### [Treinador (masculino)](../../../../data/maps/objects/PewterCity.asm#L3)

- Sprite — [Treinador (masculino)](../../../../data/maps/objects/PewterCity.asm#L31).
- Posição — (17, 25).
- Diálogo — *“There aren't many serious Pokémon trainers here! They're all like BUG CATCHERs, but PEWTER GYM's BROCK is totally into it!”* · [Texto](../../../../text/PewterCity.asm#L11)
- Rotina — [Interação](../../../../scripts/PewterCity.asm#L205).

<a id="pewter-city-pewtercitysupernerd1text"></a>
<a id="pewter-city-pewtercitysupernerd1itsrightheretext"></a>
#### [Super Nerd](../../../../data/maps/objects/PewterCity.asm#L4)

- Sprite — [Super Nerd](../../../../data/maps/objects/PewterCity.asm#L32).
- Posição — (27, 17).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/PewterCity.asm#L94).
- Presença — Aparece durante [esta cena](../../../../scripts/PewterCity.asm#L105).
- Diálogo — *“Did you check out the MUSEUM?”* · [Texto](../../../../text/PewterCity.asm#L23)
- Diálogo — *“Weren't those fossils from MT. MOON amazing?”* · [Texto](../../../../text/PewterCity.asm#L28)
- Diálogo — *“Really? You absolutely have to go!”* · [Texto](../../../../text/PewterCity.asm#L34)
- Diálogo — *“It's right here! You have to pay to get in, but it's worth it! See you around!”* · [Texto](../../../../text/PewterCity.asm#L40)
- Rotina — [Interação](../../../../scripts/PewterCity.asm#L209).

<a id="pewter-city-pewtercitysupernerd2text"></a>
#### [Super Nerd](../../../../data/maps/objects/PewterCity.asm#L5)

- Sprite — [Super Nerd](../../../../data/maps/objects/PewterCity.asm#L33).
- Posição — (26, 25).
- Movimento — Horizontal.
- Diálogo — *“Psssst! Do you know what I'm doing?”* · [Texto](../../../../text/PewterCity.asm#L48)
- Diálogo — *“That's right! It's hard work!”* · [Texto](../../../../text/PewterCity.asm#L54)
- Diálogo — *“I'm spraying REPEL to keep Pokémon out of my garden!”* · [Texto](../../../../text/PewterCity.asm#L59)
- Rotina — [Interação](../../../../scripts/PewterCity.asm#L255).

<a id="pewter-city-pewtercityyoungstertext"></a>
<a id="pewter-city-pewtercityyoungstergotakeonbrocktext"></a>
#### [Jovem treinador](../../../../data/maps/objects/PewterCity.asm#L6)

- Sprite — [Jovem treinador](../../../../data/maps/objects/PewterCity.asm#L34).
- Posição — (35, 16).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/PewterCity.asm#L160).
- Presença — Aparece durante [esta cena](../../../../scripts/PewterCity.asm#L171).
- Presença — Desaparece durante [esta cena](../../../../scripts/PewterGym.asm#L47).
- Diálogo — *“You're a trainer right? BROCK's looking for new challengers! Follow me!”* · [Texto](../../../../text/PewterCity.asm#L65)
- Diálogo — *“If you have the right stuff, go take on BROCK!”* · [Texto](../../../../text/PewterCity.asm#L73)
- Rotina — [Interação](../../../../scripts/PewterCity.asm#L284).

### Placas e cenário

<a id="pewter-city-pewtercitytrainertipstext"></a>
#### [Tips](../../../../data/maps/objects/PewterCity.asm#L21)

- Posição — (19, 29).
- Diálogo — *“TRAINER TIPS Any Pokémon that takes part in battle, however short, earns EXP!”* · [Texto](../../../../text/PewterCity.asm#L79)
- Rotina — [Interação](../../../../scripts/PewterCity.asm#L310).

<a id="pewter-city-pewtercitypolicenoticesigntext"></a>
#### [Placa — Notice](../../../../data/maps/objects/PewterCity.asm#L22)

- Posição — (33, 19).
- Diálogo — *“NOTICE! Thieves have been stealing Pokémon fossils at MT. MOON! Please call PEWTER POLICE with any info!”* · [Texto](../../../../text/PewterCity.asm#L88)
- Rotina — [Interação](../../../../scripts/PewterCity.asm#L314).

#### [Placa — Mart](../../../../data/maps/objects/PewterCity.asm#L23)

- Posição — (24, 17).
- Interação — [MartSignText](shared-interactions.md#compartilhada-martsigntext).

#### [Placa — Pokecenter](../../../../data/maps/objects/PewterCity.asm#L24)

- Posição — (14, 25).
- Interação — [PokeCenterSignText](shared-interactions.md#compartilhada-pokecentersigntext).

<a id="pewter-city-pewtercitymuseumsigntext"></a>
#### [Placa — Museum](../../../../data/maps/objects/PewterCity.asm#L25)

- Posição — (15, 9).
- Diálogo — *“PEWTER MUSEUM OF SCIENCE”* · [Texto](../../../../text/PewterCity.asm#L99)
- Rotina — [Interação](../../../../scripts/PewterCity.asm#L318).

<a id="pewter-city-pewtercitygymsigntext"></a>
#### [Placa — Gym](../../../../data/maps/objects/PewterCity.asm#L26)

- Posição — (11, 17).
- Diálogo — *“PEWTER CITY Pokémon GYM LEADER: BROCK The Rock Solid Pokémon Trainer!”* · [Texto](../../../../text/PewterCity.asm#L104)
- Rotina — [Interação](../../../../scripts/PewterCity.asm#L322).

<a id="pewter-city-pewtercitysigntext"></a>
#### [Placa](../../../../data/maps/objects/PewterCity.asm#L27)

- Posição — (25, 23).
- Diálogo — *“PEWTER CITY A Stone Gray City”* · [Texto](../../../../text/PewterCity.asm#L113)
- Rotina — [Interação](../../../../scripts/PewterCity.asm#L326).

<a id="museum-1f"></a>
## Museum 1F

Mapa — [Objetos e entradas](../../../../data/maps/objects/Museum1F.asm). · [Cabeçalho](../../../../data/maps/headers/Museum1F.asm) · [Script do mapa](../../../../scripts/Museum1F.asm)

### Acessos

- (10, 7) → mapa de origem · entrada 1.
- (11, 7) → mapa de origem · entrada 1.
- (16, 7) → mapa de origem · entrada 2.
- (17, 7) → mapa de origem · entrada 2.
- (7, 7) → [Museum 2F](pewter-city.md#museum-2f) · entrada 1.

### NPCs e objetos

<a id="museum-1f-museum1fscientist1text"></a>
#### [Cientista](../../../../data/maps/objects/Museum1F.asm#L2)

- Sprite — [Cientista](../../../../data/maps/objects/Museum1F.asm#L23).
- Posição — (12, 4).
- Diálogo — *“Come again!”* · [Texto](../../../../text/Museum1F.asm#L1)
- Diálogo — *“It's ¥50 for a child's ticket. Would you like to come in?”* · [Texto](../../../../text/Museum1F.asm#L5)
- Diálogo — *“Right, ¥50! Thank you!”* · [Texto](../../../../text/Museum1F.asm#L13)
- Diálogo — *“You don't have enough money.”* · [Texto](../../../../text/Museum1F.asm#L18)
- Diálogo — *“You can't sneak in the back way! Oh, whatever! Do you know what AMBER is?”* · [Texto](../../../../text/Museum1F.asm#L23)
- Diálogo — *“There's a lab somewhere trying to resurrect ancient Pokémon from AMBER.”* · [Texto](../../../../text/Museum1F.asm#L32)
- Diálogo — *“AMBER is fossil- ized tree sap.”* · [Texto](../../../../text/Museum1F.asm#L40)
- Diálogo — *“Please go to the other side!”* · [Texto](../../../../text/Museum1F.asm#L45)
- Diálogo — *“Take plenty of time to look!”* · [Texto](../../../../text/Museum1F.asm#L50)
- Rotina — [Interação](../../../../scripts/Museum1F.asm#L79).

<a id="museum-1f-museum1fgamblertext"></a>
#### [Apostador](../../../../data/maps/objects/Museum1F.asm#L3)

- Sprite — [Apostador](../../../../data/maps/objects/Museum1F.asm#L24).
- Posição — (1, 4).
- Diálogo — *“That is one magnificent fossil!”* · [Texto](../../../../text/Museum1F.asm#L55)
- Rotina — [Interação](../../../../scripts/Museum1F.asm#L84).

<a id="museum-1f-museum1fscientist2text"></a>
#### [Cientista](../../../../data/maps/objects/Museum1F.asm#L4)

- Sprite — [Cientista](../../../../data/maps/objects/Museum1F.asm#L25).
- Posição — (15, 2).
- Diálogo — *“Ssh! I think that this chunk of AMBER contains Pokémon DNA! It would be great if Pokémon could be resurrected from it! But, my colleagues just ignore me! So, I have a favor to ask! Take this to a Pokémon LAB and get it examined!”* · [Texto](../../../../text/Museum1F.asm#L61)
- Ao receber — *“&lt;PLAYER&gt; received OLD AMBER!”* · [Texto](../../../../text/Museum1F.asm#L83)
- Diálogo — *“Ssh! Get the OLD AMBER checked!”* · [Texto](../../../../text/Museum1F.asm#L88)
- Diálogo — *“You don't have space for this!”* · [Texto](../../../../text/Museum1F.asm#L93)
- Rotina — [Interação](../../../../scripts/Museum1F.asm#L89).

<a id="museum-1f-museum1fscientist3text"></a>
#### [Cientista](../../../../data/maps/objects/Museum1F.asm#L5)

- Sprite — [Cientista](../../../../data/maps/objects/Museum1F.asm#L26).
- Posição — (17, 4).
- Diálogo — *“We are proud of 2 fossils of very rare, prehistoric Pokémon!”* · [Texto](../../../../text/Museum1F.asm#L98)
- Rotina — [Interação](../../../../scripts/Museum1F.asm#L94).

<a id="museum-1f-museum1foldambertext"></a>
#### [Old Amber](../../../../data/maps/objects/Museum1F.asm#L6)

- Sprite — [Old Amber](../../../../data/maps/objects/Museum1F.asm#L27).
- Posição — (16, 2).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/Museum1F_2.asm#L146).
- Diálogo — *“The AMBER is clear and gold!”* · [Texto](../../../../text/Museum1F.asm#L105)
- Rotina — [Interação](../../../../scripts/Museum1F.asm#L99).

<a id="museum-1f-museum1fsupernerdtext"></a>
<a id="museum-1f-museum1fsupernerdbeforetext"></a>
<a id="museum-1f-museum1fsupernerdaftertext"></a>
<a id="museum-1f-museum1frematchlockedtext"></a>
<a id="museum-1f-museum1freceivedhelixtext"></a>
<a id="museum-1f-museum1freceiveddometext"></a>
#### [Super Nerd](../../../../data/maps/objects/Museum1F.asm#L7)

- Sprite — [Super Nerd](../../../../data/maps/objects/Museum1F.asm#L28).
- Posição — (8, 2).
- Equipe — Growlithe niv. 37, Vulpix niv. 37. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Diálogo — *“He is studying the fossils for now.”* · [Texto](../../../../scripts/Museum1F.asm#L151)
- Ao receber — *“You received the HELIX FOSSIL!”* · [Texto](../../../../scripts/Museum1F.asm#L157)
- Ao receber — *“You received the DOME FOSSIL!”* · [Texto](../../../../scripts/Museum1F.asm#L163)
- Antes do evento — *“Let's settle this fossil debate!”* · [Texto](../../../../scripts/Museum1F.asm#L141)
- Após o evento — *“You've made your point!”* · [Texto](../../../../scripts/Museum1F.asm#L146)
- Rotina — [Interação](../../../../scripts/Museum1F.asm#L104).

<a id="museum-1f-museum1ffossilresearchertext"></a>
#### [Cientista](../../../../data/maps/objects/Museum1F.asm#L8)

- Sprite — [Cientista](../../../../data/maps/objects/Museum1F.asm#L29).
- Posição — (13, 2).
- Diálogo — *“I can revive fossils for you here, too. Bring me a fossil when you find one. You need CUT to reach the Old Amber here. The revival is still in progress. Your fossil is back to life!”* · [Texto](../../../../scripts/Museum1F.asm#L169)
- Rotina — [Interação](../../../../scripts/Museum1F.asm#L169).


### Interações ocultas e cenário

#### Fóssil de Aerodactyl

- Posição — (2, 3).
- [Declaração](../../../../data/events/hidden_events.asm#L361) · [Rotina](../../../../engine/events/hidden_events/museum_fossils.asm#L1).
- Ação — Exibe a imagem do fóssil.
- *“AERODACTYL Fossil A primitive and rare Pokémon.”* · [Texto](../../../../data/text/text_2.asm#L630)

#### Fóssil de Kabutops

- Posição — (2, 6).
- [Declaração](../../../../data/events/hidden_events.asm#L362) · [Rotina](../../../../engine/events/hidden_events/museum_fossils.asm#L13).
- Ação — Exibe a imagem do fóssil.
- *“KABUTOPS Fossil A primitive and rare Pokémon.”* · [Texto](../../../../data/text/text_2.asm#L636)

<a id="museum-2f"></a>
## Museum 2F

Mapa — [Objetos e entradas](../../../../data/maps/objects/Museum2F.asm). · [Cabeçalho](../../../../data/maps/headers/Museum2F.asm) · [Script do mapa](../../../../scripts/Museum2F.asm)

### Acessos

- (7, 7) → [Museum 1F](pewter-city.md#museum-1f) · entrada 5.

### NPCs e objetos

<a id="museum-2f-museum2fyoungstertext"></a>
#### [Jovem treinador](../../../../data/maps/objects/Museum2F.asm#L2)

- Sprite — [Jovem treinador](../../../../data/maps/objects/Museum2F.asm#L19).
- Posição — (1, 7).
- Movimento — Horizontal.
- Diálogo — *“MOON STONE? What's so special about it?”* · [Texto](../../../../text/Museum2F.asm#L1)
- Rotina — [Interação](../../../../scripts/Museum2F.asm#L15).

<a id="museum-2f-museum2fgrampstext"></a>
#### [Senhor idoso](../../../../data/maps/objects/Museum2F.asm#L3)

- Sprite — [Senhor idoso](../../../../data/maps/objects/Museum2F.asm#L20).
- Posição — (0, 5).
- Diálogo — *“July 20, 1969! The 1st lunar landing! I bought a color TV to watch it!”* · [Texto](../../../../text/Museum2F.asm#L8)
- Rotina — [Interação](../../../../scripts/Museum2F.asm#L19).

<a id="museum-2f-museum2fscientisttext"></a>
#### [Cientista](../../../../data/maps/objects/Museum2F.asm#L4)

- Sprite — [Cientista](../../../../data/maps/objects/Museum2F.asm#L21).
- Posição — (7, 5).
- Diálogo — *“We have a space exhibit now.”* · [Texto](../../../../text/Museum2F.asm#L18)
- Rotina — [Interação](../../../../scripts/Museum2F.asm#L23).

<a id="museum-2f-museum2fbrunettegirltext"></a>
#### [Brunette Girl](../../../../data/maps/objects/Museum2F.asm#L5)

- Sprite — [Brunette Girl](../../../../data/maps/objects/Museum2F.asm#L22).
- Posição — (11, 5).
- Diálogo — *“I want a PIKACHU! It's so cute! I asked my Daddy to catch me one!”* · [Texto](../../../../text/Museum2F.asm#L23)
- Rotina — [Interação](../../../../scripts/Museum2F.asm#L27).

<a id="museum-2f-museum2fhikertext"></a>
<a id="museum-2f-museum2fhikertext1"></a>
<a id="museum-2f-museum2fhikertext2"></a>
<a id="museum-2f-museum2fhikertext3"></a>
#### [Montanhista](../../../../data/maps/objects/Museum2F.asm#L6)

- Sprite — [Montanhista](../../../../data/maps/objects/Museum2F.asm#L23).
- Posição — (12, 5).
- Diálogo — *“Yeah, a PIKACHU soon, I promise!”* · [Texto](../../../../text/Museum2F.asm#L31)
- Diálogo — *“I'd like to get that PIKACHU off you, but it's too attached to you.”* · [Texto](../../../../text/Museum2F.asm#L43)
- Diálogo — *“Your PIKACHU looks untamed. May I have it for my daughter?”* · [Texto](../../../../text/Museum2F.asm#L36)
- Rotina — [Interação](../../../../scripts/Museum2F.asm#L31).

### Placas e cenário

<a id="museum-2f-museum2fspaceshuttlesigntext"></a>
#### [Placa — Shuttle](../../../../data/maps/objects/Museum2F.asm#L15)

- Posição — (11, 2).
- Diálogo — *“INFINITY ENERGY ROCKET”* · [Texto](../../../../text/Museum2F.asm#L50)
- Rotina — [Interação](../../../../scripts/Museum2F.asm#L66).

<a id="museum-2f-museum2fmoonstonesigntext"></a>
#### [Placa — Stone](../../../../data/maps/objects/Museum2F.asm#L16)

- Posição — (2, 5).
- Diálogo — *“Meteorite that fell on MT.MOON. (MOON STONE?)”* · [Texto](../../../../text/Museum2F.asm#L55)
- Rotina — [Interação](../../../../scripts/Museum2F.asm#L70).

<a id="pewter-gym"></a>
## Pewter Gym

**Equipes de batalha:** [Brock](../teams/leaders/brock.md).

Mapa — [Objetos e entradas](../../../../data/maps/objects/PewterGym.asm). · [Cabeçalho](../../../../data/maps/headers/PewterGym.asm) · [Script do mapa](../../../../scripts/PewterGym.asm)

### Acessos

- (4, 13) → mapa de origem · entrada 3.
- (5, 13) → mapa de origem · entrada 3.

### NPCs e objetos

<a id="pewter-gym-pewtergymbrocktext"></a>
<a id="pewter-gym-pewtergymbrockwaittakethistext"></a>
<a id="pewter-gym-pewtergymbrockreceivedboulderbadgetext"></a>
#### [Super Nerd](../../../../data/maps/objects/PewterGym.asm#L2)

- Sprite — [Super Nerd](../../../../data/maps/objects/PewterGym.asm#L16).
- Posição — (4, 1).
- Equipe — Geodude niv. 10, Onix niv. 12. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Ao receber — *“I took you for granted. As proof of your victory, here's the BOULDERBADGE! &lt;PLAYER&gt; received the BOULDERBADGE!”* · [Texto](../../../../text/PewterGym.asm#L80)
- Diálogo — *“That's an official Pokémon LEAGUE BADGE! Its bearer's Pokémon become more powerful! The technique FLASH can now be used anytime!”* · [Texto](../../../../text/PewterGym.asm#L92)
- Antes da batalha — *“I'm BROCK! I'm PEWTER's GYM LEADER! I believe in rock hard defense and determination! That's why my Pokémon are all the rock-type! Do you still want to challenge me? Fine then! Show me your best!”* · [Texto](../../../../text/PewterGym.asm#L1)
- Diálogo — *“There are all kinds of trainers in the world! Some raise Pokémon for fights. Some see them as pets. I'm in training to become a Pokémon breeder. If you take your Pokémon training seriously, go visit the GYM in CERULEAN and test your abilities!”* · [Texto](../../../../text/PewterGym.asm#L20)
- Diálogo — *“Wait! Take this with you!”* · [Texto](../../../../text/PewterGym.asm#L41)
- Rotina — [Interação](../../../../scripts/PewterGym.asm#L99).

<a id="pewter-gym-pewtergymcooltrainermtext"></a>
<a id="pewter-gym-pewtergymcooltrainermbattletext"></a>
<a id="pewter-gym-pewtergymcooltrainermendbattletext"></a>
<a id="pewter-gym-pewtergymcooltrainermafterbattletext"></a>
#### [Treinador (masculino)](../../../../data/maps/objects/PewterGym.asm#L3)

- Sprite — [Treinador (masculino)](../../../../data/maps/objects/PewterGym.asm#L17).
- Posição — (3, 6).
- Equipe — Diglett niv. 9, Sandshrew niv. 9. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Stop right there, kid! You're still light years from facing BROCK!”* · [Texto](../../../../text/PewterGym.asm#L108)
- Ao terminar a batalha — *“Darn! Light years isn't time! It measures distance!”* · [Texto](../../../../text/PewterGym.asm#L117)
- Após a batalha — *“You're pretty hot, but not as hot as BROCK!”* · [Texto](../../../../text/PewterGym.asm#L125)
- Rotina — [Interação](../../../../scripts/PewterGym.asm#L163).

<a id="pewter-gym-pewtergymguidetext"></a>
<a id="pewter-gym-pewtergymguidepreadvicetext"></a>
<a id="pewter-gym-pewtergymguidebeginadvicetext"></a>
<a id="pewter-gym-pewtergymguideadvicetext"></a>
<a id="pewter-gym-pewtergymguidefreeservicetext"></a>
<a id="pewter-gym-pewtergymguidepostbattletext"></a>
<a id="pewter-gym-pewtergymguypikachutext"></a>
#### [Guia do ginásio](../../../../data/maps/objects/PewterGym.asm#L4)

- Sprite — [Guia do ginásio](../../../../data/maps/objects/PewterGym.asm#L18).
- Posição — (7, 10).
- Diálogo — *“Hiya! I can tell you have what it takes to become a Pokémon champ! I'm no trainer, but I can tell you how to win! Let me take you to the top!”* · [Texto](../../../../text/PewterGym.asm#L131)
- Diálogo — *“All right! Let's get happening!”* · [Texto](../../../../text/PewterGym.asm#L145)
- Diálogo — *“It's a free service! Let's get happening!”* · [Texto](../../../../text/PewterGym.asm#L162)
- Diálogo — *“The 1st Pokémon out in a match is at the top of the Pokémon LIST! By changing the order of Pokémon, matches could be made easier!”* · [Texto](../../../../text/PewterGym.asm#L150)
- Antes da batalha — *“Just as I thought! You're Pokémon champ material!”* · [Texto](../../../../text/PewterGym.asm#L168)
- Diálogo — *“All right! Let's get happening! It will be tough for your PIKACHU at this GYM! Electric attacks are harmless to BROCK's ground- type Pokémon.”* · [Texto](../../../../text/PewterGym.asm#L174)
- Rotina — [Interação](../../../../scripts/PewterGym.asm#L181).

### Cenas e interações adicionais

<a id="pewter-gym-pewtergymreceivedtm34text"></a>
#### Received TM34

- Ao receber — *“&lt;PLAYER&gt; received TM34!”* · [Texto](../../../../text/PewterGym.asm#L46)
- Após receber o item — *“A TM contains a technique that can be taught to Pokémon! A TM is good only once! So when you use one to teach a new technique, pick the Pokémon carefully! TM34 contains BIDE! Your Pokémon will absorb damage in battle then pay it back double!”* · [Texto](../../../../text/PewterGym.asm#L51)
- Rotina — [Interação](../../../../scripts/PewterGym.asm#L147).

<a id="pewter-gym-pewtergymtm34noroomtext"></a>
#### TM34 No Room

- Sem espaço na mochila — *“You don't have room for this!”* · [Texto](../../../../text/PewterGym.asm#L75)
- Rotina — [Interação](../../../../scripts/PewterGym.asm#L153).


### Interações ocultas e cenário

#### Estátua do ginásio

- Posição — (3, 10), (6, 10).
- [Declaração](../../../../data/events/hidden_events.asm#L366) · [Rotina](../../../../engine/events/hidden_events/gym_statues.asm#L1).
- Ação — A mensagem muda após obter a insígnia.
- *“Pokémon GYM LEADER: <br>WINNING TRAINERS: &lt;RIVAL&gt;”* · [Texto](../../../../data/text/text_2.asm#L142)
- *“Pokémon GYM LEADER: <br>WINNING TRAINERS: &lt;RIVAL&gt; &lt;PLAYER&gt;”* · [Texto](../../../../data/text/text_2.asm#L154)

<a id="pewter-nidoran-house"></a>
## Pewter Nidoran House

Mapa — [Objetos e entradas](../../../../data/maps/objects/PewterNidoranHouse.asm). · [Cabeçalho](../../../../data/maps/headers/PewterNidoranHouse.asm) · [Script do mapa](../../../../scripts/PewterNidoranHouse.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 4.
- (3, 7) → mapa de origem · entrada 4.

### NPCs e objetos

<a id="pewter-nidoran-house-pewternidoranhousenidorantext"></a>
#### [Pokémon](../../../../data/maps/objects/PewterNidoranHouse.asm#L2)

- Sprite — [Pokémon](../../../../data/maps/objects/PewterNidoranHouse.asm#L16).
- Posição — (4, 5).
- Diálogo — *“NIDORAN: Bowbow!”* · [Texto](../../../../text/PewterNidoranHouse.asm#L1)
- Rotina — [Interação](../../../../scripts/PewterNidoranHouse.asm#L11).

<a id="pewter-nidoran-house-pewternidoranhouselittleboytext"></a>
#### [Menino](../../../../data/maps/objects/PewterNidoranHouse.asm#L3)

- Sprite — [Menino](../../../../data/maps/objects/PewterNidoranHouse.asm#L17).
- Posição — (3, 5).
- Diálogo — *“NIDORAN sit!”* · [Texto](../../../../text/PewterNidoranHouse.asm#L5)
- Rotina — [Interação](../../../../scripts/PewterNidoranHouse.asm#L19).

<a id="pewter-nidoran-house-pewternidoranhousemiddleagedmantext"></a>
#### [Homem de meia-idade](../../../../data/maps/objects/PewterNidoranHouse.asm#L4)

- Sprite — [Homem de meia-idade](../../../../data/maps/objects/PewterNidoranHouse.asm#L18).
- Posição — (1, 2).
- Diálogo — *“Our Pokémon's an outsider, so it's hard to handle. An outsider is a Pokémon that you get in a trade. It grows fast, but it may ignore an unskilled trainer in battle! If only we had some BADGEs...”* · [Texto](../../../../text/PewterNidoranHouse.asm#L9)
- Rotina — [Interação](../../../../scripts/PewterNidoranHouse.asm#L23).

<a id="pewter-mart"></a>
## Pewter Mart

Mapa — [Objetos e entradas](../../../../data/maps/objects/PewterMart.asm). · [Cabeçalho](../../../../data/maps/headers/PewterMart.asm) · [Script do mapa](../../../../scripts/PewterMart.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 5.
- (4, 7) → mapa de origem · entrada 5.

### NPCs e objetos

#### [Atendente](../../../../data/maps/objects/PewterMart.asm#L2)

- Sprite — [Atendente](../../../../data/maps/objects/PewterMart.asm#L16).
- Posição — (0, 5).
- Interação — [PewterMartClerkText](shared-interactions.md#compartilhada-pewtermartclerktext)..

<a id="pewter-mart-pewtermartyoungstertext"></a>
#### [Jovem treinador](../../../../data/maps/objects/PewterMart.asm#L3)

- Sprite — [Jovem treinador](../../../../data/maps/objects/PewterMart.asm#L17).
- Posição — (3, 3).
- Movimento — Vertical.
- Diálogo — *“A shady old man got me to buy this really weird fish Pokémon! It's totally weak and it cost ¥500!”* · [Texto](../../../../text/PewterMart.asm#L1)
- Rotina — [Interação](../../../../scripts/PewterMart.asm#L13).

<a id="pewter-mart-pewtermartsupernerdtext"></a>
#### [Super Nerd](../../../../data/maps/objects/PewterMart.asm#L4)

- Sprite — [Super Nerd](../../../../data/maps/objects/PewterMart.asm#L18).
- Posição — (5, 5).
- Diálogo — *“Good things can happen if you raise Pokémon diligently, even the weak ones!”* · [Texto](../../../../text/PewterMart.asm#L11)
- Rotina — [Interação](../../../../scripts/PewterMart.asm#L23).

<a id="pewter-speech-house"></a>
## Pewter Speech House

Mapa — [Objetos e entradas](../../../../data/maps/objects/PewterSpeechHouse.asm). · [Cabeçalho](../../../../data/maps/headers/PewterSpeechHouse.asm) · [Script do mapa](../../../../scripts/PewterSpeechHouse.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 6.
- (3, 7) → mapa de origem · entrada 6.

### NPCs e objetos

<a id="pewter-speech-house-pewterspeechhousegamblertext"></a>
#### [Apostador](../../../../data/maps/objects/PewterSpeechHouse.asm#L2)

- Sprite — [Apostador](../../../../data/maps/objects/PewterSpeechHouse.asm#L15).
- Posição — (2, 3).
- Diálogo — *“Pokémon learn new techniques as they grow! But, some moves must be taught by the trainer!”* · [Texto](../../../../text/PewterSpeechHouse.asm#L1)
- Rotina — [Interação](../../../../scripts/PewterSpeechHouse.asm#L9).

<a id="pewter-speech-house-pewterspeechhouseyoungstertext"></a>
#### [Jovem treinador](../../../../data/maps/objects/PewterSpeechHouse.asm#L3)

- Sprite — [Jovem treinador](../../../../data/maps/objects/PewterSpeechHouse.asm#L16).
- Posição — (4, 5).
- Diálogo — *“Pokémon become easier to catch when they are hurt or asleep! But, it's not a sure thing!”* · [Texto](../../../../text/PewterSpeechHouse.asm#L11)
- Rotina — [Interação](../../../../scripts/PewterSpeechHouse.asm#L13).

<a id="pewter-pokecenter"></a>
## Pewter Pokecenter

Mapa — [Objetos e entradas](../../../../data/maps/objects/PewterPokecenter.asm). · [Cabeçalho](../../../../data/maps/headers/PewterPokecenter.asm) · [Script do mapa](../../../../scripts/PewterPokecenter.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 7.
- (4, 7) → mapa de origem · entrada 7.

### NPCs e objetos

<a id="pewter-pokecenter-pewterpokecenternursetext"></a>
#### [Enfermeira](../../../../data/maps/objects/PewterPokecenter.asm#L2)

- Sprite — [Enfermeira](../../../../data/maps/objects/PewterPokecenter.asm#L19).
- Posição — (3, 1).
- Rotina — [Interação](../../../../scripts/PewterPokecenter.asm#L17).

<a id="pewter-pokecenter-pewterpokecentergentlemantext"></a>
#### [Cavalheiro](../../../../data/maps/objects/PewterPokecenter.asm#L3)

- Sprite — [Cavalheiro](../../../../data/maps/objects/PewterPokecenter.asm#L20).
- Posição — (11, 7).
- Diálogo — *“What!? TEAM ROCKET is at MT.MOON? Huh? I'm on the phone! Scram!”* · [Texto](../../../../text/PewterPokecenter.asm#L1)
- Rotina — [Interação](../../../../scripts/PewterPokecenter.asm#L20).

<a id="pewter-pokecenter-pewterpokecenterjigglypufftext"></a>
#### [Jigglypuff](../../../../data/maps/objects/PewterPokecenter.asm#L4)

- Sprite — [Jigglypuff](../../../../data/maps/objects/PewterPokecenter.asm#L21).
- Posição — (1, 3).
- Diálogo — *“JIGGLYPUFF: Puu pupuu!”* · [Texto](../../../../text/PewterPokecenter.asm#L24)
- Rotina — [Interação](../../../../scripts/PewterPokecenter.asm#L24).

<a id="pewter-pokecenter-pewterpokecenterlinkreceptionisttext"></a>
#### [Recepcionista de conexão](../../../../data/maps/objects/PewterPokecenter.asm#L5)

- Sprite — [Recepcionista de conexão](../../../../data/maps/objects/PewterPokecenter.asm#L22).
- Posição — (11, 2).
- Rotina — [Interação](../../../../scripts/PewterPokecenter.asm#L29).

<a id="pewter-pokecenter-pewterpokecentercooltrainerftext"></a>
#### [Treinadora](../../../../data/maps/objects/PewterPokecenter.asm#L6)

- Sprite — [Treinadora](../../../../data/maps/objects/PewterPokecenter.asm#L23).
- Posição — (4, 3).
- Diálogo — *“Pokémon CENTERS are wonderful! They heal Pokémon completely. Even conditions like sleep, burn, poison and others are cured.”* · [Texto](../../../../text/PewterPokecenter.asm#L11)
- Rotina — [Interação](../../../../scripts/PewterPokecenter.asm#L32).

<a id="pewter-pokecenter-pewterpokecenterchanseytext"></a>
#### [Chansey](../../../../data/maps/objects/PewterPokecenter.asm#L7)

- Sprite — [Chansey](../../../../data/maps/objects/PewterPokecenter.asm#L24).
- Posição — (4, 1).
- Rotina — [Interação](../../../../scripts/PewterPokecenter.asm#L37).

### Interações ocultas e cenário

#### Pessoa no banco

- Posição — (0, 4).
- [Declaração](../../../../data/events/hidden_events.asm#L371) · [Rotina](../../../../engine/events/hidden_events/bench_guys.asm#L1).
- Ação — Fala ao interagir pelo lado indicado.
- *“Yawn!<br>When JIGGLYPUFF sings, Pokémon get drowsy...<br>...Me too... Snore...”* · [Texto](../../../../data/text/text_2.asm#L174)

#### Computador do Centro Pokémon

- Posição — (13, 3).
- [Declaração](../../../../data/events/hidden_events.asm#L372) · [Rotina](../../../../engine/events/hidden_events/pokecenter_pc.asm#L1).
- Ação — Abre o menu do computador.

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Memória científica e orgulho.
**Eventos de referência** — Yellow: museu e batalha contra Brock. Hack: notícia antiga sobre expedição de fósseis.
**Referências narrativas** — [02-viridian-pewter](../acts/02-viridian-pewter.md).
**Conhecimento local** — Funcionários conhecem acervos e expedições antigas.
**Continuidade** — A exposição prepara a descoberta dos fósseis em Mt. Moon.

- [Super Nerd](../../../../data/maps/objects/PewterCity.asm#L32) · Interação existente · [Texto](../../../../text/PewterCity.asm#L23) · [Rotina](../../../../scripts/PewterCity.asm#L209). “As camadas da rocha ajudam a estimar a idade de um fóssil.”

- [Super Nerd](../../../../data/maps/objects/PewterCity.asm#L33) · Interação existente · [Texto](../../../../text/PewterCity.asm#L48) · [Rotina](../../../../scripts/PewterCity.asm#L255). “A expedição a Mt. Moon trouxe fragmentos. Até os menores receberam uma etiqueta.”

**Exibição** — Usar a interação existente. Se a fala mencionar um acontecimento ainda não ocorrido, manter uma versão neutra até sua conclusão; confirmar a flag disponível antes de implementar a variante.

### Expansão de diálogos

Propostas adicionais para objetos existentes. Preservar as ações, condições e informações funcionais da rotina original. O trecho proposto substitui a fala de ambientação ou pode ser inserido no ponto indicado após a preservação das mensagens obrigatórias.

- [Super Nerd](../../../../data/maps/objects/Museum1F.asm#L28) · Antes da batalha; preservar o início do desafio · [Texto](../../../../scripts/Museum1F.asm#L151) · [Rotina](../../../../scripts/Museum1F.asm#L104). “Ele está estudando os fósseis agora. No museu, a idade das camadas ajuda a situar cada descoberta.”
  - Original catalogado — `He is studying the fossils for now.`.
  - Exibição — Interação existente em Museum1F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Jovem treinador](../../../../data/maps/objects/Museum2F.asm#L19) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/Museum2F.asm#L1) · [Rotina](../../../../scripts/Museum2F.asm#L15). “A Moon Stone tem uma história curiosa. Dizem que os Clefairy apareceram depois que uma caiu em Mt. Moon.”
  - Original catalogado — `MOON STONE? What's so special about it?`.
  - Exibição — Interação existente em Museum2F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Treinadora](../../../../data/maps/objects/PewterCity.asm#L30) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/PewterCity.asm#L1) · [Rotina](../../../../scripts/PewterCity.asm#L201). “Brock conhece bem o peso de cada parceiro. No ginásio, uma troca feita cedo pode mudar a batalha.”
  - Original catalogado — `It's rumored that CLEFAIRYs came from the moon! They appeared after MOON STONE fell on MT.MOON.`.
  - Exibição — Interação existente em PewterCity. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Treinador (masculino)](../../../../data/maps/objects/PewterGym.asm#L17) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/PewterGym.asm#L125) · [Rotina](../../../../scripts/PewterGym.asm#L163). “Fiquei esperando meu adversário atacar primeiro. Brock treina a defesa, mas eu ainda me adianto.”
  - Original catalogado — `You're pretty hot, but not as hot as BROCK!`.
  - Exibição — Interação existente em PewterGym. Preservar o estado e a conclusão da batalha.

- [Jovem treinador](../../../../data/maps/objects/PewterMart.asm#L17) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/PewterMart.asm#L1) · [Rotina](../../../../scripts/PewterMart.asm#L13). “Um vendedor me cobrou ¥500 por um peixe estranho. Magikarp parece fraco, mas ainda quero descobrir do que é capaz.”
  - Original catalogado — `A shady old man got me to buy this really weird fish Pokémon! It's totally weak and it cost ¥500!`.
  - Exibição — Interação existente em PewterMart. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Menino](../../../../data/maps/objects/PewterNidoranHouse.asm#L17) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/PewterNidoranHouse.asm#L5) · [Rotina](../../../../scripts/PewterNidoranHouse.asm#L19). “Nidoran, sente aqui. Eles escutam melhor quando falo baixinho.”
  - Original catalogado — `NIDORAN sit!`.
  - Exibição — Interação existente em PewterNidoranHouse. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cavalheiro](../../../../data/maps/objects/PewterPokecenter.asm#L20) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/PewterPokecenter.asm#L1) · [Rotina](../../../../scripts/PewterPokecenter.asm#L20). “Ouvi ao telefone que a Rocket está em Mt. Moon. Preciso terminar esta ligação antes de contar tudo.”
  - Original catalogado — `What!? TEAM ROCKET is at MT.MOON? Huh? I'm on the phone! Scram!`.
  - Exibição — Interação existente em PewterPokecenter. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Apostador](../../../../data/maps/objects/PewterSpeechHouse.asm#L15) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/PewterSpeechHouse.asm#L1) · [Rotina](../../../../scripts/PewterSpeechHouse.asm#L9). “Algumas técnicas aparecem quando o Pokémon cresce. Outras precisam ser ensinadas pelo treinador.”
  - Original catalogado — `Pokémon learn new techniques as they grow! But, some moves must be taught by the trainer!`.
  - Exibição — Interação existente em PewterSpeechHouse. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cientista](../../../../data/maps/objects/Museum1F.asm#L23) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/Museum1F.asm#L1) · [Rotina](../../../../scripts/Museum1F.asm#L79). “Volte quando quiser ao museu. As etiquetas ajudam a relacionar cada exposição à expedição de origem.”
  - Original catalogado — `Come again!`.
  - Exibição — Interação existente em Museum1F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Senhor idoso](../../../../data/maps/objects/Museum2F.asm#L20) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/Museum2F.asm#L8) · [Rotina](../../../../scripts/Museum2F.asm#L19). “Comprei uma TV colorida para acompanhar a notícia do pouso lunar. Ainda lembro da sala cheia de gente.”
  - Original catalogado — `July 20, 1969! The 1st lunar landing! I bought a color TV to watch it!`.
  - Exibição — Interação existente em Museum2F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Treinador (masculino)](../../../../data/maps/objects/PewterCity.asm#L31) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/PewterCity.asm#L11) · [Rotina](../../../../scripts/PewterCity.asm#L205). “Brock é um dos treinadores mais dedicados daqui. Ele observa a defesa antes de escolher a hora de atacar.”
  - Original catalogado — `There aren't many serious Pokémon trainers here! They're all like BUG CATCHERs, but PEWTER GYM's BROCK is totally into it!`.
  - Exibição — Interação existente em PewterCity. Manter as condições originais; conferir o ponto de inserção na rotina.
