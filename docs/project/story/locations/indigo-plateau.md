# Indigo Plateau

## Descrição

Área da Liga Pokémon, com o saguão e as salas dos confrontos da Liga.

## Construções

1 complexo principal com entrada no mapa externo. A contagem considera destinos com entrada no mapa; fachadas decorativas podem existir sem interior acessível. Consulte os acessos abaixo para as coordenadas.


## Narrativa da hack

O jogador atravessa a Liga e volta a enfrentar Blue. O rival continua irônico, mas já consegue reconhecer uma vitória sem disfarçá-la como acidente. Após a derrota, ele deixa a insígnia sobre a mesa e oferecer uma conversa curta antes de sair.

> BLUE: Então era isso. Passei anos achando que chegar primeiro era a parte difícil.
>
> BLUE: Não fique com essa cara. Ainda pretendo ganhar de você.

O reconhecimento é pequeno. A amizade cresce no pós-jogo por meio de ações concretas.

## Atos relacionados

- [Ato 11-league](../acts/11-league.md)

<a id="indigo-plateau"></a>
## Indigo Plateau

Mapa — [Objetos e entradas](../../../../data/maps/objects/IndigoPlateau.asm). · [Cabeçalho](../../../../data/maps/headers/IndigoPlateau.asm) · [Script do mapa](../../../../scripts/IndigoPlateau.asm)

### Acessos

