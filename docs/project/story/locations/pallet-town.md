# Pallet Town

## Descrição

Ponto de partida da jornada. A cidade reúne as casas do protagonista e de Blue e o laboratório de Oak.

## Construções

3 prédios com entrada, sendo 2 casas e 1 laboratório. A contagem considera destinos com entrada no mapa; fachadas decorativas podem existir sem interior acessível. Consulte os acessos abaixo para as coordenadas.


## Narrativa da hack

Oak entrega Pikachu ao protagonista. Blue inicia sua própria jornada, seguro de que sua experiência e seu conhecimento lhe garantem vantagem. O vínculo com Pikachu começa em pequenas interações durante o caminho.

Fala de Blue

> BLUE: Você trouxe seu próprio público? Ótimo. Alguém precisa assistir.
>
> Você vai mesmo andar com ele aí fora? Bom, alguém precisa carregar o peso da equipe.

A provocação reaparece de maneira diferente ao longo da jornada. Ver [Blue](../characters/blue.md).

## Atos relacionados

- [Ato 01-pallet](../acts/01-pallet.md)

<a id="pallet-town"></a>
## Exterior de Pallet Town

Mapa — [Objetos e entradas](../../../../data/maps/objects/PalletTown.asm). · [Cabeçalho](../../../../data/maps/headers/PalletTown.asm) · [Script do mapa](../../../../scripts/PalletTown.asm)

O exterior liga as duas casas ao laboratório e à saída para a Route 1. A conexão ao sul aponta para a Route 21. A intervenção de Oak ocorre quando o jogador tenta sair pelo norte antes de segui-lo ao laboratório. [Script](../../../../scripts/PalletTown.asm).

### Acessos

