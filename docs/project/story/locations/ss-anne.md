# SS Anne

## Descrição

Navio atracado em Vermilion. Seus corredores, quartos e demais áreas são registrados pelos mapas internos.


## Narrativa da hack

A Equipe Rocket toma o SS Anne durante a visita a Vermilion. O navio permanece na doca por causa do assalto. O jogador enfrenta agentes nos corredores e nos quartos até chegar ao último quarto.

### Primeiro encontro com Giovanni

Giovanni encontra o protagonista no último quarto. Ele comenta que tem negócios para resolver em Cinnabar e encerra a conversa. O confronto com Giovanni em Celadon acontece mais tarde.

> GIOVANNI: Você chegou longe. Tenho negócios para resolver em Cinnabar. Não tenho mais tempo para esta visita.

### Caminhão da doca

Ao interagir com o caminhão, o jogador lê a descrição e recebe a Old Amber.

> É um caminhão abandonado com diversos fósseis antigos.

A vitória contra Giovanni em Celadon libera o encontro com Mew sob o caminhão. A obtenção da Old Amber e o encontro com Mew são interações distintas. Ver decisões sobre a Rocket.

## Atos relacionados

- [Ato 05-vermilion](../acts/05-vermilion.md)

<a id="ss-anne-1f"></a>
## SS Anne 1F

Mapa — [Objetos e entradas](../../../../data/maps/objects/SSAnne1F.asm). · [Cabeçalho](../../../../data/maps/headers/SSAnne1F.asm) · [Script do mapa](../../../../scripts/SSAnne1F.asm)

### Acessos

