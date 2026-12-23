# Rock Tunnel

## Descrição

Túnel entre as rotas 9 e 10.

<a id="rock-tunnel-pokecenter"></a>
## Rock Tunnel Pokecenter

Mapa — [Objetos e entradas](../../../../data/maps/objects/RockTunnelPokecenter.asm). · [Cabeçalho](../../../../data/maps/headers/RockTunnelPokecenter.asm) · [Script do mapa](../../../../scripts/RockTunnelPokecenter.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 1.
- (4, 7) → mapa de origem · entrada 1.

### NPCs e objetos

<a id="rock-tunnel-pokecenter-rocktunnelpokecenternursetext"></a>
#### [Enfermeira](../../../../data/maps/objects/RockTunnelPokecenter.asm#L2)

- Sprite — [Enfermeira](../../../../data/maps/objects/RockTunnelPokecenter.asm#L18).
- Posição — (3, 1).
- Rotina — [Interação](../../../../scripts/RockTunnelPokecenter.asm#L13).

<a id="rock-tunnel-pokecenter-rocktunnelpokecentergentlemantext"></a>
#### [Cavalheiro](../../../../data/maps/objects/RockTunnelPokecenter.asm#L3)

- Sprite — [Cavalheiro](../../../../data/maps/objects/RockTunnelPokecenter.asm#L19).
- Posição — (7, 3).
- Diálogo — *“The element types of Pokémon make them stronger than some types and weaker than others!”* · [Texto](../../../../text/RockTunnelPokecenter.asm#L1)
- Rotina — [Interação](../../../../scripts/RockTunnelPokecenter.asm#L16).

<a id="rock-tunnel-pokecenter-rocktunnelpokecenterfishertext"></a>
#### [Pescador](../../../../data/maps/objects/RockTunnelPokecenter.asm#L4)

- Sprite — [Pescador](../../../../data/maps/objects/RockTunnelPokecenter.asm#L20).
- Posição — (2, 5).
- Diálogo — *“I sold a useless NUGGET for ¥5000!”* · [Texto](../../../../text/RockTunnelPokecenter.asm#L10)
- Rotina — [Interação](../../../../scripts/RockTunnelPokecenter.asm#L20).

<a id="rock-tunnel-pokecenter-rocktunnelpokecenterlinkreceptionisttext"></a>
#### [Recepcionista de conexão](../../../../data/maps/objects/RockTunnelPokecenter.asm#L5)

- Sprite — [Recepcionista de conexão](../../../../data/maps/objects/RockTunnelPokecenter.asm#L21).
- Posição — (11, 2).
- Rotina — [Interação](../../../../scripts/RockTunnelPokecenter.asm#L24).

<a id="rock-tunnel-pokecenter-rocktunnelpokecenterchanseytext"></a>
#### [Chansey](../../../../data/maps/objects/RockTunnelPokecenter.asm#L6)

- Sprite — [Chansey](../../../../data/maps/objects/RockTunnelPokecenter.asm#L22).
- Posição — (4, 1).
- Rotina — [Interação](../../../../scripts/RockTunnelPokecenter.asm#L27).


### Interações ocultas e cenário

#### Pessoa no banco

- Posição — (0, 4).
- [Declaração](../../../../data/events/hidden_events.asm#L217) · [Rotina](../../../../engine/events/hidden_events/bench_guys.asm#L1).
- Ação — Fala ao interagir pelo lado indicado.
- *“I heard that GHOSTs haunt LAVENDER TOWN!”* · [Texto](../../../../data/text/text_2.asm#L208)

#### Computador do Centro Pokémon

- Posição — (13, 3).
- [Declaração](../../../../data/events/hidden_events.asm#L218) · [Rotina](../../../../engine/events/hidden_events/pokecenter_pc.asm#L1).
- Ação — Abre o menu do computador.

<a id="rock-tunnel-1f"></a>
## Rock Tunnel 1F

Mapa — [Objetos e entradas](../../../../data/maps/objects/RockTunnel1F.asm). · [Cabeçalho](../../../../data/maps/headers/RockTunnel1F.asm) · [Script do mapa](../../../../scripts/RockTunnel1F.asm)

### Acessos

- (15, 3) → mapa de origem · entrada 2.
- (15, 0) → mapa de origem · entrada 2.
- (15, 33) → mapa de origem · entrada 3.
- (15, 35) → mapa de origem · entrada 3.
- (37, 3) → [Rock Tunnel B1F](rock-tunnel.md#rock-tunnel-b1f) · entrada 1.
- (5, 3) → [Rock Tunnel B1F](rock-tunnel.md#rock-tunnel-b1f) · entrada 2.
- (17, 11) → [Rock Tunnel B1F](rock-tunnel.md#rock-tunnel-b1f) · entrada 3.
- (37, 17) → [Rock Tunnel B1F](rock-tunnel.md#rock-tunnel-b1f) · entrada 4.

### NPCs e objetos

<a id="rock-tunnel-1f-rocktunnel1fhiker1text"></a>
<a id="rock-tunnel-1f-rocktunnel1fhiker1battletext"></a>
<a id="rock-tunnel-1f-rocktunnel1fhiker1endbattletext"></a>
<a id="rock-tunnel-1f-rocktunnel1fhiker1afterbattletext"></a>
#### [Montanhista](../../../../data/maps/objects/RockTunnel1F.asm#L2)

- Sprite — [Montanhista](../../../../data/maps/objects/RockTunnel1F.asm#L27).
- Posição — (7, 5).
- Equipe — Geodude niv. 19, Machop niv. 19, Geodude niv. 19, Geodude niv. 19. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“This tunnel goes a long way, kid!”* · [Texto](../../../../text/RockTunnel1F.asm#L1)
- Ao terminar a batalha — *“Doh! You win!”* · [Texto](../../../../text/RockTunnel1F.asm#L6)
- Após a batalha — *“Watch for ONIX! It can put the squeeze on you!”* · [Texto](../../../../text/RockTunnel1F.asm#L11)
- Rotina — [Interação](../../../../scripts/RockTunnel1F.asm#L45).

<a id="rock-tunnel-1f-rocktunnel1fhiker2text"></a>
<a id="rock-tunnel-1f-rocktunnel1fhiker2battletext"></a>
<a id="rock-tunnel-1f-rocktunnel1fhiker2endbattletext"></a>
<a id="rock-tunnel-1f-rocktunnel1fhiker2afterbattletext"></a>
#### [Montanhista](../../../../data/maps/objects/RockTunnel1F.asm#L3)

- Sprite — [Montanhista](../../../../data/maps/objects/RockTunnel1F.asm#L28).
- Posição — (5, 16).
- Equipe — Onix niv. 20, Onix niv. 20, Geodude niv. 20. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Hmm. Maybe I'm lost in here...”* · [Texto](../../../../text/RockTunnel1F.asm#L17)
- Ao terminar a batalha — *“Ease up! What am I doing? Which way is out?”* · [Texto](../../../../text/RockTunnel1F.asm#L22)
- Após a batalha — *“That sleeping Pokémon on ROUTE 12 forced me to take this detour.”* · [Texto](../../../../text/RockTunnel1F.asm#L28)
- Rotina — [Interação](../../../../scripts/RockTunnel1F.asm#L50).

<a id="rock-tunnel-1f-rocktunnel1fhiker3text"></a>
<a id="rock-tunnel-1f-rocktunnel1fhiker3battletext"></a>
<a id="rock-tunnel-1f-rocktunnel1fhiker3endbattletext"></a>
<a id="rock-tunnel-1f-rocktunnel1fhiker3afterbattletext"></a>
#### [Montanhista](../../../../data/maps/objects/RockTunnel1F.asm#L4)

- Sprite — [Montanhista](../../../../data/maps/objects/RockTunnel1F.asm#L29).
- Posição — (17, 15).
- Equipe — Geodude niv. 21, Graveler niv. 21. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Outsiders like you need to show me some respect!”* · [Texto](../../../../text/RockTunnel1F.asm#L35)
- Ao terminar a batalha — *“I give!”* · [Texto](../../../../text/RockTunnel1F.asm#L41)
- Após a batalha — *“You're talented enough to hike!”* · [Texto](../../../../text/RockTunnel1F.asm#L45)
- Rotina — [Interação](../../../../scripts/RockTunnel1F.asm#L55).

<a id="rock-tunnel-1f-rocktunnel1fsupernerdtext"></a>
<a id="rock-tunnel-1f-rocktunnel1fsupernerdbattletext"></a>
<a id="rock-tunnel-1f-rocktunnel1fsupernerdendbattletext"></a>
<a id="rock-tunnel-1f-rocktunnel1fsupernerdafterbattletext"></a>
#### [Super Nerd](../../../../data/maps/objects/RockTunnel1F.asm#L5)

- Sprite — [Super Nerd](../../../../data/maps/objects/RockTunnel1F.asm#L30).
- Posição — (23, 8).
- Equipe — Cubone niv. 23, Slowpoke niv. 23. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Pokémon fight! Ready, go!”* · [Texto](../../../../text/RockTunnel1F.asm#L50)
- Ao terminar a batalha — *“Game over!”* · [Texto](../../../../text/RockTunnel1F.asm#L55)
- Após a batalha — *“Oh well, I'll get a ZUBAT as I go!”* · [Texto](../../../../text/RockTunnel1F.asm#L60)
- Rotina — [Interação](../../../../scripts/RockTunnel1F.asm#L60).

<a id="rock-tunnel-1f-rocktunnel1fcooltrainerf1text"></a>
<a id="rock-tunnel-1f-rocktunnel1fcooltrainerf1battletext"></a>
<a id="rock-tunnel-1f-rocktunnel1fcooltrainerf1endbattletext"></a>
<a id="rock-tunnel-1f-rocktunnel1fcooltrainerf1afterbattletext"></a>
#### [Treinadora](../../../../data/maps/objects/RockTunnel1F.asm#L6)

- Sprite — [Treinadora](../../../../data/maps/objects/RockTunnel1F.asm#L31).
- Posição — (37, 21).
- Equipe — Bellsprout niv. 22, Clefairy niv. 22. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Eek! Don't try anything funny in the dark!”* · [Texto](../../../../text/RockTunnel1F.asm#L65)
- Ao terminar a batalha — *“It was too dark!”* · [Texto](../../../../text/RockTunnel1F.asm#L71)
- Após a batalha — *“I saw a MACHOP in this tunnel!”* · [Texto](../../../../text/RockTunnel1F.asm#L76)
- Rotina — [Interação](../../../../scripts/RockTunnel1F.asm#L65).

<a id="rock-tunnel-1f-rocktunnel1fcooltrainerf2text"></a>
<a id="rock-tunnel-1f-rocktunnel1fcooltrainerf2battletext"></a>
<a id="rock-tunnel-1f-rocktunnel1fcooltrainerf2endbattletext"></a>
<a id="rock-tunnel-1f-rocktunnel1fcooltrainerf2afterbattletext"></a>
#### [Treinadora](../../../../data/maps/objects/RockTunnel1F.asm#L7)

- Sprite — [Treinadora](../../../../data/maps/objects/RockTunnel1F.asm#L32).
- Posição — (22, 24).
- Equipe — Meowth niv. 20, Oddish niv. 20, Pidgey niv. 20. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“I came this far for Pokémon!”* · [Texto](../../../../text/RockTunnel1F.asm#L81)
- Ao terminar a batalha — *“I'm out of Pokémon!”* · [Texto](../../../../text/RockTunnel1F.asm#L86)
- Após a batalha — *“You looked cute and harmless!”* · [Texto](../../../../text/RockTunnel1F.asm#L91)
- Rotina — [Interação](../../../../scripts/RockTunnel1F.asm#L70).

<a id="rock-tunnel-1f-rocktunnel1fcooltrainerf3text"></a>
<a id="rock-tunnel-1f-rocktunnel1fcooltrainerf3battletext"></a>
<a id="rock-tunnel-1f-rocktunnel1fcooltrainerf3endbattletext"></a>
<a id="rock-tunnel-1f-rocktunnel1fcooltrainerf3afterbattletext"></a>
#### [Treinadora](../../../../data/maps/objects/RockTunnel1F.asm#L8)

- Sprite — [Treinadora](../../../../data/maps/objects/RockTunnel1F.asm#L33).
- Posição — (32, 24).
- Equipe — Pidgey niv. 19, Rattata niv. 19, Rattata niv. 19, Bellsprout niv. 19. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“You have Pokémon! Let's start!”* · [Texto](../../../../text/RockTunnel1F.asm#L96)
- Ao terminar a batalha — *“You play hard!”* · [Texto](../../../../text/RockTunnel1F.asm#L101)
- Após a batalha — *“Whew! I'm all sweaty now!”* · [Texto](../../../../text/RockTunnel1F.asm#L106)
- Rotina — [Interação](../../../../scripts/RockTunnel1F.asm#L75).

### Placas e cenário

<a id="rock-tunnel-1f-rocktunnel1fsigntext"></a>
#### [Placa](../../../../data/maps/objects/RockTunnel1F.asm#L24)

- Posição — (11, 29).
- Diálogo — *“ROCK TUNNEL CERULEAN CITY - LAVENDER TOWN”* · [Texto](../../../../text/RockTunnel1F.asm#L111)
- Rotina — [Interação](../../../../scripts/RockTunnel1F.asm#L166).

### Encontros selvagens

#### Andando
Taxa de encontro — 15/256 por verificação.
[Tabela](../../../../data/wild/maps/RockTunnel1F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Zubat | 15, 17, 19, 21 | 128/256 (50,00%) |
| Geodude | 16, 18, 20 | 101/256 (39,45%) |
| Machop | 17, 19, 21 | 27/256 (10,55%) |

<a id="rock-tunnel-b1f"></a>
## Rock Tunnel B1F

Mapa — [Objetos e entradas](../../../../data/maps/objects/RockTunnelB1F.asm). · [Cabeçalho](../../../../data/maps/headers/RockTunnelB1F.asm) · [Script do mapa](../../../../scripts/RockTunnelB1F.asm)

### Acessos

- (33, 25) → [Rock Tunnel 1F](rock-tunnel.md#rock-tunnel-1f) · entrada 5.
- (27, 3) → [Rock Tunnel 1F](rock-tunnel.md#rock-tunnel-1f) · entrada 6.
- (23, 11) → [Rock Tunnel 1F](rock-tunnel.md#rock-tunnel-1f) · entrada 7.
- (3, 3) → [Rock Tunnel 1F](rock-tunnel.md#rock-tunnel-1f) · entrada 8.

### NPCs e objetos

<a id="rock-tunnel-b1f-rocktunnelb1fcooltrainerf1text"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fcooltrainerf1battletext"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fcooltrainerf1endbattletext"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fcooltrainerf1afterbattletext"></a>
#### [Treinadora](../../../../data/maps/objects/RockTunnelB1F.asm#L2)

- Sprite — [Treinadora](../../../../data/maps/objects/RockTunnelB1F.asm#L23).
- Posição — (11, 13).
- Equipe — Jigglypuff niv. 21, Pidgey niv. 21, Meowth niv. 21. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Hikers leave twigs as trail markers.”* · [Texto](../../../../text/RockTunnelB1F.asm#L1)
- Ao terminar a batalha — *“Ohhh! I did my best!”* · [Texto](../../../../text/RockTunnelB1F.asm#L6)
- Após a batalha — *“I want to go home!”* · [Texto](../../../../text/RockTunnelB1F.asm#L11)
- Rotina — [Interação](../../../../scripts/RockTunnelB1F.asm#L47).

<a id="rock-tunnel-b1f-rocktunnelb1fhiker1text"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fhiker1battletext"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fhiker1endbattletext"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fhiker1afterbattletext"></a>
#### [Montanhista](../../../../data/maps/objects/RockTunnelB1F.asm#L3)

- Sprite — [Montanhista](../../../../data/maps/objects/RockTunnelB1F.asm#L24).
- Posição — (6, 10).
- Equipe — Geodude niv. 21, Geodude niv. 21, Graveler niv. 21. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Hahaha! Can you beat my power?”* · [Texto](../../../../text/RockTunnelB1F.asm#L16)
- Ao terminar a batalha — *“Oops! Out-muscled!”* · [Texto](../../../../text/RockTunnelB1F.asm#L21)
- Após a batalha — *“I go for power because I hate thinking!”* · [Texto](../../../../text/RockTunnelB1F.asm#L26)
- Rotina — [Interação](../../../../scripts/RockTunnelB1F.asm#L53).

<a id="rock-tunnel-b1f-rocktunnelb1fsupernerd1text"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fsupernerd1battletext"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fsupernerd1endbattletext"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fsupernerd1afterbattletext"></a>
#### [Super Nerd](../../../../data/maps/objects/RockTunnelB1F.asm#L4)

- Sprite — [Super Nerd](../../../../data/maps/objects/RockTunnelB1F.asm#L25).
- Posição — (3, 5).
- Equipe — Slowpoke niv. 20, Slowpoke niv. 20, Slowpoke niv. 20. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“You have a Pokédex? I want one too!”* · [Texto](../../../../text/RockTunnelB1F.asm#L32)
- Ao terminar a batalha — *“Shoot! I'm so jealous!”* · [Texto](../../../../text/RockTunnelB1F.asm#L38)
- Após a batalha — *“When you finish your Pokédex, can I have it?”* · [Texto](../../../../text/RockTunnelB1F.asm#L43)
- Rotina — [Interação](../../../../scripts/RockTunnelB1F.asm#L59).

<a id="rock-tunnel-b1f-rocktunnelb1fsupernerd2text"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fsupernerd2battletext"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fsupernerd2endbattletext"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fsupernerd2afterbattletext"></a>
#### [Super Nerd](../../../../data/maps/objects/RockTunnelB1F.asm#L5)

- Sprite — [Super Nerd](../../../../data/maps/objects/RockTunnelB1F.asm#L26).
- Posição — (20, 21).
- Equipe — Charmander niv. 22, Cubone niv. 22. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Do you know about costume players?”* · [Texto](../../../../text/RockTunnelB1F.asm#L49)
- Ao terminar a batalha — *“Well, that's that.”* · [Texto](../../../../text/RockTunnelB1F.asm#L54)
- Após a batalha — *“Costume players dress up as Pokémon for fun.”* · [Texto](../../../../text/RockTunnelB1F.asm#L59)
- Rotina — [Interação](../../../../scripts/RockTunnelB1F.asm#L65).

<a id="rock-tunnel-b1f-rocktunnelb1fhiker2text"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fhiker2battletext"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fhiker2endbattletext"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fhiker2afterbattletext"></a>
#### [Montanhista](../../../../data/maps/objects/RockTunnelB1F.asm#L6)

- Sprite — [Montanhista](../../../../data/maps/objects/RockTunnelB1F.asm#L27).
- Posição — (30, 10).
- Equipe — Geodude niv. 25. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“My Pokémon techniques will leave you crying!”* · [Texto](../../../../text/RockTunnelB1F.asm#L65)
- Ao terminar a batalha — *“I give! You're a better technician!”* · [Texto](../../../../text/RockTunnelB1F.asm#L71)
- Após a batalha — *“In mountains, you'll often find rock-type Pokémon.”* · [Texto](../../../../text/RockTunnelB1F.asm#L77)
- Rotina — [Interação](../../../../scripts/RockTunnelB1F.asm#L71).

<a id="rock-tunnel-b1f-rocktunnelb1fcooltrainerf2text"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fcooltrainerf2battletext"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fcooltrainerf2endbattletext"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fcooltrainerf2afterbattletext"></a>
#### [Treinadora](../../../../data/maps/objects/RockTunnelB1F.asm#L7)

- Sprite — [Treinadora](../../../../data/maps/objects/RockTunnelB1F.asm#L28).
- Posição — (14, 28).
- Equipe — Oddish niv. 22, Bulbasaur niv. 22. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“I don't often come here, but I will fight you.”* · [Texto](../../../../text/RockTunnelB1F.asm#L83)
- Ao terminar a batalha — *“Oh! I lost!”* · [Texto](../../../../text/RockTunnelB1F.asm#L89)
- Após a batalha — *“I like tiny Pokémon, big ones are too scary!”* · [Texto](../../../../text/RockTunnelB1F.asm#L94)
- Rotina — [Interação](../../../../scripts/RockTunnelB1F.asm#L77).

<a id="rock-tunnel-b1f-rocktunnelb1fhiker3text"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fhiker3battletext"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fhiker3endbattletext"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fhiker3afterbattletext"></a>
#### [Montanhista](../../../../data/maps/objects/RockTunnelB1F.asm#L8)

- Sprite — [Montanhista](../../../../data/maps/objects/RockTunnelB1F.asm#L29).
- Posição — (33, 5).
- Equipe — Machop niv. 20, Onix niv. 20. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Hit me with your best shot!”* · [Texto](../../../../text/RockTunnelB1F.asm#L100)
- Ao terminar a batalha — *“Fired away!”* · [Texto](../../../../text/RockTunnelB1F.asm#L105)
- Após a batalha — *“I'll raise my Pokémon to beat yours, kid!”* · [Texto](../../../../text/RockTunnelB1F.asm#L110)
- Rotina — [Interação](../../../../scripts/RockTunnelB1F.asm#L83).

<a id="rock-tunnel-b1f-rocktunnelb1fsupernerd3text"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fsupernerd3battletext"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fsupernerd3endbattletext"></a>
<a id="rock-tunnel-b1f-rocktunnelb1fsupernerd3afterbattletext"></a>
#### [Super Nerd](../../../../data/maps/objects/RockTunnelB1F.asm#L9)

- Sprite — [Super Nerd](../../../../data/maps/objects/RockTunnelB1F.asm#L30).
- Posição — (26, 30).
- Equipe — Slowpoke niv. 25. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“I draw Pokémon when I'm home.”* · [Texto](../../../../text/RockTunnelB1F.asm#L116)
- Ao terminar a batalha — *“Whew! I'm exhausted!”* · [Texto](../../../../text/RockTunnelB1F.asm#L121)
- Após a batalha — *“I'm an artist, not a fighter.”* · [Texto](../../../../text/RockTunnelB1F.asm#L126)
- Rotina — [Interação](../../../../scripts/RockTunnelB1F.asm#L89).

### Encontros selvagens

#### Andando
Taxa de encontro — 15/256 por verificação.
[Tabela](../../../../data/wild/maps/RockTunnelB1F.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Zubat | 20–21 | 76/256 (29,69%) |
| Geodude | 17, 21 | 67/256 (26,17%) |
| Machop | 18, 20 | 52/256 (20,31%) |
| Onix | 14, 18 | 50/256 (19,53%) |
| Lickitung | 18 | 11/256 (4,30%) |

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Prudência e resistência.
**Eventos de referência** — Yellow: travessia escura com treinadores e Pokémon selvagens. Hack: sem cena própria definida.
**Conhecimento local** — Exploradores conhecem a escuridão e a dificuldade do caminho.
**Continuidade** — A Route 10 liga a passagem à usina; Lavender recebe os viajantes.

- [Cavalheiro](../../../../data/maps/objects/RockTunnelPokecenter.asm#L19) · Interação existente · [Texto](../../../../text/RockTunnelPokecenter.asm#L1) · [Rotina](../../../../scripts/RockTunnelPokecenter.asm#L16). “Na escuridão, até os passos parecem vir de outra direção.”

- [Pescador](../../../../data/maps/objects/RockTunnelPokecenter.asm#L20) · Interação existente · [Texto](../../../../text/RockTunnelPokecenter.asm#L10) · [Rotina](../../../../scripts/RockTunnelPokecenter.asm#L20). “Aprendi a iluminar a passagem antes de seguir. Meus Pokémon enxergam melhor que eu.”

**Exibição** — Usar a interação existente. Se a fala mencionar um acontecimento ainda não ocorrido, manter uma versão neutra até sua conclusão; confirmar a flag disponível antes de implementar a variante.

### Expansão de diálogos

Propostas adicionais para objetos existentes. Preservar as ações, condições e informações funcionais da rotina original. O trecho proposto substitui a fala de ambientação ou pode ser inserido no ponto indicado após a preservação das mensagens obrigatórias.

- [Treinadora](../../../../data/maps/objects/RockTunnelB1F.asm#L23) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/RockTunnelB1F.asm#L11) · [Rotina](../../../../scripts/RockTunnelB1F.asm#L47). “Uso galhos para marcar a trilha. Aqui dentro, uma marca no chão vale mais que um mapa mal desenhado.”
  - Original catalogado — `I want to go home!`.
  - Exibição — Interação existente em RockTunnelB1F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Montanhista](../../../../data/maps/objects/RockTunnel1F.asm#L27) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/RockTunnel1F.asm#L11) · [Rotina](../../../../scripts/RockTunnel1F.asm#L45). “A passagem vai longe. Aprendi a contar as curvas para saber quando estou chegando à saída.”
  - Original catalogado — `Watch for ONIX! It can put the squeeze on you!`.
  - Exibição — Interação existente em RockTunnel1F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Montanhista](../../../../data/maps/objects/RockTunnelB1F.asm#L24) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/RockTunnelB1F.asm#L26) · [Rotina](../../../../scripts/RockTunnelB1F.asm#L53). “Você percorreu a mesma distância que eu? Minha equipe precisou parar duas vezes antes do último trecho.”
  - Original catalogado — `I go for power because I hate thinking!`.
  - Exibição — Interação existente em RockTunnelB1F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Montanhista](../../../../data/maps/objects/RockTunnel1F.asm#L28) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/RockTunnel1F.asm#L28) · [Rotina](../../../../scripts/RockTunnel1F.asm#L50). “Acho que me perdi. A parede que vi antes tinha uma rachadura do tamanho da minha mão.”
  - Original catalogado — `That sleeping Pokémon on ROUTE 12 forced me to take this detour.`.
  - Exibição — Interação existente em RockTunnel1F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Super Nerd](../../../../data/maps/objects/RockTunnelB1F.asm#L25) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/RockTunnelB1F.asm#L43) · [Rotina](../../../../scripts/RockTunnelB1F.asm#L59). “Queria uma Pokédex para registrar os Pokémon do túnel. Ainda confundo alguns quando a luz é fraca.”
  - Original catalogado — `When you finish your Pokédex, can I have it?`.
  - Exibição — Interação existente em RockTunnelB1F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Montanhista](../../../../data/maps/objects/RockTunnel1F.asm#L29) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/RockTunnel1F.asm#L45) · [Rotina](../../../../scripts/RockTunnel1F.asm#L55). “Quem chega de fora precisa prestar atenção aos degraus. Já tropecei tentando andar depressa demais.”
  - Original catalogado — `You're talented enough to hike!`.
  - Exibição — Interação existente em RockTunnel1F. Manter as condições originais; conferir o ponto de inserção na rotina.