- Norte — [Route 1](routes/route-01.md#route-1).
- Sul — [Route 21](routes/route-21.md#route-21).
- (5, 5) → [Reds House 1F](pallet-town.md#reds-house-1f) · entrada 1.
- (13, 5) → [Blues House](pallet-town.md#blues-house) · entrada 1.
- (12, 11) → [Oaks Lab](pallet-town.md#oaks-lab) · entrada 2.

### NPCs e objetos

<a id="pallet-town-pallettownoaktext"></a>
<a id="pallet-town-pallettownoakcomewithme"></a>
#### [Professor Oak](../../../../data/maps/objects/PalletTown.asm#L2)

- Sprite — [Professor Oak](../../../../data/maps/objects/PalletTown.asm#L21).
- Posição — (10, 4).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Aparece durante [esta cena](../../../../scripts/PalletTown.asm#L54).
- Diálogo — *“OAK: Hey! Wait! Don't go out!”* · [Texto](../../../../text/PalletTown.asm#L1)
- Diálogo — *“OAK: That was close! Wild Pokémon live in tall grass!”* · [Texto](../../../../text/PalletTown.asm#L6)
- Diálogo — *“OAK: Whew...”* · [Texto](../../../../text/PalletTown.asm#L14)
- Diálogo — *“OAK: A Pokémon can appear anytime in tall grass. You need your own Pokémon for your protection. I know! Here, come with me!”* · [Texto](../../../../text/PalletTown.asm#L18)
- Rotina — [Interação](../../../../scripts/PalletTown.asm#L233).

<a id="pallet-town-pallettowngirltext"></a>
#### [Garota](../../../../data/maps/objects/PalletTown.asm#L3)

- Sprite — [Garota](../../../../data/maps/objects/PalletTown.asm#L22).
- Posição — (3, 8).
- Movimento — Livre.
- Diálogo — *“I'm raising Pokémon too! When they get strong, they can protect me!”* · [Texto](../../../../text/PalletTown.asm#L32)
- Rotina — [Interação](../../../../scripts/PalletTown.asm#L279).

<a id="pallet-town-pallettownfishertext"></a>
#### [Pescador](../../../../data/maps/objects/PalletTown.asm#L4)

- Sprite — [Pescador](../../../../data/maps/objects/PalletTown.asm#L23).
- Posição — (11, 14).
- Movimento — Livre.
- Diálogo — *“Technology is incredible! You can now store and recall items and Pokémon as data via PC!”* · [Texto](../../../../text/PalletTown.asm#L41)
- Rotina — [Interação](../../../../scripts/PalletTown.asm#L283).

### Placas e cenário

<a id="pallet-town-pallettownoakslabsigntext"></a>
#### [Placa — Laboratório de Oak](../../../../data/maps/objects/PalletTown.asm#L15)

- Posição — (13, 13).
- Diálogo — *“OAK Pokémon RESEARCH LAB”* · [Texto](../../../../text/PalletTown.asm#L51)
- Rotina — [Interação](../../../../scripts/PalletTown.asm#L287).

<a id="pallet-town-pallettownsigntext"></a>
#### [Placa](../../../../data/maps/objects/PalletTown.asm#L16)

- Posição — (7, 9).
- Diálogo — *“PALLET TOWN Shades of your journey await!”* · [Texto](../../../../text/PalletTown.asm#L56)
- Rotina — [Interação](../../../../scripts/PalletTown.asm#L291).

<a id="pallet-town-pallettownplayershousesigntext"></a>
#### [Placa — Casa do protagonista](../../../../data/maps/objects/PalletTown.asm#L17)

- Posição — (3, 5).
- Diálogo — *“&lt;PLAYER&gt;'s house”* · [Texto](../../../../text/PalletTown.asm#L62)
- Rotina — [Interação](../../../../scripts/PalletTown.asm#L310).

<a id="pallet-town-pallettownrivalshousesigntext"></a>
#### [Placa — Casa de Blue](../../../../data/maps/objects/PalletTown.asm#L18)

- Posição — (11, 5).
- Diálogo — *“&lt;RIVAL&gt;'s house”* · [Texto](../../../../text/PalletTown.asm#L66)
- Rotina — [Interação](../../../../scripts/PalletTown.asm#L314).

### Encontros selvagens

#### Super Rod
Distribuição após a fisgada.
[Tabela](../../../../data/wild/super_rod.asm) · [Seleção](../../../../engine/items/super_rod.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Staryu | 5, 10 | 153/256 (59,77%) |
| Tentacool | 10 | 76/256 (29,69%) |
| Tangela | 10 | 27/256 (10,55%) |

<a id="reds-house-1f"></a>
## Casa do protagonista — primeiro andar

Mapa — [Objetos e entradas](../../../../data/maps/objects/RedsHouse1F.asm). · [Cabeçalho](../../../../data/maps/headers/RedsHouse1F.asm) · [Script do mapa](../../../../scripts/RedsHouse1F.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 1.
- (3, 7) → mapa de origem · entrada 1.
- (7, 1) → [Reds House 2F](pallet-town.md#reds-house-2f) · entrada 1.

### NPCs e objetos

<a id="reds-house-1f-redshouse1fmomtext"></a>
#### [Mãe](../../../../data/maps/objects/RedsHouse1F.asm#L2)

- Sprite — [Mãe](../../../../data/maps/objects/RedsHouse1F.asm#L16).
- Posição — (5, 4).
- Ao oferecer descanso — *“MOM: &lt;PLAYER&gt;, if you drive your Pokémon too hard, they'll dislike you. You should take a rest.”* · [Texto](../../../../text/RedsHouse1F.asm#L12)
- Após recuperar a equipe — *“MOM: Oh good! You and your Pokémon are looking great! Take care now!”* · [Texto](../../../../text/RedsHouse1F.asm#L23)
- Antes de receber o inicial — *“MOM: Right. All boys leave home someday. It said so on TV. PROF.OAK, next door, is looking for you.”* · [Texto](../../../../text/RedsHouse1F.asm#L1)
- Rotina — [Interação](../../../../scripts/RedsHouse1F.asm#L10).

### Placas e cenário

<a id="reds-house-1f-redshouse1ftvtext"></a>
#### [Televisão](../../../../data/maps/objects/RedsHouse1F.asm#L13)

- Posição — (3, 1).
- Diálogo — *“A movie is on TV. Pokémon in Love by Cleavon Schpielbunk! I better go too.”* · [Texto](../../../../text/RedsHouse1F.asm#L31)
- Diálogo — *“Oops, wrong side.”* · [Texto](../../../../text/RedsHouse1F.asm#L40)
- Rotina — [Interação](../../../../scripts/RedsHouse1F.asm#L15).

<a id="reds-house-2f"></a>
## Casa do protagonista — segundo andar

Mapa — [Objetos e entradas](../../../../data/maps/objects/RedsHouse2F.asm). · [Cabeçalho](../../../../data/maps/headers/RedsHouse2F.asm) · [Script do mapa](../../../../scripts/RedsHouse2F.asm)

### Acessos

- (7, 1) → [Reds House 1F](pallet-town.md#reds-house-1f) · entrada 3.
- (7, 2) → [Mt Moon B2F](mt-moon.md#mt-moon-b2f) · entrada 4. (somente no modo de depuração).
- (7, 3) → [Rocket Hideout Elevator](rocket-hideout.md#rocket-hideout-elevator) · entrada 1. (somente no modo de depuração).
- (7, 4) → [Pokemon Tower 7F](pokemon-tower.md#pokemon-tower-7f) · entrada 1. (somente no modo de depuração).
- (7, 5) → [Silph Co. 11F](silph-co.md#silph-co-11f) · entrada 4. (somente no modo de depuração).


### Interações ocultas e cenário

#### Computador do quarto

- Posição — (0, 1).
- [Declaração](../../../../data/events/hidden_events.asm#L324) · [Rotina](../../../../engine/events/hidden_events/reds_room.asm#L9).
- Ação — Abre o computador do jogador.

#### Console do quarto

- Posição — (3, 5).
- [Declaração](../../../../data/events/hidden_events.asm#L325) · [Rotina](../../../../engine/events/hidden_events/reds_room.asm#L1).
- *“&lt;PLAYER&gt; is playing the SNES! ...Okay! It's time to go!”* · [Texto](../../../../data/text/text_2.asm#L614)

<a id="blues-house"></a>
## Casa de Blue

Mapa — [Objetos e entradas](../../../../data/maps/objects/BluesHouse.asm). · [Cabeçalho](../../../../data/maps/headers/BluesHouse.asm) · [Script do mapa](../../../../scripts/BluesHouse.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 2.
- (3, 7) → mapa de origem · entrada 2.

### NPCs e objetos

<a id="blues-house-blueshousedaisysittingtext"></a>
<a id="blues-house-blueshousedaisyrivalatlabtext"></a>
<a id="blues-house-blueshousedaisyoffermaptext"></a>
<a id="blues-house-gotmaptext"></a>
<a id="blues-house-blueshousedaisybagfulltext"></a>
<a id="blues-house-blueshousedaisyusemaptext"></a>
#### [Daisy](../../../../data/maps/objects/BluesHouse.asm#L2)

- Sprite — [Daisy](../../../../data/maps/objects/BluesHouse.asm#L16).
- Posição — (2, 3).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/PalletTown.asm#L203).
- Antes de receber a Pokédex — *“Hi &lt;PLAYER&gt;! &lt;RIVAL&gt; is out at Grandpa's lab.”* · [Texto](../../../../text/BluesHouse.asm#L1)
- Ao oferecer o mapa — *“Grandpa asked you to run an errand? Here, this will help you!”* · [Texto](../../../../text/BluesHouse.asm#L7)
- Ao receber — *“&lt;PLAYER&gt; got a [wStringBuffer] !”* · [Texto](../../../../text/BluesHouse.asm#L14)
- Após receber o mapa — *“Use the TOWN MAP to find out where you are.”* · [Texto](../../../../text/BluesHouse.asm#L26)
- Sem espaço na mochila — *“You have too much stuff with you.”* · [Texto](../../../../text/BluesHouse.asm#L21)
- Rotina — [Interação](../../../../scripts/BluesHouse.asm#L26).

<a id="blues-house-blueshousedaisywalkingtext"></a>
#### [Daisy](../../../../data/maps/objects/BluesHouse.asm#L3)

- Sprite — [Daisy](../../../../data/maps/objects/BluesHouse.asm#L17).
- Posição — (6, 4).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Aparece durante [esta cena](../../../../scripts/PalletTown.asm#L203).
- Movimento — Vertical.
- Diálogo — *“Spending time with your Pokémon makes them more friendly to you.”* · [Texto](../../../../text/BluesHouse.asm#L32)
- Rotina — [Interação](../../../../scripts/BluesHouse.asm#L82).

<a id="blues-house-blueshousetownmaptext"></a>
#### [Pokedex](../../../../data/maps/objects/BluesHouse.asm#L4)

- Sprite — [Pokedex](../../../../data/maps/objects/BluesHouse.asm#L18).
- Posição — (3, 3).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/BluesHouse.asm#L26).
- Diálogo — *“It's a big map! This is useful!”* · [Texto](../../../../text/BluesHouse.asm#L39)
- Rotina — [Interação](../../../../scripts/BluesHouse.asm#L86).


### Interações ocultas e cenário

#### Estante

- Posição — (0, 1), (1, 1), (7, 1).
- [Declaração](../../../../data/events/hidden_events.asm#L329) · [Rotina](../../../../engine/events/hidden_events/blues_room.asm#L7).
- *“Crammed full of Pokémon books!”* · [Texto](../../../../data/text/text_2.asm#L291)

<a id="oaks-lab"></a>
## Laboratório de Oak

**Equipes de batalha:** [Blue](../teams/blue.md#pallet).

Mapa — [Objetos e entradas](../../../../data/maps/objects/OaksLab.asm). · [Cabeçalho](../../../../data/maps/headers/OaksLab.asm) · [Script do mapa](../../../../scripts/OaksLab.asm)

### Acessos

- (4, 11) → mapa de origem · entrada 3.
- (5, 11) → mapa de origem · entrada 3.

### NPCs e objetos

<a id="oaks-lab-oakslabrivaltext"></a>
<a id="oaks-lab-oakslabrivalilltakeyouontext"></a>
<a id="oaks-lab-oakslabrivalsmellyoulatertext"></a>
<a id="oaks-lab-oakslabrivalfedupwithwaitingtext"></a>
<a id="oaks-lab-oakslabrivalwhataboutmetext"></a>
<a id="oaks-lab-oakslabrivalreceivedmontext"></a>
<a id="oaks-lab-oakslabrivalgrampstext"></a>
<a id="oaks-lab-oakslabrivalmypokemonhasgrownstrongertext"></a>
<a id="oaks-lab-oakslabrivalleaveitalltometext"></a>
<a id="oaks-lab-oakslabrivaltakestext1"></a>
<a id="oaks-lab-oakslabrivaltakestext2"></a>
<a id="oaks-lab-oakslabrivaltakestext3"></a>
<a id="oaks-lab-oakslabrivaltakestext4"></a>
<a id="oaks-lab-oakslabrivaltakestext5"></a>
<a id="oaks-lab-oakslabrivalipickedthewrongpokemontext"></a>
<a id="oaks-lab-oakslabrivalamigreatorwhattext"></a>
#### [Blue](../../../../data/maps/objects/OaksLab.asm#L2)

- Sprite — [Blue](../../../../data/maps/objects/OaksLab.asm#L22).
- Posição — (4, 3).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/OaksLab.asm#L438).
- Presença — Aparece durante [esta cena](../../../../scripts/OaksLab.asm#L497).
- Presença — Desaparece durante [esta cena](../../../../scripts/OaksLab.asm#L615).
- Equipe — Eevee niv. 5. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Diálogo — *“&lt;RIVAL&gt;: Yo &lt;PLAYER&gt;! Gramps isn't around! I ran here 'cos he said he had a Pokémon for me.”* · [Texto](../../../../text/OaksLab.asm#L1)
- Diálogo — *“&lt;RIVAL&gt;: Humph! I'll get a better Pokémon than you!”* · [Texto](../../../../text/OaksLab.asm#L11)
- Diálogo — *“&lt;RIVAL&gt;: Heh, my Pokémon looks a lot stronger.”* · [Texto](../../../../text/OaksLab.asm#L17)
- Diálogo — *“&lt;RIVAL&gt;: Wait &lt;PLAYER&gt;! Let's check out our Pokémon! Come on, I'll take you on!”* · [Texto](../../../../text/OaksLab.asm#L260)
- Diálogo — *“&lt;RIVAL&gt;: Okay! I'll make my Pokémon fight to toughen it up! &lt;PLAYER&gt;! Gramps! Smell you later!”* · [Texto](../../../../text/OaksLab.asm#L282)
- Diálogo — *“&lt;RIVAL&gt;: Gramps! I'm fed up with waiting!”* · [Texto](../../../../text/OaksLab.asm#L161)
- Diálogo — *“&lt;RIVAL&gt;: Hey! Gramps! What about me?”* · [Texto](../../../../text/OaksLab.asm#L190)
- Diálogo — *“&lt;RIVAL&gt;: No way! &lt;PLAYER&gt;, I want this Pokémon!”* · [Texto](../../../../text/OaksLab.asm#L202)
- Diálogo — *“&lt;RIVAL&gt; snatched the Pokémon!”* · [Texto](../../../../text/OaksLab.asm#L208)
- Diálogo — *“OAK: &lt;RIVAL&gt;! What are you doing?”* · [Texto](../../../../text/OaksLab.asm#L213)
- Diálogo — *“&lt;RIVAL&gt;: Gramps, I want this one!”* · [Texto](../../../../text/OaksLab.asm#L218)
- Diálogo — *“OAK: But, I... Oh, all right then. That Pokémon is yours. I was going to give you one anyway... &lt;PLAYER&gt;, come over here.”* · [Texto](../../../../text/OaksLab.asm#L223)
- Diálogo — *“&lt;RIVAL&gt;: Gramps!”* · [Texto](../../../../text/OaksLab.asm#L316)
- Diálogo — *“&lt;RIVAL&gt;: Gramps, my Pokémon has grown stronger! Check it out!”* · [Texto](../../../../text/OaksLab.asm#L320)
- Diálogo — *“&lt;RIVAL&gt;: Alright Gramps! Leave it all to me! &lt;PLAYER&gt;, I hate to say it, but I don't need you! I know! I'll borrow a TOWN MAP from my sis! I'll tell her not to lend you one, &lt;PLAYER&gt;! Hahaha!”* · [Texto](../../../../text/OaksLab.asm#L382)
- Diálogo — *“WHAT? Unbelievable! I picked the wrong Pokémon!”* · [Texto](../../../../text/OaksLab.asm#L270)
- Diálogo — *“&lt;RIVAL&gt;: Yeah! Am I great or what?”* · [Texto](../../../../text/OaksLab.asm#L277)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L741).

<a id="oaks-lab-oakslabeeveepokeballtext"></a>
#### [Item no chão](../../../../data/maps/objects/OaksLab.asm#L3)

- Sprite — [Poké Ball](../../../../data/maps/objects/OaksLab.asm#L23).
- Posição — (7, 3).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/OaksLab.asm#L218).
- Diálogo — *“That's a # BALL. There's a Pokémon inside!”* · [Texto](../../../../text/OaksLab.asm#L23)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L772).

<a id="oaks-lab-oakslaboak1text"></a>
#### [Professor Oak](../../../../data/maps/objects/OaksLab.asm#L4)

- Sprite — [Professor Oak](../../../../data/maps/objects/OaksLab.asm#L24).
- Posição — (5, 2).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Aparece durante [esta cena](../../../../scripts/OaksLab.asm#L71).
- Diálogo — *“OAK: Go ahead, it's yours!”* · [Texto](../../../../text/OaksLab.asm#L29)
- Diálogo — *“OAK: If a wild Pokémon appears, your Pokémon can fight against it! Afterward, go on to the next town.”* · [Texto](../../../../text/OaksLab.asm#L34)
- Diálogo — *“OAK: You should talk to it and see how it feels.”* · [Texto](../../../../text/OaksLab.asm#L44)
- Diálogo — *“OAK: Oh, &lt;PLAYER&gt;! How is my old Pokémon? Well, it seems to like you a lot. You must be talented as a Pokémon trainer! What? You have something for me? &lt;PLAYER&gt; delivered OAK's PARCEL.”* · [Texto](../../../../text/OaksLab.asm#L50)
- Diálogo — *“Ah! This is the custom Poké Ball I ordered! Thanks, &lt;PLAYER&gt;! By the way, I must ask you to do something for me.”* · [Texto](../../../../text/OaksLab.asm#L70)
- Diálogo — *“Pokémon around the world wait for you, &lt;PLAYER&gt;!”* · [Texto](../../../../text/OaksLab.asm#L83)
- Ao receber — *“OAK: You can't get detailed data on Pokémon by just seeing them. You must catch them! Use these to capture wild Pokémon. &lt;PLAYER&gt; got 5 Poké Balls!”* · [Texto](../../../../text/OaksLab.asm#L89)
- Após receber o item — *“When a wild Pokémon appears, it's fair game. Just like I showed you, throw a # BALL at it and try to catch it! This won't always work, though. A healthy Pokémon could escape. You have to be lucky!”* · [Texto](../../../../text/OaksLab.asm#L104)
- Diálogo — *“OAK: Come see me sometimes. I want to know how your Pokédex is coming along.”* · [Texto](../../../../text/OaksLab.asm#L124)
- Diálogo — *“OAK: Good to see you! How is your Pokédex coming? Here, let me take a look!”* · [Texto](../../../../text/OaksLab.asm#L133)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L798).

<a id="oaks-lab-oakslabpokedextext"></a>
#### [Pokedex](../../../../data/maps/objects/OaksLab.asm#L5)

- Sprite — [Pokedex](../../../../data/maps/objects/OaksLab.asm#L25).
- Posição — (2, 1).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/OaksLab.asm#L541).
- Diálogo — *“It's encyclopedia- like, but the pages are blank!”* · [Texto](../../../../text/OaksLab.asm#L141)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L911).

#### [Pokedex](../../../../data/maps/objects/OaksLab.asm#L6)

- Sprite — [Pokedex](../../../../data/maps/objects/OaksLab.asm#L26).
- Posição — (3, 1).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/OaksLab.asm#L541).
- Diálogo — *“It's encyclopedia- like, but the pages are blank!”* · [Texto](../../../../text/OaksLab.asm#L141)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L911).

<a id="oaks-lab-oakslaboak2text"></a>
#### [Professor Oak](../../../../data/maps/objects/OaksLab.asm#L7)

- Sprite — [Professor Oak](../../../../data/maps/objects/OaksLab.asm#L27).
- Posição — (5, 10).
- Estado inicial — oculto em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Aparece durante [esta cena](../../../../scripts/OaksLab.asm#L39).
- Presença — Desaparece durante [esta cena](../../../../scripts/OaksLab.asm#L71).
- Diálogo — *“?”* · [Texto](../../../../text/OaksLab.asm#L147)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L921).

<a id="oaks-lab-oakslabgirltext"></a>
#### [Garota](../../../../data/maps/objects/OaksLab.asm#L8)

- Sprite — [Garota](../../../../data/maps/objects/OaksLab.asm#L28).
- Posição — (1, 9).
- Movimento — Vertical.
- Diálogo — *“PROF.OAK is the authority on Pokémon! Many Pokémon trainers hold him in high regard!”* · [Texto](../../../../text/OaksLab.asm#L151)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L925).

<a id="oaks-lab-oakslabscientisttext"></a>
#### [Cientista](../../../../data/maps/objects/OaksLab.asm#L9)

- Sprite — [Cientista](../../../../data/maps/objects/OaksLab.asm#L29).
- Posição — (2, 10).
- Diálogo — *“I study Pokémon as PROF.OAK's AIDE.”* · [Texto](../../../../text/OaksLab.asm#L400)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L1136).

#### [Cientista](../../../../data/maps/objects/OaksLab.asm#L10)

- Sprite — [Cientista](../../../../data/maps/objects/OaksLab.asm#L30).
- Posição — (8, 10).
- Diálogo — *“I study Pokémon as PROF.OAK's AIDE.”* · [Texto](../../../../text/OaksLab.asm#L400)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L1136).

### Cenas e interações adicionais

<a id="oaks-lab-oakslaboakdontgoawayyettext"></a>
#### Oak Dont Go Away Yet

- Diálogo — *“OAK: Hey! Don't go away yet!”* · [Texto](../../../../text/OaksLab.asm#L255)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L1047).

<a id="oaks-lab-oakslaboakchoosemontext"></a>
#### Oak Choose Mon

- Diálogo — *“OAK: Hmm? &lt;RIVAL&gt;? Why are you here already? I said for you to come by later... Ah, whatever! Just wait there. Look, &lt;PLAYER&gt;! Do you see that ball on the table? It's called a # BALL. It holds a Pokémon inside. You may have it! Go on, take it!”* · [Texto](../../../../text/OaksLab.asm#L167)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L945).

<a id="oaks-lab-oakslaboakbepatienttext"></a>
#### Oak Be Patient

- Diálogo — *“OAK: Be patient, &lt;RIVAL&gt;, I'll give you one later.”* · [Texto](../../../../text/OaksLab.asm#L196)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L965).

<a id="oaks-lab-oakslabplayerreceivedmontext"></a>
#### Player Received Mon

- Diálogo — *“OAK: &lt;PLAYER&gt;, this is the Pokémon I caught earlier. You can have it. I caught it in the wild and it's not tame yet.”* · [Texto](../../../../text/OaksLab.asm#L237)
- Ao receber — *“&lt;PLAYER&gt; received a [wNameBuffer] !”* · [Texto](../../../../text/OaksLab.asm#L248)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L1010).

<a id="oaks-lab-oakslaboakihavearequesttext"></a>
#### Oak I Have A Request

- Diálogo — *“OAK: Ah, &lt;RIVAL&gt;, good timing! I needed to ask both of you to do something for me.”* · [Texto](../../../../text/OaksLab.asm#L327)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L1115).

<a id="oaks-lab-oakslaboakmyinventionpokedextext"></a>
#### Oak My Invention Pokedex

- Diálogo — *“On the desk there is my invention, Pokédex! It automatically records data on Pokémon you've seen or caught! It's a hi-tech encyclopedia!”* · [Texto](../../../../text/OaksLab.asm#L336)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L1119).

<a id="oaks-lab-oakslaboakgotpokedextext"></a>
#### Oak Got Pokedex

- Ao receber — *“OAK: &lt;PLAYER&gt; and &lt;RIVAL&gt;! Take these with you! &lt;PLAYER&gt; got Pokédex from OAK!”* · [Texto](../../../../text/OaksLab.asm#L350)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L1123).

<a id="oaks-lab-oakslaboakthatwasmydreamtext"></a>
#### Oak That Was My Dream

- Diálogo — *“To make a complete guide on all the Pokémon in the world... That was my dream! But, I'm too old! I can't do it! So, I want you two to fulfill my dream for me! Get moving, you two! This is a great undertaking in Pokémon history!”* · [Texto](../../../../text/OaksLab.asm#L359)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L1128).

<a id="oaks-lab-oakslabpikachudislikespokeballstext1"></a>
#### Pikachu Dislikes Pokeballs

- Diálogo — *“OAK: What?”* · [Texto](../../../../text/OaksLab.asm#L292)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L1085).

<a id="oaks-lab-oakslabpikachudislikespokeballstext2"></a>
#### Pikachu Dislikes Pokeballs

- Diálogo — *“OAK: Would you look at that! It's odd, but it appears that your PIKACHU dislikes Poké Balls. You should just keep it with you. That should make it happy! You can talk to it and see how it feels about you.”* · [Texto](../../../../text/OaksLab.asm#L296)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L1097).

<a id="oaks-lab-oakslaboakgivestext"></a>
#### Oak Gives

- Diálogo — *“OAK: &lt;PLAYER&gt;, this is the Pokémon I caught earlier. You can have it. I caught it in the wild and it's not tame yet.”* · [Texto](../../../../text/OaksLab.asm#L237)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L1038).

<a id="oaks-lab-oakslabreceivedtext"></a>
#### Received

- Ao receber — *“&lt;PLAYER&gt; received a [wNameBuffer] !”* · [Texto](../../../../text/OaksLab.asm#L248)
- Rotina — [Interação](../../../../scripts/OaksLab.asm#L1042).

### Interações ocultas e cenário

#### Pôster do laboratório

- Posição — (4, 0).
- [Declaração](../../../../data/events/hidden_events.asm#L335) · [Rotina](../../../../engine/events/hidden_events/oaks_lab_posters.asm#L1).
- *“Push START to open the MENU!”* · [Texto](../../../../data/text/text_2.asm#L301)

#### Pôster do laboratório

- Posição — (5, 0).
- [Declaração](../../../../data/events/hidden_events.asm#L336) · [Rotina](../../../../engine/events/hidden_events/oaks_lab_posters.asm#L9).
- Ação — A resposta muda conforme a quantidade de espécies possuídas.
- *“The SAVE option is on the MENU screen.”* · [Texto](../../../../data/text/text_2.asm#L306)
- *“All Pokémon types have strong and weak points against others.”* · [Texto](../../../../data/text/text_2.asm#L312)

#### Terminal de mensagens

- Posição — (0, 1), (1, 1).
- [Declaração](../../../../data/events/hidden_events.asm#L337) · [Rotina](../../../../engine/events/hidden_events/oaks_lab_email.asm#L1).
- *“There's an e-mail message here!<br>...<br>Calling all Pokémon trainers!<br>The elite trainers of Pokémon LEAGUE are ready to take on all comers!<br>Bring your best Pokémon and see how you rate as a trainer!<br>Pokémon LEAGUE HQ INDIGO PLATEAU<br>PS: PROF.OAK, please visit us! ...”* · [Texto](../../../../data/text/text_2.asm#L453)

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Confiança e curiosidade.
**Eventos de referência** — Yellow: Oak impede a saída sem parceiro e entrega Pikachu. Hack: início da rivalidade.
**Referências narrativas** — [01-pallet](../acts/01-pallet.md).
**Conhecimento local** — Moradores conhecem o trabalho de Oak e os hábitos locais.
**Continuidade** — A Route 1 põe a confiança em prática; Lavender mostrará o valor de um vínculo perdido.

- [Garota](../../../../data/maps/objects/PalletTown.asm#L22) · Interação existente · [Texto](../../../../text/PalletTown.asm#L32) · [Rotina](../../../../scripts/PalletTown.asm#L279). “Quando meu Pokémon fica perto de mim por vontade própria, sei que está confortável.”

- [Pescador](../../../../data/maps/objects/PalletTown.asm#L23) · Interação existente · [Texto](../../../../text/PalletTown.asm#L41) · [Rotina](../../../../scripts/PalletTown.asm#L283). “Oak anda anotando como os Pokémon reagem às pessoas. Ele diz que cada um aprende de um jeito.”

**Exibição** — Usar a interação existente. Se a fala mencionar um acontecimento ainda não ocorrido, manter uma versão neutra até sua conclusão; confirmar a flag disponível antes de implementar a variante.

### Expansão de diálogos

Propostas adicionais para objetos existentes. Preservar as ações, condições e informações funcionais da rotina original. O trecho proposto substitui a fala de ambientação ou pode ser inserido no ponto indicado após a preservação das mensagens obrigatórias.

- [Garota](../../../../data/maps/objects/OaksLab.asm#L28) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/OaksLab.asm#L151) · [Rotina](../../../../scripts/OaksLab.asm#L925). “Oak conhece os Pokémon daqui há muito tempo. Ele pergunta como eles se comportam quando ninguém está dando ordens.”
  - Original catalogado — `PROF.OAK is the authority on Pokémon! Many Pokémon trainers hold him in high regard!`.
  - Exibição — Interação existente em OaksLab. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cientista](../../../../data/maps/objects/OaksLab.asm#L29) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/OaksLab.asm#L400) · [Rotina](../../../../scripts/OaksLab.asm#L1136). “Anoto onde cada espécie aparece. Um registro de campo ajuda a comparar o que vemos em dias diferentes.”
  - Original catalogado — `I study Pokémon as PROF.OAK's AIDE.`.
  - Exibição — Interação existente em OaksLab. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Cientista](../../../../data/maps/objects/OaksLab.asm#L30) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/OaksLab.asm#L400) · [Rotina](../../../../scripts/OaksLab.asm#L1136). “Meu colega observa os Pokémon em outras rotas. Eu reúno os relatos e confiro as diferenças.”
  - Original catalogado — `I study Pokémon as PROF.OAK's AIDE.`.
  - Exibição — Interação existente em OaksLab. Manter as condições originais; conferir o ponto de inserção na rotina.