- Sul — [Route 23](routes/route-23.md#route-23).
- (9, 5) → [Indigo Plateau Lobby](indigo-plateau.md#indigo-plateau-lobby) · entrada 1.
- (10, 5) → [Indigo Plateau Lobby](indigo-plateau.md#indigo-plateau-lobby) · entrada 1.


### Interações ocultas e cenário

#### Placa da Liga

- Posição — (8, 13), (11, 13) (inacessível segundo a declaração).
- [Declaração](../../../../data/events/hidden_events.asm#L295) · [Rotina](../../../../engine/events/hidden_events/indigo_plateau_hq.asm#L1).
- *“INDIGO PLATEAU Pokémon LEAGUE HQ”* · [Texto](../../../../data/text/text_2.asm#L609)

<a id="lances-room"></a>
## Lances Room

**Equipes de batalha:** [Lance](../teams/elite-four/lance.md).

Mapa — [Objetos e entradas](../../../../data/maps/objects/LancesRoom.asm). · [Cabeçalho](../../../../data/maps/headers/LancesRoom.asm) · [Script do mapa](../../../../scripts/LancesRoom.asm)

### Acessos

- (24, 16) → [Agathas Room](indigo-plateau.md#agathas-room) · entrada 3.
- (5, 0) → [Champions Room](indigo-plateau.md#champions-room) · entrada 1.
- (6, 0) → [Champions Room](indigo-plateau.md#champions-room) · entrada 1.

### NPCs e objetos

<a id="lances-room-lancesroomlancetext"></a>
<a id="lances-room-lancesroomlancebeforebattletext"></a>
<a id="lances-room-lancesroomlanceendbattletext"></a>
<a id="lances-room-lancesroomlanceafterbattletext"></a>
#### [Lance](../../../../data/maps/objects/LancesRoom.asm#L2)

- Sprite — [Lance](../../../../data/maps/objects/LancesRoom.asm#L15).
- Posição — (6, 1).
- Equipe — Gyarados niv. 58, Dragonair niv. 56, Dragonair niv. 56, Aerodactyl niv. 60, Dragonite niv. 62. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Ah! I heard about you, &lt;PLAYER&gt;! I lead the ELITE FOUR! You can call me LANCE the dragon trainer! You know that dragons are mythical Pokémon! They're hard to catch and raise, but their powers are superior! They're virtually indestructible! Well, are you ready to lose? Your LEAGUE challenge ends with me, &lt;PLAYER&gt;!”* · [Texto](../../../../text/LancesRoom.asm#L1)
- Ao terminar a batalha — *“That's it! I hate to admit it, but you are a Pokémon master!”* · [Texto](../../../../text/LancesRoom.asm#L30)
- Após a batalha — *“I still can't believe my dragons lost to you, &lt;PLAYER&gt;! You are now the Pokémon LEAGUE champion! ...Or, you would have been, but you have one more challenge ahead. You have to face another trainer! His name is... &lt;RIVAL&gt;! He beat the ELITE FOUR before you! He is the real Pokémon LEAGUE champion!”* · [Texto](../../../../text/LancesRoom.asm#L38)
- Rotina — [Interação](../../../../scripts/LancesRoom.asm#L139).

<a id="hall-of-fame"></a>
## Hall Of Fame

Mapa — [Objetos e entradas](../../../../data/maps/objects/HallOfFame.asm). · [Cabeçalho](../../../../data/maps/headers/HallOfFame.asm) · [Script do mapa](../../../../scripts/HallOfFame.asm)

### Acessos

- (4, 7) → [Champions Room](indigo-plateau.md#champions-room) · entrada 3.
- (5, 7) → [Champions Room](indigo-plateau.md#champions-room) · entrada 4.

### NPCs e objetos

<a id="hall-of-fame-halloffameoaktext"></a>
#### [Professor Oak](../../../../data/maps/objects/HallOfFame.asm#L2)

- Sprite — [Professor Oak](../../../../data/maps/objects/HallOfFame.asm#L14).
- Posição — (5, 2).
- Diálogo — *“OAK: Er-hem! Congratulations, &lt;PLAYER&gt;! This floor is the Pokémon HALL OF FAME! Pokémon LEAGUE champions are honored for their exploits here! Their Pokémon are also recorded in the HALL OF FAME! &lt;PLAYER&gt;! You have endeavored hard to become the new LEAGUE champion! Congratulations, &lt;PLAYER&gt;, you and your Pokémon are HALL OF FAMERs!”* · [Texto](../../../../text/HallOfFame.asm#L1)
- Rotina — [Interação](../../../../scripts/HallOfFame.asm#L111).

<a id="champions-room"></a>
## Champions Room

**Equipes de batalha:** [Blue](../teams/blue.md#liga).

Mapa — [Objetos e entradas](../../../../data/maps/objects/ChampionsRoom.asm). · [Cabeçalho](../../../../data/maps/headers/ChampionsRoom.asm) · [Script do mapa](../../../../scripts/ChampionsRoom.asm)

### Acessos

- (3, 7) → [Lances Room](indigo-plateau.md#lances-room) · entrada 2.
- (4, 7) → [Lances Room](indigo-plateau.md#lances-room) · entrada 3.
- (3, 0) → [Hall Of Fame](indigo-plateau.md#hall-of-fame) · entrada 1.
- (4, 0) → [Hall Of Fame](indigo-plateau.md#hall-of-fame) · entrada 1.

### NPCs e objetos

<a id="champions-room-championsroomrivaltext"></a>
<a id="champions-room-championsroomrivalafterbattletext"></a>
#### [Blue](../../../../data/maps/objects/ChampionsRoom.asm#L2)

- Sprite — [Blue](../../../../data/maps/objects/ChampionsRoom.asm#L17).
- Posição — (4, 2).
- Após a batalha — *“Why? Why did I lose? I never made any mistakes raising my Pokémon... Darn it! You're the new Pokémon LEAGUE champion! Although I don't like to admit it.”* · [Texto](../../../../text/ChampionsRoom.asm#L68)
- Diálogo — *“&lt;RIVAL&gt;: Hey! I was looking forward to seeing you, &lt;PLAYER&gt;! My rival should be strong to keep me sharp! While working on Pokédex, I looked all over for powerful Pokémon! Not only that, I assembled teams that would beat any Pokémon type! And now! I'm the Pokémon LEAGUE champion! &lt;PLAYER&gt;! Do you know what that means? I'll tell you! I am the most powerful trainer in the world!”* · [Texto](../../../../text/ChampionsRoom.asm#L1)
- Rotina — [Interação](../../../../scripts/ChampionsRoom.asm#L241).

<a id="champions-room-championsroomoaktext"></a>
<a id="champions-room-championsroomoakcongratulatesplayertext"></a>
<a id="champions-room-championsroomoakdisappointedwithrivaltext"></a>
<a id="champions-room-championsroomoakcomewithmetext"></a>
#### [Professor Oak](../../../../data/maps/objects/ChampionsRoom.asm#L3)

- Sprite — [Professor Oak](../../../../data/maps/objects/ChampionsRoom.asm#L18).
- Posição — (3, 7).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Aparece durante [esta cena](../../../../scripts/ChampionsRoom.asm#L101).
- Presença — Desaparece durante [esta cena](../../../../scripts/ChampionsRoom.asm#L186).
- Diálogo — *“OAK: &lt;PLAYER&gt;!”* · [Texto](../../../../text/ChampionsRoom.asm#L84)
- Diálogo — *“OAK: So, you won! Congratulations! You're the new Pokémon LEAGUE champion! You've grown up so much since you first left with [wNameBuffer] ! &lt;PLAYER&gt;, you have come of age!”* · [Texto](../../../../text/ChampionsRoom.asm#L88)
- Diálogo — *“OAK: &lt;RIVAL&gt;! I'm disappointed! I came when I heard you beat the ELITE FOUR! But, when I got here, you had already lost! &lt;RIVAL&gt;! Do you understand why you lost? You have forgotten to treat your Pokémon with trust and love! Without them, you will never become a champ again!”* · [Texto](../../../../text/ChampionsRoom.asm#L106)
- Diálogo — *“OAK: &lt;PLAYER&gt;! You understand that your victory was not just your own doing! The bond you share with your Pokémon is marvelous! &lt;PLAYER&gt;! Come with me!”* · [Texto](../../../../text/ChampionsRoom.asm#L132)
- Rotina — [Interação](../../../../scripts/ChampionsRoom.asm#L267).

### Cenas e interações adicionais

<a id="champions-room-rivaldefeatedtext"></a>
#### Rival Defeated

- Diálogo — *“NO! That can't be! You beat my best! After all that work to become LEAGUE champ? My reign is over already? It's not fair!”* · [Texto](../../../../text/ChampionsRoom.asm#L38)
- Rotina — [Interação](../../../../scripts/ChampionsRoom.asm#L255).

<a id="champions-room-rivalvictorytext"></a>
#### Rival Victory

- Diálogo — *“Hahaha! I won, I won! I'm too good for you, &lt;PLAYER&gt;! You did well to even reach me, &lt;RIVAL&gt;, the Pokémon genius! Nice try, loser! Hahaha!”* · [Texto](../../../../text/ChampionsRoom.asm#L52)
- Rotina — [Interação](../../../../scripts/ChampionsRoom.asm#L259).

<a id="indigo-plateau-lobby"></a>
## Indigo Plateau Lobby

Mapa — [Objetos e entradas](../../../../data/maps/objects/IndigoPlateauLobby.asm). · [Cabeçalho](../../../../data/maps/headers/IndigoPlateauLobby.asm) · [Script do mapa](../../../../scripts/IndigoPlateauLobby.asm)

### Acessos

- (7, 11) → mapa de origem · entrada 1.
- (8, 11) → mapa de origem · entrada 2.
- (8, 0) → [Loreleis Room](indigo-plateau.md#loreleis-room) · entrada 1.

### NPCs e objetos

<a id="indigo-plateau-lobby-indigoplateaulobbynursetext"></a>
#### [Enfermeira](../../../../data/maps/objects/IndigoPlateauLobby.asm#L2)

- Sprite — [Enfermeira](../../../../data/maps/objects/IndigoPlateauLobby.asm#L20).
- Posição — (7, 5).
- Rotina — [Interação](../../../../scripts/IndigoPlateauLobby.asm#L26).

<a id="indigo-plateau-lobby-indigoplateaulobbygymguidetext"></a>
#### [Guia do ginásio](../../../../data/maps/objects/IndigoPlateauLobby.asm#L3)

- Sprite — [Guia do ginásio](../../../../data/maps/objects/IndigoPlateauLobby.asm#L21).
- Posição — (4, 9).
- Diálogo — *“Yo! Champ in making! At Pokémon LEAGUE, you have to face the ELITE FOUR in succession. If you lose, you have to start all over again! This is it! Go for it!”* · [Texto](../../../../text/IndigoPlateauLobby.asm#L1)
- Rotina — [Interação](../../../../scripts/IndigoPlateauLobby.asm#L29).

<a id="indigo-plateau-lobby-indigoplateaulobbycooltrainerftext"></a>
#### [Treinadora](../../../../data/maps/objects/IndigoPlateauLobby.asm#L4)

- Sprite — [Treinadora](../../../../data/maps/objects/IndigoPlateauLobby.asm#L22).
- Posição — (5, 1).
- Diálogo — *“From here on, you face the ELITE FOUR one by one! If you win, a door opens to the next trainer! Good luck!”* · [Texto](../../../../text/IndigoPlateauLobby.asm#L16)
- Rotina — [Interação](../../../../scripts/IndigoPlateauLobby.asm#L33).

#### [Atendente](../../../../data/maps/objects/IndigoPlateauLobby.asm#L5)

- Sprite — [Atendente](../../../../data/maps/objects/IndigoPlateauLobby.asm#L23).
- Posição — (0, 5).
- Interação — [IndigoPlateauLobbyClerkText](shared-interactions.md#compartilhada-indigoplateaulobbyclerktext)..

<a id="indigo-plateau-lobby-indigoplateaulobbylinkreceptionisttext"></a>
#### [Recepcionista de conexão](../../../../data/maps/objects/IndigoPlateauLobby.asm#L6)

- Sprite — [Recepcionista de conexão](../../../../data/maps/objects/IndigoPlateauLobby.asm#L24).
- Posição — (13, 6).
- Rotina — [Interação](../../../../scripts/IndigoPlateauLobby.asm#L37).

<a id="indigo-plateau-lobby-indigoplateaulobbychanseytext"></a>
#### [Chansey](../../../../data/maps/objects/IndigoPlateauLobby.asm#L7)

- Sprite — [Chansey](../../../../data/maps/objects/IndigoPlateauLobby.asm#L25).
- Posição — (8, 5).
- Rotina — [Interação](../../../../scripts/IndigoPlateauLobby.asm#L40).


### Interações ocultas e cenário

#### Computador do Centro Pokémon

- Posição — (15, 7).
- [Declaração](../../../../data/events/hidden_events.asm#L300) · [Rotina](../../../../engine/events/hidden_events/pokecenter_pc.asm#L1).
- Ação — Abre o menu do computador.

<a id="loreleis-room"></a>
## Loreleis Room

**Equipes de batalha:** [Lorelei](../teams/elite-four/lorelei.md).

Mapa — [Objetos e entradas](../../../../data/maps/objects/LoreleisRoom.asm). · [Cabeçalho](../../../../data/maps/headers/LoreleisRoom.asm) · [Script do mapa](../../../../scripts/LoreleisRoom.asm)

### Acessos

- (4, 11) → [Indigo Plateau Lobby](indigo-plateau.md#indigo-plateau-lobby) · entrada 3.
- (5, 11) → [Indigo Plateau Lobby](indigo-plateau.md#indigo-plateau-lobby) · entrada 3.
- (4, 0) → [Brunos Room](indigo-plateau.md#brunos-room) · entrada 1.
- (5, 0) → [Brunos Room](indigo-plateau.md#brunos-room) · entrada 2.

### NPCs e objetos

<a id="loreleis-room-loreleisroomloreleitext"></a>
<a id="loreleis-room-loreleisroomloreleidontrunawaytext"></a>
<a id="loreleis-room-loreleisroomloreleibeforebattletext"></a>
<a id="loreleis-room-loreleisroomloreleiendbattletext"></a>
<a id="loreleis-room-loreleisroomloreleiafterbattletext"></a>
#### [Lorelei](../../../../data/maps/objects/LoreleisRoom.asm#L2)

- Sprite — [Lorelei](../../../../data/maps/objects/LoreleisRoom.asm#L16).
- Posição — (5, 2).
- Equipe — Dewgong niv. 54, Cloyster niv. 53, Slowbro niv. 54, Jynx niv. 56, Lapras niv. 56. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Welcome to Pokémon LEAGUE! I am LORELEI of the ELITE FOUR! No one can best me when it comes to icy Pokémon! Freezing moves are powerful! Your Pokémon will be at my mercy when they are frozen solid! Hahaha! Are you ready?”* · [Texto](../../../../text/LoreleisRoom.asm#L1)
- Ao terminar a batalha — *“How dare you!”* · [Texto](../../../../text/LoreleisRoom.asm#L24)
- Após a batalha — *“You're better than I thought! Go on ahead! You only got a taste of Pokémon LEAGUE power!”* · [Texto](../../../../text/LoreleisRoom.asm#L29)
- Diálogo — *“Someone's voice: Don't run away!”* · [Texto](../../../../text/LoreleisRoom.asm#L39)
- Rotina — [Interação](../../../../scripts/LoreleisRoom.asm#L130).

<a id="brunos-room"></a>
## Brunos Room

**Equipes de batalha:** [Bruno](../teams/elite-four/bruno.md).

Mapa — [Objetos e entradas](../../../../data/maps/objects/BrunosRoom.asm). · [Cabeçalho](../../../../data/maps/headers/BrunosRoom.asm) · [Script do mapa](../../../../scripts/BrunosRoom.asm)

### Acessos

- (4, 11) → [Loreleis Room](indigo-plateau.md#loreleis-room) · entrada 3.
- (5, 11) → [Loreleis Room](indigo-plateau.md#loreleis-room) · entrada 4.
- (4, 0) → [Agathas Room](indigo-plateau.md#agathas-room) · entrada 1.
- (5, 0) → [Agathas Room](indigo-plateau.md#agathas-room) · entrada 2.

### NPCs e objetos

<a id="brunos-room-brunosroombrunotext"></a>
<a id="brunos-room-brunosroombrunodontrunawaytext"></a>
<a id="brunos-room-brunobeforebattletext"></a>
<a id="brunos-room-brunoendbattletext"></a>
<a id="brunos-room-brunoafterbattletext"></a>
#### [Bruno](../../../../data/maps/objects/BrunosRoom.asm#L2)

- Sprite — [Bruno](../../../../data/maps/objects/BrunosRoom.asm#L16).
- Posição — (5, 2).
- Equipe — Onix niv. 53, Hitmonchan niv. 55, Hitmonlee niv. 55, Onix niv. 56, Machamp niv. 58. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“I am BRUNO of the ELITE FOUR! Through rigorous training, people and Pokémon can become stronger! I've weight trained with my Pokémon! &lt;PLAYER&gt;! We will grind you down with our superior power! Hoo hah!”* · [Texto](../../../../text/BrunosRoom.asm#L1)
- Ao terminar a batalha — *“Why? How could I lose?”* · [Texto](../../../../text/BrunosRoom.asm#L23)
- Após a batalha — *“My job is done! Go face your next challenge!”* · [Texto](../../../../text/BrunosRoom.asm#L28)
- Diálogo — *“Someone's voice: Don't run away!”* · [Texto](../../../../text/BrunosRoom.asm#L34)
- Rotina — [Interação](../../../../scripts/BrunosRoom.asm#L128).

<a id="agathas-room"></a>
## Agathas Room

**Equipes de batalha:** [Agatha](../teams/elite-four/agatha.md).

Mapa — [Objetos e entradas](../../../../data/maps/objects/AgathasRoom.asm). · [Cabeçalho](../../../../data/maps/headers/AgathasRoom.asm) · [Script do mapa](../../../../scripts/AgathasRoom.asm)

### Acessos

- (4, 11) → [Brunos Room](indigo-plateau.md#brunos-room) · entrada 3.
- (5, 11) → [Brunos Room](indigo-plateau.md#brunos-room) · entrada 4.
- (4, 0) → [Lances Room](indigo-plateau.md#lances-room) · entrada 1.
- (5, 0) → [Lances Room](indigo-plateau.md#lances-room) · entrada 1.

### NPCs e objetos

<a id="agathas-room-agathasroomagathatext"></a>
<a id="agathas-room-agathasroomagathadontrunawaytext"></a>
<a id="agathas-room-agathabeforebattletext"></a>
<a id="agathas-room-agathaendbattletext"></a>
<a id="agathas-room-agathaafterbattletext"></a>
#### [Agatha](../../../../data/maps/objects/AgathasRoom.asm#L2)

- Sprite — [Agatha](../../../../data/maps/objects/AgathasRoom.asm#L16).
- Posição — (5, 2).
- Equipe — Gengar niv. 56, Golbat niv. 56, Haunter niv. 55, Arbok niv. 58, Gengar niv. 60. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“I am AGATHA of the ELITE FOUR! OAK's taken a lot of interest in you, child! That old duff was once tough and handsome! That was decades ago! Now he just wants to fiddle with his Pokédex! He's wrong! Pokémon are for fighting! &lt;PLAYER&gt;! I'll show you how a real trainer fights!”* · [Texto](../../../../text/AgathasRoom.asm#L1)
- Ao terminar a batalha — *“Woo-hoo! You're something special, child!”* · [Texto](../../../../text/AgathasRoom.asm#L25)
- Após a batalha — *“You win! I see what the old duff sees in you now! I have nothing else to say! Run along now, child!”* · [Texto](../../../../text/AgathasRoom.asm#L31)
- Diálogo — *“Someone's voice: Don't run away!”* · [Texto](../../../../text/AgathasRoom.asm#L41)
- Rotina — [Interação](../../../../scripts/AgathasRoom.asm#L131).

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Solenidade e reconhecimento.
**Eventos de referência** — Yellow: Elite dos Quatro, campeão e Hall da Fama. Hack: Blue reconhece a vitória e rematches ficam disponíveis.
**Referências narrativas** — [11-league](../acts/11-league.md).
**Conhecimento local** — Treinadores conhecem as regras da Liga e seus próprios desafios.
**Continuidade** — A confiança de Pallet retorna como medida da jornada; o pós-jogo reabre os desafios.

- [Guia do ginásio](../../../../data/maps/objects/IndigoPlateauLobby.asm#L21) · Interação existente · [Texto](../../../../text/IndigoPlateauLobby.asm#L1) · [Rotina](../../../../scripts/IndigoPlateauLobby.asm#L29). “Todo treinador chega aqui com uma história. A Liga põe suas escolhas à prova.”

- [Treinadora](../../../../data/maps/objects/IndigoPlateauLobby.asm#L22) · Interação existente · [Texto](../../../../text/IndigoPlateauLobby.asm#L16) · [Rotina](../../../../scripts/IndigoPlateauLobby.asm#L33). “Seus parceiros percorreram Kanto com você. Lembre disso antes de entrar.”

**Exibição** — Usar a interação existente. Se a fala mencionar um acontecimento ainda não ocorrido, manter uma versão neutra até sua conclusão; confirmar a flag disponível antes de implementar a variante.

### Variantes por progresso

- **Após a primeira Liga** · [Guia do ginásio](../../../../data/maps/objects/IndigoPlateauLobby.asm#L21) — “Os líderes aceitaram novos desafios. Você pode voltar para treinar com eles.”

Propostas de exibição. As variantes locais usam a interação vinculada; as cenas planejadas dependem dos eventos da hack. Confirmar a presença antes de implementar.