- (26, 0) → [Vermilion Dock](vermilion-city.md#vermilion-dock) · entrada 2.
- (27, 0) → [Vermilion Dock](vermilion-city.md#vermilion-dock) · entrada 2.
- (31, 8) → [SS Anne 1F Rooms](ss-anne.md#ss-anne-1f-rooms) · entrada 1.
- (23, 8) → [SS Anne 1F Rooms](ss-anne.md#ss-anne-1f-rooms) · entrada 2.
- (19, 8) → [SS Anne 1F Rooms](ss-anne.md#ss-anne-1f-rooms) · entrada 3.
- (15, 8) → [SS Anne 1F Rooms](ss-anne.md#ss-anne-1f-rooms) · entrada 4.
- (11, 8) → [SS Anne 1F Rooms](ss-anne.md#ss-anne-1f-rooms) · entrada 5.
- (7, 8) → [SS Anne 1F Rooms](ss-anne.md#ss-anne-1f-rooms) · entrada 6.
- (2, 6) → [SS Anne 2F](ss-anne.md#ss-anne-2f) · entrada 7.
- (37, 15) → [SS Anne B1F](ss-anne.md#ss-anne-b1f) · entrada 6.
- (3, 16) → [SS Anne Kitchen](ss-anne.md#ss-anne-kitchen) · entrada 1.

### NPCs e objetos

<a id="ss-anne-1f-ssanne1fwaitertext"></a>
#### [Waiter](../../../../data/maps/objects/SSAnne1F.asm#L2)

- Sprite — [Waiter](../../../../data/maps/objects/SSAnne1F.asm#L24).
- Posição — (12, 6).
- Movimento — Horizontal.
- Diálogo — *“Bonjour! I am le waiter on this ship! I will be happy to serve you any- thing you please! Ah! Le strong silent type!”* · [Texto](../../../../text/SSAnne1F.asm#L1)
- Rotina — [Interação](../../../../scripts/SSAnne1F.asm#L10).

<a id="ss-anne-1f-ssanne1fsailortext"></a>
#### [Marinheiro](../../../../data/maps/objects/SSAnne1F.asm#L3)

- Sprite — [Marinheiro](../../../../data/maps/objects/SSAnne1F.asm#L25).
- Posição — (27, 5).
- Diálogo — *“The passengers are restless! You might be challenged by the more bored ones!”* · [Texto](../../../../text/SSAnne1F.asm#L14)
- Rotina — [Interação](../../../../scripts/SSAnne1F.asm#L14).

<a id="ss-anne-2f"></a>
## SS Anne 2F

Mapa — [Objetos e entradas](../../../../data/maps/objects/SSAnne2F.asm). · [Cabeçalho](../../../../data/maps/headers/SSAnne2F.asm) · [Script do mapa](../../../../scripts/SSAnne2F.asm)

### Acessos

- (9, 11) → [SS Anne 2F Rooms](ss-anne.md#ss-anne-2f-rooms) · entrada 1.
- (13, 11) → [SS Anne 2F Rooms](ss-anne.md#ss-anne-2f-rooms) · entrada 3.
- (17, 11) → [SS Anne 2F Rooms](ss-anne.md#ss-anne-2f-rooms) · entrada 5.
- (21, 11) → [SS Anne 2F Rooms](ss-anne.md#ss-anne-2f-rooms) · entrada 7.
- (25, 11) → [SS Anne 2F Rooms](ss-anne.md#ss-anne-2f-rooms) · entrada 9.
- (29, 11) → [SS Anne 2F Rooms](ss-anne.md#ss-anne-2f-rooms) · entrada 11.
- (2, 4) → [SS Anne 1F](ss-anne.md#ss-anne-1f) · entrada 9.
- (2, 12) → [SS Anne 3F](ss-anne.md#ss-anne-3f) · entrada 2.
- (36, 4) → [SS Anne Captains Room](ss-anne.md#ss-anne-captains-room) · entrada 1.

### NPCs e objetos

<a id="ss-anne-2f-ssanne2fwaitertext"></a>
#### [Waiter](../../../../data/maps/objects/SSAnne2F.asm#L2)

- Sprite — [Waiter](../../../../data/maps/objects/SSAnne2F.asm#L22).
- Posição — (3, 7).
- Movimento — Vertical.
- Diálogo — *“This ship, she is a luxury liner for trainers! At every port, we hold parties with invited trainers!”* · [Texto](../../../../text/SSAnne2F.asm#L1)
- Rotina — [Interação](../../../../scripts/SSAnne2F.asm#L167).

<a id="ss-anne-2f-ssanne2frivaltext"></a>
<a id="ss-anne-2f-ssanne2frivalcutmastertext"></a>
<a id="ss-anne-2f-ssanne2frivaldefeatedtext"></a>
<a id="ss-anne-2f-ssanne2frivalvictorytext"></a>
#### [Blue](../../../../data/maps/objects/SSAnne2F.asm#L3)

- Sprite — [Blue](../../../../data/maps/objects/SSAnne2F.asm#L23).
- Posição — (36, 4).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Aparece durante [esta cena](../../../../scripts/SSAnne2F.asm#L24).
- Presença — Desaparece durante [esta cena](../../../../scripts/SSAnne2F.asm#L147).
- Equipe — Eevee niv. 5. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Diálogo — *“Humph! At least you're raising your Pokémon!”* · [Texto](../../../../text/SSAnne2F.asm#L34)
- Diálogo — *“&lt;PLAYER&gt;! What are you, seasick? You should shape up, pal!”* · [Texto](../../../../text/SSAnne2F.asm#L42)
- Diálogo — *“&lt;RIVAL&gt;: Bonjour! &lt;PLAYER&gt;! Imagine seeing you here! &lt;PLAYER&gt;, were you really invited? So how's your Pokédex coming? I already caught 40 kinds, pal! Different kinds are everywhere! Crawl around in grassy areas!”* · [Texto](../../../../text/SSAnne2F.asm#L11)
- Diálogo — *“&lt;RIVAL&gt;: I heard there was a CUT master on board. But, he was just a seasick, old man! But, CUT itself is really useful! You should go see him! Smell ya!”* · [Texto](../../../../text/SSAnne2F.asm#L50)
- Rotina — [Interação](../../../../scripts/SSAnne2F.asm#L171).

<a id="ss-anne-3f"></a>
## SS Anne 3F

Mapa — [Objetos e entradas](../../../../data/maps/objects/SSAnne3F.asm). · [Cabeçalho](../../../../data/maps/headers/SSAnne3F.asm) · [Script do mapa](../../../../scripts/SSAnne3F.asm)

### Acessos

- (0, 3) → [SS Anne Bow](ss-anne.md#ss-anne-bow) · entrada 1.
- (19, 3) → [SS Anne 2F](ss-anne.md#ss-anne-2f) · entrada 8.

### NPCs e objetos

<a id="ss-anne-3f-ssanne3fsailortext"></a>
#### [Marinheiro](../../../../data/maps/objects/SSAnne3F.asm#L2)

- Sprite — [Marinheiro](../../../../data/maps/objects/SSAnne3F.asm#L14).
- Posição — (9, 3).
- Movimento — Horizontal.
- Diálogo — *“Our CAPTAIN is a sword master! He even teaches CUT to Pokémon!”* · [Texto](../../../../text/SSAnne3F.asm#L1)
- Rotina — [Interação](../../../../scripts/SSAnne3F.asm#L8).

<a id="ss-anne-b1f"></a>
## SS Anne B1F

Mapa — [Objetos e entradas](../../../../data/maps/objects/SSAnneB1F.asm). · [Cabeçalho](../../../../data/maps/headers/SSAnneB1F.asm) · [Script do mapa](../../../../scripts/SSAnneB1F.asm)

### Acessos

- (23, 3) → [SS Anne B1F Rooms](ss-anne.md#ss-anne-b1f-rooms) · entrada 9.
- (19, 3) → [SS Anne B1F Rooms](ss-anne.md#ss-anne-b1f-rooms) · entrada 7.
- (15, 3) → [SS Anne B1F Rooms](ss-anne.md#ss-anne-b1f-rooms) · entrada 5.
- (11, 3) → [SS Anne B1F Rooms](ss-anne.md#ss-anne-b1f-rooms) · entrada 3.
- (7, 3) → [SS Anne B1F Rooms](ss-anne.md#ss-anne-b1f-rooms) · entrada 1.
- (27, 5) → [SS Anne 1F](ss-anne.md#ss-anne-1f) · entrada 10.

<a id="ss-anne-bow"></a>
## SS Anne Bow

Mapa — [Objetos e entradas](../../../../data/maps/objects/SSAnneBow.asm). · [Cabeçalho](../../../../data/maps/headers/SSAnneBow.asm) · [Script do mapa](../../../../scripts/SSAnneBow.asm)

### Acessos

- (13, 6) → [SS Anne 3F](ss-anne.md#ss-anne-3f) · entrada 1.
- (13, 7) → [SS Anne 3F](ss-anne.md#ss-anne-3f) · entrada 1.

### NPCs e objetos

<a id="ss-anne-bow-ssannebowsupernerdtext"></a>
#### [Super Nerd](../../../../data/maps/objects/SSAnneBow.asm#L2)

- Sprite — [Super Nerd](../../../../data/maps/objects/SSAnneBow.asm#L18).
- Posição — (5, 2).
- Diálogo — *“The party's over. The ship will be departing soon.”* · [Texto](../../../../text/SSAnneBow.asm#L1)
- Rotina — [Interação](../../../../scripts/SSAnneBow.asm#L32).

<a id="ss-anne-bow-ssannebowsailor1text"></a>
#### [Marinheiro](../../../../data/maps/objects/SSAnneBow.asm#L3)

- Sprite — [Marinheiro](../../../../data/maps/objects/SSAnneBow.asm#L19).
- Posição — (4, 9).
- Diálogo — *“Scrubbing decks is hard work!”* · [Texto](../../../../text/SSAnneBow.asm#L7)
- Rotina — [Interação](../../../../scripts/SSAnneBow.asm#L36).

<a id="ss-anne-bow-ssannebowcooltrainermtext"></a>
#### [Treinador (masculino)](../../../../data/maps/objects/SSAnneBow.asm#L4)

- Sprite — [Treinador (masculino)](../../../../data/maps/objects/SSAnneBow.asm#L20).
- Posição — (7, 11).
- Diálogo — *“Urf. I feel ill. I stepped out to get some air.”* · [Texto](../../../../text/SSAnneBow.asm#L12)
- Rotina — [Interação](../../../../scripts/SSAnneBow.asm#L40).

<a id="ss-anne-bow-ssannebowsailor2text"></a>
<a id="ss-anne-bow-ssannebowsailor2battletext"></a>
<a id="ss-anne-bow-ssannebowsailor2endbattletext"></a>
<a id="ss-anne-bow-ssannebowsailor2afterbattletext"></a>
#### [Marinheiro](../../../../data/maps/objects/SSAnneBow.asm#L5)

- Sprite — [Marinheiro](../../../../data/maps/objects/SSAnneBow.asm#L21).
- Posição — (4, 4).
- Equipe — Machop niv. 18, Shellder niv. 18. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Hey matey! Let's do a little jig!”* · [Texto](../../../../text/SSAnneBow.asm#L19)
- Ao terminar a batalha — *“You're impressive!”* · [Texto](../../../../text/SSAnneBow.asm#L26)
- Após a batalha — *“How many kinds of Pokémon do you think there are?”* · [Texto](../../../../text/SSAnneBow.asm#L31)
- Rotina — [Interação](../../../../scripts/SSAnneBow.asm#L44).

<a id="ss-anne-bow-ssannebowsailor3text"></a>
<a id="ss-anne-bow-ssannebowsailor3battletext"></a>
<a id="ss-anne-bow-ssannebowsailor3endbattletext"></a>
<a id="ss-anne-bow-ssannebowsailor3afterbattletext"></a>
#### [Marinheiro](../../../../data/maps/objects/SSAnneBow.asm#L6)

- Sprite — [Marinheiro](../../../../data/maps/objects/SSAnneBow.asm#L22).
- Posição — (10, 8).
- Equipe — Machop niv. 17, Tentacool niv. 17. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Ahoy there! Are you seasick?”* · [Texto](../../../../text/SSAnneBow.asm#L37)
- Ao terminar a batalha — *“I was just careless!”* · [Texto](../../../../text/SSAnneBow.asm#L42)
- Após a batalha — *“My Pa said there are 100 kinds of Pokémon. I think there are more.”* · [Texto](../../../../text/SSAnneBow.asm#L47)
- Rotina — [Interação](../../../../scripts/SSAnneBow.asm#L62).

<a id="ss-anne-kitchen"></a>
## SS Anne Kitchen

Mapa — [Objetos e entradas](../../../../data/maps/objects/SSAnneKitchen.asm). · [Cabeçalho](../../../../data/maps/headers/SSAnneKitchen.asm) · [Script do mapa](../../../../scripts/SSAnneKitchen.asm)

### Acessos

- (6, 0) → [SS Anne 1F](ss-anne.md#ss-anne-1f) · entrada 11.

### NPCs e objetos

<a id="ss-anne-kitchen-ssannekitchencook1text"></a>
#### [Cozinheiro](../../../../data/maps/objects/SSAnneKitchen.asm#L2)

- Sprite — [Cozinheiro](../../../../data/maps/objects/SSAnneKitchen.asm#L19).
- Posição — (1, 8).
- Movimento — Vertical.
- Diálogo — *“You, mon petit! We're busy here! Out of the way!”* · [Texto](../../../../text/SSAnneKitchen.asm#L1)
- Rotina — [Interação](../../../../scripts/SSAnneKitchen.asm#L15).

<a id="ss-anne-kitchen-ssannekitchencook2text"></a>
#### [Cozinheiro](../../../../data/maps/objects/SSAnneKitchen.asm#L3)

- Sprite — [Cozinheiro](../../../../data/maps/objects/SSAnneKitchen.asm#L20).
- Posição — (5, 8).
- Movimento — Vertical.
- Diálogo — *“I saw an odd ball in the trash.”* · [Texto](../../../../text/SSAnneKitchen.asm#L7)
- Rotina — [Interação](../../../../scripts/SSAnneKitchen.asm#L19).

<a id="ss-anne-kitchen-ssannekitchencook3text"></a>
#### [Cozinheiro](../../../../data/maps/objects/SSAnneKitchen.asm#L4)

- Sprite — [Cozinheiro](../../../../data/maps/objects/SSAnneKitchen.asm#L21).
- Posição — (9, 7).
- Movimento — Vertical.
- Diálogo — *“I'm so busy I'm getting dizzy!”* · [Texto](../../../../text/SSAnneKitchen.asm#L12)
- Rotina — [Interação](../../../../scripts/SSAnneKitchen.asm#L23).

<a id="ss-anne-kitchen-ssannekitchencook4text"></a>
#### [Cozinheiro](../../../../data/maps/objects/SSAnneKitchen.asm#L5)

- Sprite — [Cozinheiro](../../../../data/maps/objects/SSAnneKitchen.asm#L22).
- Posição — (13, 6).
- Diálogo — *“Hum-de-hum-de- ho... I peel spuds every day! Hum-hum...”* · [Texto](../../../../text/SSAnneKitchen.asm#L17)
- Rotina — [Interação](../../../../scripts/SSAnneKitchen.asm#L27).

<a id="ss-anne-kitchen-ssannekitchencook5text"></a>
#### [Cozinheiro](../../../../data/maps/objects/SSAnneKitchen.asm#L6)

- Sprite — [Cozinheiro](../../../../data/maps/objects/SSAnneKitchen.asm#L23).
- Posição — (13, 8).
- Diálogo — *“Did you hear about SNORLAX? All it does is eat and sleep!”* · [Texto](../../../../text/SSAnneKitchen.asm#L26)
- Rotina — [Interação](../../../../scripts/SSAnneKitchen.asm#L31).

<a id="ss-anne-kitchen-ssannekitchencook6text"></a>
#### [Cozinheiro](../../../../data/maps/objects/SSAnneKitchen.asm#L7)

- Sprite — [Cozinheiro](../../../../data/maps/objects/SSAnneKitchen.asm#L24).
- Posição — (13, 10).
- Diálogo — *“Snivel...Sniff... I only get to peel onions... Snivel...”* · [Texto](../../../../text/SSAnneKitchen.asm#L34)
- Rotina — [Interação](../../../../scripts/SSAnneKitchen.asm#L35).

<a id="ss-anne-kitchen-ssannekitchencook7text"></a>
#### [Cozinheiro](../../../../data/maps/objects/SSAnneKitchen.asm#L8)

- Sprite — [Cozinheiro](../../../../data/maps/objects/SSAnneKitchen.asm#L25).
- Posição — (11, 13).
- Diálogo — *“Er-hem! Indeed I am le CHEF! Le main course is”* · [Texto](../../../../text/SSAnneKitchen.asm#L42)
- Diálogo — *“Salade de Tatsugiri! Les guests may gripe it's fish again, however!”* · [Texto](../../../../text/SSAnneKitchen.asm#L49)
- Diálogo — *“Eelektrik au Barbecue! Les guests will mutiny, I fear.”* · [Texto](../../../../text/SSAnneKitchen.asm#L58)
- Diálogo — *“Prime Tauros Steak! But, have I enough Tauros fillets?”* · [Texto](../../../../text/SSAnneKitchen.asm#L66)
- Rotina — [Interação](../../../../scripts/SSAnneKitchen.asm#L39).


### Interações ocultas e cenário

#### Lixeira

- Posição — (13, 5), (13, 7).
- [Declaração](../../../../data/events/hidden_events.asm#L184) · [Rotina](../../../../engine/events/hidden_events/vermilion_gym_trash.asm#L1).
- Ação — Examina a lixeira.

#### Item oculto — Great Ball

- Posição — (13, 9).
- [Declaração](../../../../data/events/hidden_events.asm#L186).
- Ação — Pode ser recolhido ao interagir com o cenário.

<a id="ss-anne-captains-room"></a>
## SS Anne Captains Room

Mapa — [Objetos e entradas](../../../../data/maps/objects/SSAnneCaptainsRoom.asm). · [Cabeçalho](../../../../data/maps/headers/SSAnneCaptainsRoom.asm) · [Script do mapa](../../../../scripts/SSAnneCaptainsRoom.asm)

### Acessos

- (0, 7) → [SS Anne 2F](ss-anne.md#ss-anne-2f) · entrada 9.

### NPCs e objetos

<a id="ss-anne-captains-room-ssannecaptainsroomcaptaintext"></a>
<a id="ss-anne-captains-room-ssannecaptainsroomrubcaptainsbacktext"></a>
<a id="ss-anne-captains-room-ssannecaptainsroomcaptainifeelmuchbettertext"></a>
<a id="ss-anne-captains-room-ssannecaptainsroomcaptainreceivedhm01text"></a>
<a id="ss-anne-captains-room-ssannecaptainsroomcaptainnotsickanymoretext"></a>
<a id="ss-anne-captains-room-ssannecaptainsroomcaptainhm01noroomtext"></a>
#### [Captain](../../../../data/maps/objects/SSAnneCaptainsRoom.asm#L2)

- Sprite — [Captain](../../../../data/maps/objects/SSAnneCaptainsRoom.asm#L15).
- Posição — (4, 2).
- Diálogo — *“CAPTAIN: Ooargh... I feel hideous... Urrp! Seasick... &lt;PLAYER&gt; rubbed the CAPTAIN's back! Rub-rub... Rub-rub...”* · [Texto](../../../../text/SSAnneCaptainsRoom.asm#L1)
- Diálogo — *“CAPTAIN: Whew! Thank you! I feel much better! You want to see my CUT technique? I could show you if I wasn't ill... I know! You can have this! Teach it to your Pokémon and you can see it CUT anytime!”* · [Texto](../../../../text/SSAnneCaptainsRoom.asm#L14)
- Ao receber — *“&lt;PLAYER&gt; got [wStringBuffer] !”* · [Texto](../../../../text/SSAnneCaptainsRoom.asm#L34)
- Sem espaço na mochila — *“Oh no! You have no room for this!”* · [Texto](../../../../text/SSAnneCaptainsRoom.asm#L49)
- Diálogo — *“CAPTAIN: Whew! Now that I'm not sick anymore, I guess it's time.”* · [Texto](../../../../text/SSAnneCaptainsRoom.asm#L41)
- Rotina — [Interação](../../../../scripts/SSAnneCaptainsRoom.asm#L18).

### Placas e cenário

<a id="ss-anne-captains-room-ssannecaptainsroomtrashtext"></a>
#### [Trash](../../../../data/maps/objects/SSAnneCaptainsRoom.asm#L11)

- Posição — (4, 1).
- Diálogo — *“Yuck! Shouldn't have looked!”* · [Texto](../../../../text/SSAnneCaptainsRoom.asm#L54)
- Rotina — [Interação](../../../../scripts/SSAnneCaptainsRoom.asm#L86).

<a id="ss-anne-captains-room-ssannecaptainsroomseasickbooktext"></a>
#### [Book](../../../../data/maps/objects/SSAnneCaptainsRoom.asm#L12)

- Posição — (1, 2).
- Diálogo — *“How to Conquer Seasickness... The CAPTAIN's reading this!”* · [Texto](../../../../text/SSAnneCaptainsRoom.asm#L59)
- Rotina — [Interação](../../../../scripts/SSAnneCaptainsRoom.asm#L90).

<a id="ss-anne-1f-rooms"></a>
## SS Anne 1F Rooms

Mapa — [Objetos e entradas](../../../../data/maps/objects/SSAnne1FRooms.asm). · [Cabeçalho](../../../../data/maps/headers/SSAnne1FRooms.asm) · [Script do mapa](../../../../scripts/SSAnne1FRooms.asm)

### Acessos

- (0, 0) → [SS Anne 1F](ss-anne.md#ss-anne-1f) · entrada 3.
- (10, 0) → [SS Anne 1F](ss-anne.md#ss-anne-1f) · entrada 4.
- (20, 0) → [SS Anne 1F](ss-anne.md#ss-anne-1f) · entrada 5.
- (0, 10) → [SS Anne 1F](ss-anne.md#ss-anne-1f) · entrada 6.
- (10, 10) → [SS Anne 1F](ss-anne.md#ss-anne-1f) · entrada 7.
- (20, 10) → [SS Anne 1F](ss-anne.md#ss-anne-1f) · entrada 8.

### NPCs e objetos

<a id="ss-anne-1f-rooms-ssanne1froomsgentleman1text"></a>
<a id="ss-anne-1f-rooms-ssanne1froomsgentleman1battletext"></a>
<a id="ss-anne-1f-rooms-ssanne1froomsgentleman1endbattletext"></a>
<a id="ss-anne-1f-rooms-ssanne1froomsgentleman1afterbattletext"></a>
#### [Cavalheiro](../../../../data/maps/objects/SSAnne1FRooms.asm#L2)

- Sprite — [Cavalheiro](../../../../data/maps/objects/SSAnne1FRooms.asm#L28).
- Posição — (2, 3).
- Equipe — Growlithe niv. 18, Growlithe niv. 18. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“I travel alone on my journeys! My Pokémon are my only friends!”* · [Texto](../../../../text/SSAnne1FRooms.asm#L6)
- Ao terminar a batalha — *“My, my friends...”* · [Texto](../../../../text/SSAnne1FRooms.asm#L14)
- Após a batalha — *“You should be nice to friends!”* · [Texto](../../../../text/SSAnne1FRooms.asm#L19)
- Rotina — [Interação](../../../../scripts/SSAnne1FRooms.asm#L42).

<a id="ss-anne-1f-rooms-ssanne1froomsgentleman2text"></a>
<a id="ss-anne-1f-rooms-ssanne1froomsgentleman2battletext"></a>
<a id="ss-anne-1f-rooms-ssanne1froomsgentleman2endbattletext"></a>
<a id="ss-anne-1f-rooms-ssanne1froomsgentleman2afterbattletext"></a>
#### [Cavalheiro](../../../../data/maps/objects/SSAnne1FRooms.asm#L3)

- Sprite — [Cavalheiro](../../../../data/maps/objects/SSAnne1FRooms.asm#L29).
- Posição — (11, 4).
- Equipe — Nidoran_M niv. 19, Nidoran_F niv. 19. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“You pup! How dare you barge in!”* · [Texto](../../../../text/SSAnne1FRooms.asm#L24)
- Ao terminar a batalha — *“Humph! You rude child!”* · [Texto](../../../../text/SSAnne1FRooms.asm#L29)
- Após a batalha — *“I wish to be left alone! Get out!”* · [Texto](../../../../text/SSAnne1FRooms.asm#L34)
- Rotina — [Interação](../../../../scripts/SSAnne1FRooms.asm#L48).

<a id="ss-anne-1f-rooms-ssanne1froomsyoungstertext"></a>
<a id="ss-anne-1f-rooms-ssanne1froomsyoungsterbattletext"></a>
<a id="ss-anne-1f-rooms-ssanne1froomsyoungsterendbattletext"></a>
<a id="ss-anne-1f-rooms-ssanne1froomsyoungsterafterbattletext"></a>
#### [Jovem treinador](../../../../data/maps/objects/SSAnne1FRooms.asm#L4)

- Sprite — [Jovem treinador](../../../../data/maps/objects/SSAnne1FRooms.asm#L30).
- Posição — (11, 14).
- Equipe — Nidoran_M niv. 21. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“I love Pokémon! Do you?”* · [Texto](../../../../text/SSAnne1FRooms.asm#L39)
- Ao terminar a batalha — *“Wow! You're great!”* · [Texto](../../../../text/SSAnne1FRooms.asm#L44)
- Após a batalha — *“Let me be your friend, OK? Then we can trade Pokémon!”* · [Texto](../../../../text/SSAnne1FRooms.asm#L49)
- Rotina — [Interação](../../../../scripts/SSAnne1FRooms.asm#L54).

<a id="ss-anne-1f-rooms-ssanne1froomscooltrainerftext"></a>
<a id="ss-anne-1f-rooms-ssanne1froomscooltrainerfbattletext"></a>
<a id="ss-anne-1f-rooms-ssanne1froomscooltrainerfendbattletext"></a>
<a id="ss-anne-1f-rooms-ssanne1froomscooltrainerfafterbattletext"></a>
#### [Treinadora](../../../../data/maps/objects/SSAnne1FRooms.asm#L5)

- Sprite — [Treinadora](../../../../data/maps/objects/SSAnne1FRooms.asm#L31).
- Posição — (13, 11).
- Equipe — Pidgey niv. 18, Nidoran_F niv. 18. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“I collected these Pokémon from all around the world!”* · [Texto](../../../../text/SSAnne1FRooms.asm#L57)
- Ao terminar a batalha — *“Oh no! I went around the world for these!”* · [Texto](../../../../text/SSAnne1FRooms.asm#L63)
- Após a batalha — *“You hurt my poor worldly Pokémon! I demand that you heal them at a Pokémon CENTER!”* · [Texto](../../../../text/SSAnne1FRooms.asm#L69)
- Rotina — [Interação](../../../../scripts/SSAnne1FRooms.asm#L60).

<a id="ss-anne-1f-rooms-ssanne1froomsgirl1text"></a>
#### [Garota](../../../../data/maps/objects/SSAnne1FRooms.asm#L6)

- Sprite — [Garota](../../../../data/maps/objects/SSAnne1FRooms.asm#L32).
- Posição — (22, 3).
- Movimento — Vertical.
- Diálogo — *“Waiter, I would like a cherry pie please!”* · [Texto](../../../../text/SSAnne1FRooms.asm#L78)
- Rotina — [Interação](../../../../scripts/SSAnne1FRooms.asm#L121).

<a id="ss-anne-1f-rooms-ssanne1froomsmiddleagedmantext"></a>
#### [Homem de meia-idade](../../../../data/maps/objects/SSAnne1FRooms.asm#L7)

- Sprite — [Homem de meia-idade](../../../../data/maps/objects/SSAnne1FRooms.asm#L33).
- Posição — (0, 14).
- Diálogo — *“A cruise is so elegant yet cozy!”* · [Texto](../../../../text/SSAnne1FRooms.asm#L84)
- Rotina — [Interação](../../../../scripts/SSAnne1FRooms.asm#L125).

<a id="ss-anne-1f-rooms-ssanne1froomslittlegirltext"></a>
#### [Menina](../../../../data/maps/objects/SSAnne1FRooms.asm#L8)

- Sprite — [Menina](../../../../data/maps/objects/SSAnne1FRooms.asm#L34).
- Posição — (2, 11).
- Diálogo — *“I always travel with WIGGLYTUFF!”* · [Texto](../../../../text/SSAnne1FRooms.asm#L89)
- Rotina — [Interação](../../../../scripts/SSAnne1FRooms.asm#L129).

<a id="ss-anne-1f-rooms-ssanne1froomswigglytufftext"></a>
#### [Jigglypuff](../../../../data/maps/objects/SSAnne1FRooms.asm#L9)

- Sprite — [Jigglypuff](../../../../data/maps/objects/SSAnne1FRooms.asm#L35).
- Posição — (3, 11).
- Diálogo — *“WIGGLYTUFF: Puup pupuu!”* · [Texto](../../../../text/SSAnne1FRooms.asm#L1)
- Rotina — [Interação](../../../../scripts/SSAnne1FRooms.asm#L66).

<a id="ss-anne-1f-rooms-ssanne1froomsgirl2text"></a>
#### [Garota](../../../../data/maps/objects/SSAnne1FRooms.asm#L10)

- Sprite — [Garota](../../../../data/maps/objects/SSAnne1FRooms.asm#L36).
- Posição — (10, 13).
- Diálogo — *“We are cruising around the world.”* · [Texto](../../../../text/SSAnne1FRooms.asm#L94)
- Rotina — [Interação](../../../../scripts/SSAnne1FRooms.asm#L133).

#### [Item no chão](../../../../data/maps/objects/SSAnne1FRooms.asm#L11)

- Sprite — [Poké Ball](../../../../data/maps/objects/SSAnne1FRooms.asm#L37).
- Posição — (12, 15).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — TM Body Slam.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

<a id="ss-anne-1f-rooms-ssanne1froomsgentleman3text"></a>
#### [Cavalheiro](../../../../data/maps/objects/SSAnne1FRooms.asm#L12)

- Sprite — [Cavalheiro](../../../../data/maps/objects/SSAnne1FRooms.asm#L38).
- Posição — (21, 13).
- Movimento — Horizontal.
- Diálogo — *“Ssh! I'm a GLOBAL POLICE agent! I'm on the trail of TEAM ROCKET!”* · [Texto](../../../../text/SSAnne1FRooms.asm#L99)
- Rotina — [Interação](../../../../scripts/SSAnne1FRooms.asm#L137).

<a id="ss-anne-2f-rooms"></a>
## SS Anne 2F Rooms

Mapa — [Objetos e entradas](../../../../data/maps/objects/SSAnne2FRooms.asm). · [Cabeçalho](../../../../data/maps/headers/SSAnne2FRooms.asm) · [Script do mapa](../../../../scripts/SSAnne2FRooms.asm)

### Acessos

- (2, 5) → [SS Anne 2F](ss-anne.md#ss-anne-2f) · entrada 1.
- (3, 5) → [SS Anne 2F](ss-anne.md#ss-anne-2f) · entrada 1.
- (12, 5) → [SS Anne 2F](ss-anne.md#ss-anne-2f) · entrada 2.
- (13, 5) → [SS Anne 2F](ss-anne.md#ss-anne-2f) · entrada 2.
- (22, 5) → [SS Anne 2F](ss-anne.md#ss-anne-2f) · entrada 3.
- (23, 5) → [SS Anne 2F](ss-anne.md#ss-anne-2f) · entrada 3.
- (2, 15) → [SS Anne 2F](ss-anne.md#ss-anne-2f) · entrada 4.
- (3, 15) → [SS Anne 2F](ss-anne.md#ss-anne-2f) · entrada 4.
- (12, 15) → [SS Anne 2F](ss-anne.md#ss-anne-2f) · entrada 5.
- (13, 15) → [SS Anne 2F](ss-anne.md#ss-anne-2f) · entrada 5.
- (22, 15) → [SS Anne 2F](ss-anne.md#ss-anne-2f) · entrada 6.
- (23, 15) → [SS Anne 2F](ss-anne.md#ss-anne-2f) · entrada 6.

### NPCs e objetos

<a id="ss-anne-2f-rooms-ssanne2froomsgentleman1text"></a>
<a id="ss-anne-2f-rooms-ssanne2froomsgentleman1battletext"></a>
<a id="ss-anne-2f-rooms-ssanne2froomsgentleman1endbattletext"></a>
<a id="ss-anne-2f-rooms-ssanne2froomsgentleman1afterbattletext"></a>
#### [Cavalheiro](../../../../data/maps/objects/SSAnne2FRooms.asm#L2)

- Sprite — [Cavalheiro](../../../../data/maps/objects/SSAnne2FRooms.asm#L36).
- Posição — (10, 2).
- Equipe — Voltorb niv. 22, Magnemite niv. 22. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Competing against the young keeps me youthful.”* · [Texto](../../../../text/SSAnne2FRooms.asm#L23)
- Ao terminar a batalha — *“Good fight! Ah, I feel young again!”* · [Texto](../../../../text/SSAnne2FRooms.asm#L29)
- Após a batalha — *“15 years ago, I would have won!”* · [Texto](../../../../text/SSAnne2FRooms.asm#L35)
- Rotina — [Interação](../../../../scripts/SSAnne2FRooms.asm#L44).

<a id="ss-anne-2f-rooms-ssanne2froomsfishertext"></a>
<a id="ss-anne-2f-rooms-ssanne2froomsfisherbattletext"></a>
<a id="ss-anne-2f-rooms-ssanne2froomsfisherendbattletext"></a>
<a id="ss-anne-2f-rooms-ssanne2froomsfisherafterbattletext"></a>
#### [Pescador](../../../../data/maps/objects/SSAnne2FRooms.asm#L3)

- Sprite — [Pescador](../../../../data/maps/objects/SSAnne2FRooms.asm#L37).
- Posição — (13, 4).
- Equipe — Goldeen niv. 17, Tentacool niv. 17, Goldeen niv. 17. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Check out what I fished up!”* · [Texto](../../../../text/SSAnne2FRooms.asm#L40)
- Ao terminar a batalha — *“I'm all out!”* · [Texto](../../../../text/SSAnne2FRooms.asm#L45)
- Após a batalha — *“Party? The cruise ship's party should be over by now.”* · [Texto](../../../../text/SSAnne2FRooms.asm#L50)
- Rotina — [Interação](../../../../scripts/SSAnne2FRooms.asm#L50).

<a id="ss-anne-2f-rooms-ssanne2froomsgentleman2text"></a>
<a id="ss-anne-2f-rooms-ssanne2froomsgentleman2battletext"></a>
<a id="ss-anne-2f-rooms-ssanne2froomsgentleman2endbattletext"></a>
<a id="ss-anne-2f-rooms-ssanne2froomsgentleman2afterbattletext"></a>
#### [Cavalheiro](../../../../data/maps/objects/SSAnne2FRooms.asm#L4)

- Sprite — [Cavalheiro](../../../../data/maps/objects/SSAnne2FRooms.asm#L38).
- Posição — (0, 14).
- Equipe — Growlithe niv. 17, Ponyta niv. 17. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Which do you like, a strong or a rare Pokémon?”* · [Texto](../../../../text/SSAnne2FRooms.asm#L58)
- Ao terminar a batalha — *“I must salute you!”* · [Texto](../../../../text/SSAnne2FRooms.asm#L64)
- Após a batalha — *“I prefer strong and rare Pokémon.”* · [Texto](../../../../text/SSAnne2FRooms.asm#L69)
- Rotina — [Interação](../../../../scripts/SSAnne2FRooms.asm#L56).

<a id="ss-anne-2f-rooms-ssanne2froomscooltrainerftext"></a>
<a id="ss-anne-2f-rooms-ssanne2froomscooltrainerfbattletext"></a>
<a id="ss-anne-2f-rooms-ssanne2froomscooltrainerfendbattletext"></a>
<a id="ss-anne-2f-rooms-ssanne2froomscooltrainerfafterbattletext"></a>
#### [Treinadora](../../../../data/maps/objects/SSAnne2FRooms.asm#L5)

- Sprite — [Treinadora](../../../../data/maps/objects/SSAnne2FRooms.asm#L39).
- Posição — (2, 11).
- Equipe — Jigglypuff niv. 20. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“I never saw you at the party.”* · [Texto](../../../../text/SSAnne2FRooms.asm#L74)
- Ao terminar a batalha — *“Take it easy!”* · [Texto](../../../../text/SSAnne2FRooms.asm#L79)
- Após a batalha — *“Oh, I adore your strong Pokémon!”* · [Texto](../../../../text/SSAnne2FRooms.asm#L84)
- Rotina — [Interação](../../../../scripts/SSAnne2FRooms.asm#L62).

<a id="ss-anne-2f-rooms-ssanne2froomsgentleman3text"></a>
#### [Cavalheiro](../../../../data/maps/objects/SSAnne2FRooms.asm#L6)

- Sprite — [Cavalheiro](../../../../data/maps/objects/SSAnne2FRooms.asm#L40).
- Posição — (1, 2).
- Diálogo — *“In all my travels, I've never seen any Pokémon sleep like this one! It was something like this!”* · [Texto](../../../../text/SSAnne2FRooms.asm#L1)
- Rotina — [Interação](../../../../scripts/SSAnne2FRooms.asm#L68).

#### [Item no chão](../../../../data/maps/objects/SSAnne2FRooms.asm#L7)

- Sprite — [Poké Ball](../../../../data/maps/objects/SSAnne2FRooms.asm#L41).
- Posição — (12, 1).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Max Ether.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

<a id="ss-anne-2f-rooms-ssanne2froomsgentleman4text"></a>
#### [Cavalheiro](../../../../data/maps/objects/SSAnne2FRooms.asm#L8)

- Sprite — [Cavalheiro](../../../../data/maps/objects/SSAnne2FRooms.asm#L42).
- Posição — (21, 2).
- Diálogo — *“Ah yes, I have seen some Pokémon ferry people across the water!”* · [Texto](../../../../text/SSAnne2FRooms.asm#L11)
- Rotina — [Interação](../../../../scripts/SSAnne2FRooms.asm#L82).

<a id="ss-anne-2f-rooms-ssanne2froomsgrampstext"></a>
#### [Senhor idoso](../../../../data/maps/objects/SSAnne2FRooms.asm#L9)

- Sprite — [Senhor idoso](../../../../data/maps/objects/SSAnne2FRooms.asm#L43).
- Posição — (22, 1).
- Diálogo — *“Pokémon can CUT down small bushes.”* · [Texto](../../../../text/SSAnne2FRooms.asm#L18)
- Rotina — [Interação](../../../../scripts/SSAnne2FRooms.asm#L92).

#### [Item no chão](../../../../data/maps/objects/SSAnne2FRooms.asm#L10)

- Sprite — [Poké Ball](../../../../data/maps/objects/SSAnne2FRooms.asm#L44).
- Posição — (0, 12).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Rare Candy.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

<a id="ss-anne-2f-rooms-ssanne2froomsgentleman5text"></a>
#### [Cavalheiro](../../../../data/maps/objects/SSAnne2FRooms.asm#L11)

- Sprite — [Cavalheiro](../../../../data/maps/objects/SSAnne2FRooms.asm#L45).
- Posição — (12, 12).
- Diálogo — *“Have you gone to the SAFARI ZONE in FUCHSIA CITY? It had many rare kinds of Pokémon!!”* · [Texto](../../../../text/SSAnne2FRooms.asm#L89)
- Rotina — [Interação](../../../../scripts/SSAnne2FRooms.asm#L102).

<a id="ss-anne-2f-rooms-ssanne2froomslittleboytext"></a>
#### [Menino](../../../../data/maps/objects/SSAnne2FRooms.asm#L12)

- Sprite — [Menino](../../../../data/maps/objects/SSAnne2FRooms.asm#L46).
- Posição — (11, 14).
- Diálogo — *“Me and my Daddy think the SAFARI ZONE is awesome!”* · [Texto](../../../../text/SSAnne2FRooms.asm#L98)
- Rotina — [Interação](../../../../scripts/SSAnne2FRooms.asm#L107).

<a id="ss-anne-2f-rooms-ssanne2froomsbrunettegirltext"></a>
#### [Brunette Girl](../../../../data/maps/objects/SSAnne2FRooms.asm#L13)

- Sprite — [Brunette Girl](../../../../data/maps/objects/SSAnne2FRooms.asm#L47).
- Posição — (22, 12).
- Diálogo — *“The CAPTAIN looked really sick and pale!”* · [Texto](../../../../text/SSAnne2FRooms.asm#L104)
- Rotina — [Interação](../../../../scripts/SSAnne2FRooms.asm#L112).

<a id="ss-anne-2f-rooms-ssanne2froomsbeautytext"></a>
#### [Dama](../../../../data/maps/objects/SSAnne2FRooms.asm#L14)

- Sprite — [Dama](../../../../data/maps/objects/SSAnne2FRooms.asm#L48).
- Posição — (20, 12).
- Diálogo — *“I hear many people get seasick!”* · [Texto](../../../../text/SSAnne2FRooms.asm#L110)
- Rotina — [Interação](../../../../scripts/SSAnne2FRooms.asm#L117).

<a id="ss-anne-b1f-rooms"></a>
## SS Anne B1F Rooms

Mapa — [Objetos e entradas](../../../../data/maps/objects/SSAnneB1FRooms.asm). · [Cabeçalho](../../../../data/maps/headers/SSAnneB1FRooms.asm) · [Script do mapa](../../../../scripts/SSAnneB1FRooms.asm)

### Acessos

- (2, 5) → [SS Anne B1F](ss-anne.md#ss-anne-b1f) · entrada 5.
- (3, 5) → [SS Anne B1F](ss-anne.md#ss-anne-b1f) · entrada 5.
- (12, 5) → [SS Anne B1F](ss-anne.md#ss-anne-b1f) · entrada 4.
- (13, 5) → [SS Anne B1F](ss-anne.md#ss-anne-b1f) · entrada 4.
- (22, 5) → [SS Anne B1F](ss-anne.md#ss-anne-b1f) · entrada 3.
- (23, 5) → [SS Anne B1F](ss-anne.md#ss-anne-b1f) · entrada 3.
- (2, 15) → [SS Anne B1F](ss-anne.md#ss-anne-b1f) · entrada 2.
- (3, 15) → [SS Anne B1F](ss-anne.md#ss-anne-b1f) · entrada 2.
- (12, 15) → [SS Anne B1F](ss-anne.md#ss-anne-b1f) · entrada 1.
- (13, 15) → [SS Anne B1F](ss-anne.md#ss-anne-b1f) · entrada 1.

### NPCs e objetos

<a id="ss-anne-b1f-rooms-ssanneb1froomssailor1text"></a>
<a id="ss-anne-b1f-rooms-ssanneb1froomssailor1battletext"></a>
<a id="ss-anne-b1f-rooms-ssanneb1froomssailor1endbattletext"></a>
<a id="ss-anne-b1f-rooms-ssanneb1froomssailor1afterbattletext"></a>
#### [Marinheiro](../../../../data/maps/objects/SSAnneB1FRooms.asm#L2)

- Sprite — [Marinheiro](../../../../data/maps/objects/SSAnneB1FRooms.asm#L32).
- Posição — (0, 13).
- Equipe — Shellder niv. 21. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“You know what they say about sailors and fighting!”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L6)
- Ao terminar a batalha — *“Right! Good fight, mate!”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L12)
- Após a batalha — *“Haha! Want to be a sailor, mate?”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L17)
- Rotina — [Interação](../../../../scripts/SSAnneB1FRooms.asm#L46).

<a id="ss-anne-b1f-rooms-ssanneb1froomssailor2text"></a>
<a id="ss-anne-b1f-rooms-ssanneb1froomssailor2battletext"></a>
<a id="ss-anne-b1f-rooms-ssanneb1froomssailor2endbattletext"></a>
<a id="ss-anne-b1f-rooms-ssanneb1froomssailor2afterbattletext"></a>
#### [Marinheiro](../../../../data/maps/objects/SSAnneB1FRooms.asm#L3)

- Sprite — [Marinheiro](../../../../data/maps/objects/SSAnneB1FRooms.asm#L33).
- Posição — (2, 11).
- Equipe — Horsea niv. 17, Shellder niv. 17, Tentacool niv. 17. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“My sailor's pride is at stake!”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L22)
- Ao terminar a batalha — *“Your spirit sank me!”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L27)
- Após a batalha — *“Did you see the FISHING GURU in VERMILION CITY?”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L32)
- Rotina — [Interação](../../../../scripts/SSAnneB1FRooms.asm#L52).

<a id="ss-anne-b1f-rooms-ssanneb1froomssailor3text"></a>
<a id="ss-anne-b1f-rooms-ssanneb1froomssailor3battletext"></a>
<a id="ss-anne-b1f-rooms-ssanneb1froomssailor3endbattletext"></a>
<a id="ss-anne-b1f-rooms-ssanneb1froomssailor3afterbattletext"></a>
#### [Marinheiro](../../../../data/maps/objects/SSAnneB1FRooms.asm#L4)

- Sprite — [Marinheiro](../../../../data/maps/objects/SSAnneB1FRooms.asm#L34).
- Posição — (12, 3).
- Equipe — Tentacool niv. 18, Staryu niv. 18. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Us sailors have Pokémon too!”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L38)
- Ao terminar a batalha — *“OK, you're not bad.”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L43)
- Após a batalha — *“We caught all our Pokémon while out at sea!”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L48)
- Rotina — [Interação](../../../../scripts/SSAnneB1FRooms.asm#L58).

<a id="ss-anne-b1f-rooms-ssanneb1froomssailor4text"></a>
<a id="ss-anne-b1f-rooms-ssanneb1froomssailor4battletext"></a>
<a id="ss-anne-b1f-rooms-ssanneb1froomssailor4endbattletext"></a>
<a id="ss-anne-b1f-rooms-ssanneb1froomssailor4afterbattletext"></a>
#### [Marinheiro](../../../../data/maps/objects/SSAnneB1FRooms.asm#L5)

- Sprite — [Marinheiro](../../../../data/maps/objects/SSAnneB1FRooms.asm#L35).
- Posição — (22, 2).
- Equipe — Horsea niv. 17, Horsea niv. 17, Horsea niv. 17. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“I like feisty kids like you!”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L54)
- Ao terminar a batalha — *“Argh! Lost it!”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L59)
- Após a batalha — *“Sea Pokémon live in deep water. You'll need a ROD!”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L64)
- Rotina — [Interação](../../../../scripts/SSAnneB1FRooms.asm#L64).

<a id="ss-anne-b1f-rooms-ssanneb1froomssailor5text"></a>
<a id="ss-anne-b1f-rooms-ssanneb1froomssailor5battletext"></a>
<a id="ss-anne-b1f-rooms-ssanneb1froomssailor5endbattletext"></a>
<a id="ss-anne-b1f-rooms-ssanneb1froomssailor5afterbattletext"></a>
#### [Marinheiro](../../../../data/maps/objects/SSAnneB1FRooms.asm#L6)

- Sprite — [Marinheiro](../../../../data/maps/objects/SSAnneB1FRooms.asm#L36).
- Posição — (0, 2).
- Equipe — Machop niv. 20. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Matey, you're walking the plank if you lose!”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L70)
- Ao terminar a batalha — *“Argh! Beaten by a kid!”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L76)
- Após a batalha — *“Jellyfish some- times drift into the ship.”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L81)
- Rotina — [Interação](../../../../scripts/SSAnneB1FRooms.asm#L70).

<a id="ss-anne-b1f-rooms-ssanneb1froomsfishertext"></a>
<a id="ss-anne-b1f-rooms-ssanneb1froomsfisherbattletext"></a>
<a id="ss-anne-b1f-rooms-ssanneb1froomsfisherendbattletext"></a>
<a id="ss-anne-b1f-rooms-ssanneb1froomsfisherafterbattletext"></a>
#### [Pescador](../../../../data/maps/objects/SSAnneB1FRooms.asm#L7)

- Sprite — [Pescador](../../../../data/maps/objects/SSAnneB1FRooms.asm#L37).
- Posição — (0, 4).
- Equipe — Tentacool niv. 17, Staryu niv. 17, Shellder niv. 17. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Hello stranger! Stop and chat! All my Pokémon are from the sea!”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L87)
- Ao terminar a batalha — *“Darn! I let that one get away!”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L95)
- Após a batalha — *“I was going to make you my assistant too!”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L101)
- Rotina — [Interação](../../../../scripts/SSAnneB1FRooms.asm#L76).

<a id="ss-anne-b1f-rooms-ssanneb1froomssupernerdtext"></a>
#### [Super Nerd](../../../../data/maps/objects/SSAnneB1FRooms.asm#L8)

- Sprite — [Super Nerd](../../../../data/maps/objects/SSAnneB1FRooms.asm#L38).
- Posição — (10, 13).
- Diálogo — *“My buddy, MACHOKE, is super strong! He has enough STRENGTH to move big rocks!”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L107)
- Rotina — [Interação](../../../../scripts/SSAnneB1FRooms.asm#L161).

<a id="ss-anne-b1f-rooms-ssanneb1froomsmachoketext"></a>
#### [Pokémon](../../../../data/maps/objects/SSAnneB1FRooms.asm#L9)

- Sprite — [Pokémon](../../../../data/maps/objects/SSAnneB1FRooms.asm#L39).
- Posição — (11, 12).
- Diálogo — *“MACHOKE: Gwoh! Goggoh!”* · [Texto](../../../../text/SSAnneB1FRooms.asm#L1)
- Rotina — [Interação](../../../../scripts/SSAnneB1FRooms.asm#L82).

#### [Item no chão](../../../../data/maps/objects/SSAnneB1FRooms.asm#L10)

- Sprite — [Poké Ball](../../../../data/maps/objects/SSAnneB1FRooms.asm#L40).
- Posição — (20, 2).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Ether.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/SSAnneB1FRooms.asm#L11)

- Sprite — [Poké Ball](../../../../data/maps/objects/SSAnneB1FRooms.asm#L41).
- Posição — (10, 2).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — TM Rest.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/SSAnneB1FRooms.asm#L12)

- Sprite — [Poké Ball](../../../../data/maps/objects/SSAnneB1FRooms.asm#L42).
- Posição — (12, 11).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Max Potion.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

### Interações ocultas e cenário

#### Item oculto — Hyper Potion

- Posição — (3, 1).
- [Declaração](../../../../data/events/hidden_events.asm#L180).
- Ação — Pode ser recolhido ao interagir com o cenário.

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Insegurança entre passageiros.
**Eventos de referência** — Yellow: navio, tripulação e desafio de Blue. Hack: assalto e encontro com Giovanni no último quarto.
**Referências narrativas** — [05-vermilion](../acts/05-vermilion.md).
**Conhecimento local** — Passageiros veem a ocupação; só Giovanni conhece seus negócios.
**Continuidade** — Vermilion mostra a carga; Celadon continua a operação.

- [Waiter](../../../../data/maps/objects/SSAnne1F.asm#L24) · Interação existente · [Texto](../../../../text/SSAnne1F.asm#L1) · [Rotina](../../../../scripts/SSAnne1F.asm#L10). “Mandaram todos ficar nos quartos. Ainda ouço passos no corredor.”

- [Marinheiro](../../../../data/maps/objects/SSAnne1F.asm#L25) · Interação existente · [Texto](../../../../text/SSAnne1F.asm#L14) · [Rotina](../../../../scripts/SSAnne1F.asm#L14). “Os homens passaram perguntando pela carga. A tripulação não quis explicar o destino.”

**Exibição** — As falas propostas pertencem à ocupação planejada. Confirmar presença dos passageiros no estado de assalto e definir condição na hack.

### Expansão de diálogos

Condições narrativas — As falas sobre o alarme, a tripulação e a partida dependem do estado do navio. A ocupação é planejada para a hack. Preservar a saída e os bloqueios existentes; registrar uma flag da ocupação se necessário.

Propostas adicionais para objetos existentes. Preservar as ações, condições e informações funcionais da rotina original. O trecho proposto substitui a fala de ambientação ou pode ser inserido no ponto indicado após a preservação das mensagens obrigatórias.

- [Cavalheiro](../../../../data/maps/objects/SSAnne2FRooms.asm#L36) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/SSAnne2FRooms.asm#L35) · [Rotina](../../../../scripts/SSAnne2FRooms.asm#L44). “Voltar a desafiar treinadores mais jovens me faz esquecer a idade por um instante.”
  - Original catalogado — `15 years ago, I would have won!`.
  - Exibição — Interação existente em SSAnne2FRooms. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cavalheiro](../../../../data/maps/objects/SSAnne1FRooms.asm#L28) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/SSAnne1FRooms.asm#L19) · [Rotina](../../../../scripts/SSAnne1FRooms.asm#L42). “Viajo sozinho há anos. Na cabine, deixo meus Pokémon escolherem onde dormir.”
  - Original catalogado — `You should be nice to friends!`.
  - Exibição — Interação existente em SSAnne1FRooms. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Marinheiro](../../../../data/maps/objects/SSAnneB1FRooms.asm#L32) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/SSAnneB1FRooms.asm#L17) · [Rotina](../../../../scripts/SSAnneB1FRooms.asm#L46). “No convés, uma boa disputa melhora o humor da tripulação. Hoje ninguém está com vontade.”
  - Original catalogado — `Haha! Want to be a sailor, mate?`.
  - Exibição — Interação existente em SSAnneB1FRooms. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cozinheiro](../../../../data/maps/objects/SSAnneKitchen.asm#L19) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/SSAnneKitchen.asm#L1) · [Rotina](../../../../scripts/SSAnneKitchen.asm#L15). “O jantar exige atenção, mon petit. Se puder, deixe a passagem livre para os pratos.”
  - Original catalogado — `You, mon petit! We're busy here! Out of the way!`.
  - Exibição — Interação existente em SSAnneKitchen. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Marinheiro](../../../../data/maps/objects/SSAnneBow.asm#L21) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/SSAnneBow.asm#L31) · [Rotina](../../../../scripts/SSAnneBow.asm#L44). “Da proa vejo a água mudar de cor antes de chegar ao porto. Hoje quase não saímos daqui.”
  - Original catalogado — `How many kinds of Pokémon do you think there are?`.
  - Exibição — Interação existente em SSAnneBow. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Marinheiro](../../../../data/maps/objects/SSAnne3F.asm#L14) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/SSAnne3F.asm#L1) · [Rotina](../../../../scripts/SSAnne3F.asm#L8). “Nosso capitão conhece Cut. Foi ele quem me explicou como usar a técnica fora da batalha.”
  - Original catalogado — `Our CAPTAIN is a sword master! He even teaches CUT to Pokémon!`.
  - Exibição — Interação existente em SSAnne3F. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Pescador](../../../../data/maps/objects/SSAnne2FRooms.asm#L37) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/SSAnne2FRooms.asm#L50) · [Rotina](../../../../scripts/SSAnne2FRooms.asm#L50). “Pesquei algo que parecia uma caixa. O mar devolveu a tampa e guardou o resto.”
  - Original catalogado — `Party? The cruise ship's party should be over by now.`.
  - Exibição — Interação existente em SSAnne2FRooms. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cavalheiro](../../../../data/maps/objects/SSAnne1FRooms.asm#L29) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/SSAnne1FRooms.asm#L34) · [Rotina](../../../../scripts/SSAnne1FRooms.asm#L48). “Bati na porta errada e encontrei minha cabine ocupada. Os números parecem todos iguais.”
  - Original catalogado — `I wish to be left alone! Get out!`.
  - Exibição — Interação existente em SSAnne1FRooms. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Marinheiro](../../../../data/maps/objects/SSAnneB1FRooms.asm#L33) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/SSAnneB1FRooms.asm#L32) · [Rotina](../../../../scripts/SSAnneB1FRooms.asm#L52). “O orgulho de um marinheiro é manter o equilíbrio. Hoje até parado no corredor eu perco o passo.”
  - Original catalogado — `Did you see the FISHING GURU in VERMILION CITY?`.
  - Exibição — Interação existente em SSAnneB1FRooms. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cozinheiro](../../../../data/maps/objects/SSAnneKitchen.asm#L20) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/SSAnneKitchen.asm#L7) · [Rotina](../../../../scripts/SSAnneKitchen.asm#L19). “Achei uma bola estranha junto ao lixo. A cozinha já tem coisas demais para lavar.”
  - Original catalogado — `I saw an odd ball in the trash.`.
  - Exibição — Interação existente em SSAnneKitchen. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Marinheiro](../../../../data/maps/objects/SSAnneBow.asm#L22) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/SSAnneBow.asm#L47) · [Rotina](../../../../scripts/SSAnneBow.asm#L62). “Se o balanço incomodar, olhe para o horizonte. Da proa fica mais fácil.”
  - Original catalogado — `My Pa said there are 100 kinds of Pokémon. I think there are more.`.
  - Exibição — Interação existente em SSAnneBow. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cavalheiro](../../../../data/maps/objects/SSAnne2FRooms.asm#L38) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/SSAnne2FRooms.asm#L69) · [Rotina](../../../../scripts/SSAnne2FRooms.asm#L56). “Prefiro Pokémon raros? Depende de quanto tempo tenho para conhecer cada um.”
  - Original catalogado — `I prefer strong and rare Pokémon.`.
  - Exibição — Interação existente em SSAnne2FRooms. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Jovem treinador](../../../../data/maps/objects/SSAnne1FRooms.asm#L30) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/SSAnne1FRooms.asm#L49) · [Rotina](../../../../scripts/SSAnne1FRooms.asm#L54). “Trouxe meus Pokémon para mostrar aos passageiros. Guardei as Poké Balls quando ouvi o alarme.”
  - Original catalogado — `Let me be your friend, OK? Then we can trade Pokémon!`.
  - Exibição — Interação existente em SSAnne1FRooms. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Marinheiro](../../../../data/maps/objects/SSAnneB1FRooms.asm#L34) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/SSAnneB1FRooms.asm#L48) · [Rotina](../../../../scripts/SSAnneB1FRooms.asm#L58). “Somos marinheiros e treinadores. Meus Pokémon ajudam a manter o convés livre.”
  - Original catalogado — `We caught all our Pokémon while out at sea!`.
  - Exibição — Interação existente em SSAnneB1FRooms. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cozinheiro](../../../../data/maps/objects/SSAnneKitchen.asm#L21) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/SSAnneKitchen.asm#L12) · [Rotina](../../../../scripts/SSAnneKitchen.asm#L23). “O caldo quase passou do ponto. Com tanta gente no corredor, as bandejas demoram a sair.”
  - Original catalogado — `I'm so busy I'm getting dizzy!`.
  - Exibição — Interação existente em SSAnneKitchen. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Super Nerd](../../../../data/maps/objects/SSAnneBow.asm#L18) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/SSAnneBow.asm#L1) · [Rotina](../../../../scripts/SSAnneBow.asm#L32). “A festa terminou cedo. A tripulação ainda não anunciou quando vamos partir.”
  - Original catalogado — `The party's over. The ship will be departing soon.`.
  - Exibição — Interação existente em SSAnneBow. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Treinadora](../../../../data/maps/objects/SSAnne2FRooms.asm#L39) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/SSAnne2FRooms.asm#L84) · [Rotina](../../../../scripts/SSAnne2FRooms.asm#L62). “Não me lembro de ter visto você na festa. Eu estava na mesa perto da janela.”
  - Original catalogado — `Oh, I adore your strong Pokémon!`.
  - Exibição — Interação existente em SSAnne2FRooms. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Treinadora](../../../../data/maps/objects/SSAnne1FRooms.asm#L31) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/SSAnne1FRooms.asm#L69) · [Rotina](../../../../scripts/SSAnne1FRooms.asm#L60). “Reuni Pokémon de vários portos. Cada um ainda estranha uma comida diferente da cozinha.”
  - Original catalogado — `You hurt my poor worldly Pokémon! I demand that you heal them at a Pokémon CENTER!`.
  - Exibição — Interação existente em SSAnne1FRooms. Manter as condições originais; conferir o ponto de inserção na rotina.
