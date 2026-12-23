# Lavender Town

## Descrição

Povoado conhecido pela Pokémon Tower e pelos moradores que cuidam de Pokémon.

## Construções

6 prédios com entrada, incluindo a torre. A contagem considera destinos com entrada no mapa; fachadas decorativas podem existir sem interior acessível. Consulte os acessos abaixo para as coordenadas.

<a id="lavender-town"></a>
## Lavender Town

Mapa — [Objetos e entradas](../../../../data/maps/objects/LavenderTown.asm). · [Cabeçalho](../../../../data/maps/headers/LavenderTown.asm) · [Script do mapa](../../../../scripts/LavenderTown.asm)

### Acessos

- Norte — [Route 10](routes/route-10.md#route-10).
- Sul — [Route 12](routes/route-12.md#route-12).
- Oeste — [Route 8](routes/route-08.md#route-8).
- (3, 5) → [Lavender Pokecenter](lavender-town.md#lavender-pokecenter) · entrada 1.
- (14, 5) → [Pokemon Tower 1F](pokemon-tower.md#pokemon-tower-1f) · entrada 1.
- (7, 9) → [Mr Fujis House](lavender-town.md#mr-fujis-house) · entrada 1.
- (15, 13) → [Lavender Mart](lavender-town.md#lavender-mart) · entrada 1.
- (3, 13) → [Lavender Cubone House](lavender-town.md#lavender-cubone-house) · entrada 1.
- (7, 13) → [Name Raters House](lavender-town.md#name-raters-house) · entrada 1.

### NPCs e objetos

<a id="lavender-town-lavendertownlittlegirltext"></a>
#### [Menina](../../../../data/maps/objects/LavenderTown.asm#L2)

- Sprite — [Menina](../../../../data/maps/objects/LavenderTown.asm#L27).
- Posição — (15, 9).
- Movimento — Livre.
- Diálogo — *“Do you believe in GHOSTs?”* · [Texto](../../../../text/LavenderTown.asm#L1)
- Diálogo — *“Really? So there are believers...”* · [Texto](../../../../text/LavenderTown.asm#L6)
- Diálogo — *“Hahaha, I guess not. That white hand on your shoulder, it's not real.”* · [Texto](../../../../text/LavenderTown.asm#L11)
- Rotina — [Interação](../../../../scripts/LavenderTown.asm#L18).

<a id="lavender-town-lavendertowncooltrainermtext"></a>
#### [Treinador (masculino)](../../../../data/maps/objects/LavenderTown.asm#L3)

- Sprite — [Treinador (masculino)](../../../../data/maps/objects/LavenderTown.asm#L28).
- Posição — (9, 10).
- Diálogo — *“This town is known as the grave site of Pokémon. Memorial services are held in Pokémon TOWER.”* · [Texto](../../../../text/LavenderTown.asm#L20)
- Rotina — [Interação](../../../../scripts/LavenderTown.asm#L44).

<a id="lavender-town-lavendertownsupernerdtext"></a>
#### [Super Nerd](../../../../data/maps/objects/LavenderTown.asm#L4)

- Sprite — [Super Nerd](../../../../data/maps/objects/LavenderTown.asm#L29).
- Posição — (8, 7).
- Movimento — Horizontal.
- Diálogo — *“GHOSTs appeared in Pokémon TOWER. I think they're the spirits of Pokémon that the ROCKETs killed.”* · [Texto](../../../../text/LavenderTown.asm#L30)
- Rotina — [Interação](../../../../scripts/LavenderTown.asm#L48).

<a id="lavender-town-lavendertowntradenpctext"></a>
#### [NPC de troca](../../../../data/maps/objects/LavenderTown.asm#L5)

- Sprite — [Super Nerd](../../../../data/maps/objects/LavenderTown.asm#L31).
- Posição — (5, 11).
- Recebe do jogador **MACHOKE** e entrega **HAUNTER** (apelido SHADE). [Diálogos](shared-interactions.md#servico-trocas) · [Dados](../../../../data/events/trades.asm).
- Rotina — [Interação](../../../../scripts/LavenderTown.asm#L68).

### Placas e cenário

<a id="lavender-town-lavendertownsigntext"></a>
#### [Placa](../../../../data/maps/objects/LavenderTown.asm#L19)

- Posição — (11, 9).
- Diálogo — *“LAVENDER TOWN The Noble Purple Town”* · [Texto](../../../../text/LavenderTown.asm#L40)
- Rotina — [Interação](../../../../scripts/LavenderTown.asm#L52).

<a id="lavender-town-lavendertownsilphscopesigntext"></a>
#### [Placa — Scope](../../../../data/maps/objects/LavenderTown.asm#L20)

- Posição — (9, 3).
- Diálogo — *“New SILPH SCOPE! Make the Invisible Plain to See! SILPH CO.”* · [Texto](../../../../text/LavenderTown.asm#L46)
- Rotina — [Interação](../../../../scripts/LavenderTown.asm#L56).

#### [Placa — Mart](../../../../data/maps/objects/LavenderTown.asm#L21)

- Posição — (16, 13).
- Interação — [MartSignText](shared-interactions.md#compartilhada-martsigntext).

#### [Placa — Pokecenter](../../../../data/maps/objects/LavenderTown.asm#L22)

- Posição — (4, 5).
- Interação — [PokeCenterSignText](shared-interactions.md#compartilhada-pokecentersigntext).

<a id="lavender-town-lavendertownpokemonhousesigntext"></a>
#### [Placa — House](../../../../data/maps/objects/LavenderTown.asm#L23)

- Posição — (5, 9).
- Diálogo — *“LAVENDER VOLUNTEER Pokémon HOUSE”* · [Texto](../../../../text/LavenderTown.asm#L55)
- Rotina — [Interação](../../../../scripts/LavenderTown.asm#L60).

<a id="lavender-town-lavendertownpokemontowersigntext"></a>
#### [Placa — Tower](../../../../data/maps/objects/LavenderTown.asm#L24)

- Posição — (17, 7).
- Diálogo — *“May the Souls of Pokémon Rest Easy Pokémon TOWER”* · [Texto](../../../../text/LavenderTown.asm#L60)
- Rotina — [Interação](../../../../scripts/LavenderTown.asm#L64).

<a id="lavender-pokecenter"></a>
## Lavender Pokecenter

Mapa — [Objetos e entradas](../../../../data/maps/objects/LavenderPokecenter.asm). · [Cabeçalho](../../../../data/maps/headers/LavenderPokecenter.asm) · [Script do mapa](../../../../scripts/LavenderPokecenter.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 1.
- (4, 7) → mapa de origem · entrada 1.

### NPCs e objetos

<a id="lavender-pokecenter-lavenderpokecenternursetext"></a>
#### [Enfermeira](../../../../data/maps/objects/LavenderPokecenter.asm#L2)

- Sprite — [Enfermeira](../../../../data/maps/objects/LavenderPokecenter.asm#L18).
- Posição — (3, 1).
- Rotina — [Interação](../../../../scripts/LavenderPokecenter.asm#L16).

<a id="lavender-pokecenter-lavenderpokecentergentlemantext"></a>
#### [Cavalheiro](../../../../data/maps/objects/LavenderPokecenter.asm#L3)

- Sprite — [Cavalheiro](../../../../data/maps/objects/LavenderPokecenter.asm#L19).
- Posição — (5, 3).
- Diálogo — *“TEAM ROCKET will do anything for the sake of gold!”* · [Texto](../../../../text/LavenderPokecenter.asm#L1)
- Rotina — [Interação](../../../../scripts/LavenderPokecenter.asm#L19).

<a id="lavender-pokecenter-lavenderpokecenterlittlegirltext"></a>
#### [Menina](../../../../data/maps/objects/LavenderPokecenter.asm#L4)

- Sprite — [Menina](../../../../data/maps/objects/LavenderPokecenter.asm#L20).
- Posição — (10, 5).
- Movimento — Horizontal.
- Diálogo — *“I saw CUBONE's mother die trying to escape from TEAM ROCKET!”* · [Texto](../../../../text/LavenderPokecenter.asm#L7)
- Rotina — [Interação](../../../../scripts/LavenderPokecenter.asm#L23).

<a id="lavender-pokecenter-lavenderpokecenterlinkreceptionisttext"></a>
#### [Recepcionista de conexão](../../../../data/maps/objects/LavenderPokecenter.asm#L5)

- Sprite — [Recepcionista de conexão](../../../../data/maps/objects/LavenderPokecenter.asm#L21).
- Posição — (11, 2).
- Rotina — [Interação](../../../../scripts/LavenderPokecenter.asm#L13).

<a id="lavender-pokecenter-lavenderpokecenterchanseytext"></a>
#### [Chansey](../../../../data/maps/objects/LavenderPokecenter.asm#L6)

- Sprite — [Chansey](../../../../data/maps/objects/LavenderPokecenter.asm#L22).
- Posição — (4, 1).
- Rotina — [Interação](../../../../scripts/LavenderPokecenter.asm#L27).


### Interações ocultas e cenário

#### Pessoa no banco

- Posição — (0, 4).
- [Declaração](../../../../data/events/hidden_events.asm#L403) · [Rotina](../../../../engine/events/hidden_events/bench_guys.asm#L1).
- Ação — Fala ao interagir pelo lado indicado.
- *“CUBONEs wear skulls, right?<br>People will pay a lot for one!”* · [Texto](../../../../data/text/text_2.asm#L193)

#### Computador do Centro Pokémon

- Posição — (13, 3).
- [Declaração](../../../../data/events/hidden_events.asm#L404) · [Rotina](../../../../engine/events/hidden_events/pokecenter_pc.asm#L1).
- Ação — Abre o menu do computador.

<a id="mr-fujis-house"></a>
## Mr Fujis House

Mapa — [Objetos e entradas](../../../../data/maps/objects/MrFujisHouse.asm). · [Cabeçalho](../../../../data/maps/headers/MrFujisHouse.asm) · [Script do mapa](../../../../scripts/MrFujisHouse.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 3.
- (3, 7) → mapa de origem · entrada 3.

### NPCs e objetos

<a id="mr-fujis-house-mrfujishousesupernerdtext"></a>
#### [Super Nerd](../../../../data/maps/objects/MrFujisHouse.asm#L2)

- Sprite — [Super Nerd](../../../../data/maps/objects/MrFujisHouse.asm#L19).
- Posição — (3, 5).
- Diálogo — *“That's odd, MR.FUJI isn't here. Where'd he go?”* · [Texto](../../../../text/MrFujisHouse.asm#L1)
- Diálogo — *“MR.FUJI had been praying alone for CUBONE's mother.”* · [Texto](../../../../text/MrFujisHouse.asm#L7)
- Rotina — [Interação](../../../../scripts/MrFujisHouse.asm#L14).

<a id="mr-fujis-house-mrfujishouselittlegirltext"></a>
#### [Menina](../../../../data/maps/objects/MrFujisHouse.asm#L3)

- Sprite — [Menina](../../../../data/maps/objects/MrFujisHouse.asm#L20).
- Posição — (6, 3).
- Diálogo — *“This is really MR.FUJI's house. He's really kind! He looks after abandoned and orphaned Pokémon!”* · [Texto](../../../../text/MrFujisHouse.asm#L13)
- Diálogo — *“It's so warm! Pokémon are so nice to hug!”* · [Texto](../../../../text/MrFujisHouse.asm#L24)
- Rotina — [Interação](../../../../scripts/MrFujisHouse.asm#L35).

<a id="mr-fujis-house-mrfujishousepsyducktext"></a>
#### [Pokémon](../../../../data/maps/objects/MrFujisHouse.asm#L4)

- Sprite — [Pokémon](../../../../data/maps/objects/MrFujisHouse.asm#L21).
- Posição — (6, 4).
- Diálogo — *“PSYDUCK: Gwappa!”* · [Texto](../../../../text/MrFujisHouse.asm#L30)
- Rotina — [Interação](../../../../scripts/MrFujisHouse.asm#L56).

<a id="mr-fujis-house-mrfujishousenidorinotext"></a>
#### [Pokémon](../../../../data/maps/objects/MrFujisHouse.asm#L5)

- Sprite — [Pokémon](../../../../data/maps/objects/MrFujisHouse.asm#L22).
- Posição — (1, 3).
- Diálogo — *“NIDORINO: Gaoo!”* · [Texto](../../../../text/MrFujisHouse.asm#L34)
- Rotina — [Interação](../../../../scripts/MrFujisHouse.asm#L63).

<a id="mr-fujis-house-mrfujishousemrfujitext"></a>
#### [Fuji](../../../../data/maps/objects/MrFujisHouse.asm#L6)

- Sprite — [Mr Fuji](../../../../data/maps/objects/MrFujisHouse.asm#L23).
- Posição — (3, 1).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Aparece durante [esta cena](../../../../scripts/PokemonTower7F.asm#L300).
- Diálogo — *“MR.FUJI: &lt;PLAYER&gt;. Your Pokédex quest may fail without love for your Pokémon. I think this may help your quest.”* · [Texto](../../../../text/MrFujisHouse.asm#L38)
- Ao receber — *“&lt;PLAYER&gt; received a [wStringBuffer] !”* · [Texto](../../../../text/MrFujisHouse.asm#L50)
- Após receber o item — *“Upon hearing # FLUTE, sleeping Pokémon will spring awake. It works on all sleeping Pokémon.”* · [Texto](../../../../text/MrFujisHouse.asm#L57)
- Sem espaço na mochila — *“You must make room for this!”* · [Texto](../../../../text/MrFujisHouse.asm#L69)
- Diálogo — *“MR.FUJI: Has my FLUTE helped you?”* · [Texto](../../../../text/MrFujisHouse.asm#L74)
- Rotina — [Interação](../../../../scripts/MrFujisHouse.asm#L70).

<a id="mr-fujis-house-mrfujishousemrfujipokedextext"></a>
#### [Pokedex](../../../../data/maps/objects/MrFujisHouse.asm#L7)

- Sprite — [Pokedex](../../../../data/maps/objects/MrFujisHouse.asm#L24).
- Posição — (3, 3).
- Diálogo — *“Pokémon Monthly Grand Prize Drawing! The application form is... Gone! It's been clipped out!”* · [Texto](../../../../text/MrFujisHouse.asm#L79)
- Rotina — [Interação](../../../../scripts/MrFujisHouse.asm#L111).


### Interações ocultas e cenário

#### Revistas

- Posição — (0, 1), (1, 1), (7, 1).
- [Declaração](../../../../data/events/hidden_events.asm#L412) · [Rotina](../../../../engine/events/hidden_events/magazines.asm#L1).
- *“Pokémon magazines!<br>Pokémon notebooks!<br>Pokémon graphs!”* · [Texto](../../../../data/text/text_2.asm#L423)

<a id="lavender-mart"></a>
## Lavender Mart

Mapa — [Objetos e entradas](../../../../data/maps/objects/LavenderMart.asm). · [Cabeçalho](../../../../data/maps/headers/LavenderMart.asm) · [Script do mapa](../../../../scripts/LavenderMart.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 4.
- (4, 7) → mapa de origem · entrada 4.

### NPCs e objetos

#### [Atendente](../../../../data/maps/objects/LavenderMart.asm#L2)

- Sprite — [Atendente](../../../../data/maps/objects/LavenderMart.asm#L16).
- Posição — (0, 5).
- Interação — [LavenderMartClerkText](shared-interactions.md#compartilhada-lavendermartclerktext)..

<a id="lavender-mart-lavendermartbaldingguytext"></a>
#### [Balding Guy](../../../../data/maps/objects/LavenderMart.asm#L3)

- Sprite — [Balding Guy](../../../../data/maps/objects/LavenderMart.asm#L17).
- Posição — (3, 4).
- Diálogo — *“I'm searching for items that raise the abilities of Pokémon during a single battle. X ATTACK, X DEFEND, X SPEED and X SPECIAL are what I'm after. Do you know where I can get them?”* · [Texto](../../../../text/LavenderMart.asm#L1)
- Rotina — [Interação](../../../../scripts/LavenderMart.asm#L10).

<a id="lavender-mart-lavendermartcooltrainermtext"></a>
#### [Treinador (masculino)](../../../../data/maps/objects/LavenderMart.asm#L4)

- Sprite — [Treinador (masculino)](../../../../data/maps/objects/LavenderMart.asm#L18).
- Posição — (7, 2).
- Diálogo — *“You know REVIVE? It revives any fainted Pokémon!”* · [Texto](../../../../text/LavenderMart.asm#L17)
- Diálogo — *“I found a NUGGET in the mountains. I thought it was useless, but it sold for ¥5000!”* · [Texto](../../../../text/LavenderMart.asm#L23)
- Rotina — [Interação](../../../../scripts/LavenderMart.asm#L14).

<a id="lavender-cubone-house"></a>
## Lavender Cubone House

Mapa — [Objetos e entradas](../../../../data/maps/objects/LavenderCuboneHouse.asm). · [Cabeçalho](../../../../data/maps/headers/LavenderCuboneHouse.asm) · [Script do mapa](../../../../scripts/LavenderCuboneHouse.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 5.
- (3, 7) → mapa de origem · entrada 5.

### NPCs e objetos

<a id="lavender-cubone-house-lavendercubonehousecubonetext"></a>
#### [Pokémon](../../../../data/maps/objects/LavenderCuboneHouse.asm#L2)

- Sprite — [Pokémon](../../../../data/maps/objects/LavenderCuboneHouse.asm#L15).
- Posição — (3, 5).
- Diálogo — *“CUBONE: Kyarugoo!”* · [Texto](../../../../text/LavenderCuboneHouse.asm#L1)
- Rotina — [Interação](../../../../scripts/LavenderCuboneHouse.asm#L10).

<a id="lavender-cubone-house-lavendercubonehousebrunettegirltext"></a>
#### [Brunette Girl](../../../../data/maps/objects/LavenderCuboneHouse.asm#L3)

- Sprite — [Brunette Girl](../../../../data/maps/objects/LavenderCuboneHouse.asm#L16).
- Posição — (2, 4).
- Diálogo — *“I hate those horrible ROCKETs! That poor CUBONE's mother... It was killed trying to escape from TEAM ROCKET!”* · [Texto](../../../../text/LavenderCuboneHouse.asm#L5)
- Diálogo — *“The GHOST of Pokémon TOWER is gone! Someone must have soothed its restless soul!”* · [Texto](../../../../text/LavenderCuboneHouse.asm#L17)
- Rotina — [Interação](../../../../scripts/LavenderCuboneHouse.asm#L17).

<a id="name-raters-house"></a>
## Name Raters House

Mapa — [Objetos e entradas](../../../../data/maps/objects/NameRatersHouse.asm). · [Cabeçalho](../../../../data/maps/headers/NameRatersHouse.asm) · [Script do mapa](../../../../scripts/NameRatersHouse.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 6.
- (3, 7) → mapa de origem · entrada 6.

### NPCs e objetos

<a id="name-raters-house-nameratershousenameratertext"></a>
#### [Silph President](../../../../data/maps/objects/NameRatersHouse.asm#L2)

- Sprite — [Silph President](../../../../data/maps/objects/NameRatersHouse.asm#L14).
- Posição — (5, 3).
- Diálogo — *“Hello, hello! I am the official NAME RATER! Want me to rate the nicknames of your Pokémon?”* · [Texto](../../../../text/NameRatersHouse.asm#L1)
- Diálogo — *“Which Pokémon should I look at?”* · [Texto](../../../../text/NameRatersHouse.asm#L11)
- Diálogo — *“[wNameBuffer] , is it? That is a decent nickname! But, would you like me to give it a nicer name? How about it?”* · [Texto](../../../../text/NameRatersHouse.asm#L16)
- Diálogo — *“Fine! What should we name it?”* · [Texto](../../../../text/NameRatersHouse.asm#L29)
- Diálogo — *“OK! This Pokémon has been renamed [wBuffer] ! That's a better name than before!”* · [Texto](../../../../text/NameRatersHouse.asm#L34)
- Diálogo — *“Fine! Come any- time you like!”* · [Texto](../../../../text/NameRatersHouse.asm#L45)
- Rotina — [Interação](../../../../scripts/NameRatersHouse.asm#L15).

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Luto e cuidado.
**Eventos de referência** — Yellow: Pokémon Tower e espíritos. Hack: Blue protege Cubone e Ghost Marowak pode ser capturada.
**Referências narrativas** — [06-lavender](../acts/06-lavender.md).
**Conhecimento local** — Moradores conhecem o luto e os relatos da torre.
**Continuidade** — Pallet apresenta confiança; aqui a perda torna o vínculo visível.

- [Menina](../../../../data/maps/objects/LavenderTown.asm#L27) · Interação existente · [Texto](../../../../text/LavenderTown.asm#L1) · [Rotina](../../../../scripts/LavenderTown.asm#L18). “Cubone ainda procura a mãe. Tem gente que sobe a torre só para deixar flores.”

- [Super Nerd](../../../../data/maps/objects/LavenderTown.asm#L29) · Interação existente · [Texto](../../../../text/LavenderTown.asm#L30) · [Rotina](../../../../scripts/LavenderTown.asm#L48). “Quem cuida dos Pokémon daqui aprende a respeitar o silêncio deles.”

**Exibição** — O relato sobre Cubone pertence ao período anterior à sua saída da torre. Após a cena, adaptar para uma lembrança. Condição depende da cena da hack.

### Variantes por progresso

- **Após a saída de Blue com Cubone** · [Menina](../../../../data/maps/objects/LavenderTown.asm#L27) — “O pequeno Cubone saiu com um treinador. Espero que encontrem um lugar tranquilo.”

Propostas de exibição. As variantes locais usam a interação vinculada; as cenas planejadas dependem dos eventos da hack. Confirmar a presença antes de implementar.

### Expansão de diálogos

Propostas adicionais para objetos existentes. Preservar as ações, condições e informações funcionais da rotina original. O trecho proposto substitui a fala de ambientação ou pode ser inserido no ponto indicado após a preservação das mensagens obrigatórias.

- [Cavalheiro](../../../../data/maps/objects/LavenderPokecenter.asm#L19) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/LavenderPokecenter.asm#L1) · [Rotina](../../../../scripts/LavenderPokecenter.asm#L19). “A Rocket tem fama de fazer qualquer coisa por dinheiro. O silêncio da torre mudou desde que chegaram.”
  - Original catalogado — `TEAM ROCKET will do anything for the sake of gold!`.
  - Exibição — Interação existente em LavenderPokecenter. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Super Nerd](../../../../data/maps/objects/MrFujisHouse.asm#L19) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/MrFujisHouse.asm#L1) · [Rotina](../../../../scripts/MrFujisHouse.asm#L14). “Mr. Fuji não está em casa. Costumava receber aqui quem precisava de ajuda com Pokémon.”
  - Original catalogado — `That's odd, MR.FUJI isn't here. Where'd he go?`.
  - Exibição — Interação existente em MrFujisHouse. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Brunette Girl](../../../../data/maps/objects/LavenderCuboneHouse.asm#L16) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/LavenderCuboneHouse.asm#L5) · [Rotina](../../../../scripts/LavenderCuboneHouse.asm#L17). “A mãe de Cubone tentou protegê-lo da Rocket. Ainda penso no que ele deve ter sentido.”
  - Original catalogado — `I hate those horrible ROCKETs! That poor CUBONE's mother... It was killed trying to escape from TEAM ROCKET!`.
  - Exibição — Interação existente em LavenderCuboneHouse. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Treinador (masculino)](../../../../data/maps/objects/LavenderMart.asm#L18) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/LavenderMart.asm#L17) · [Rotina](../../../../scripts/LavenderMart.asm#L14). “Revive recupera um Pokémon desmaiado. Sempre levo um comigo, embora algumas perdas não tenham volta.”
  - Original catalogado — `You know REVIVE? It revives any fainted Pokémon!`.
  - Exibição — Interação existente em LavenderMart. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Treinador (masculino)](../../../../data/maps/objects/LavenderTown.asm#L28) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/LavenderTown.asm#L20) · [Rotina](../../../../scripts/LavenderTown.asm#L44). “As famílias vêm à torre lembrar seus Pokémon. Cada andar guarda um jeito diferente de se despedir.”
  - Original catalogado — `This town is known as the grave site of Pokémon. Memorial services are held in Pokémon TOWER.`.
  - Exibição — Interação existente em LavenderTown. Manter as condições originais; conferir o ponto de inserção na rotina.
