# Route 5

<a id="route-5"></a>
## Route 5

Mapa — [Objetos e entradas](../../../../../data/maps/objects/Route5.asm). · [Cabeçalho](../../../../../data/maps/headers/Route5.asm) · [Script do mapa](../../../../../scripts/Route5.asm)

### Acessos

- Norte — [Cerulean City](../cerulean-city.md#cerulean-city).
- Sul — [Saffron City](../saffron-city.md#saffron-city).
- (10, 29) → [Route 5 Gate](route-05.md#route-5-gate) · entrada 3.
- (9, 29) → [Route 5 Gate](route-05.md#route-5-gate) · entrada 3.
- (10, 33) → [Route 5 Gate](route-05.md#route-5-gate) · entrada 1.
- (17, 27) → [Underground Path Route 5](../underground-path/route-5-to-6.md#underground-path-route-5) · entrada 1.
- (10, 21) → [Daycare](route-05.md#daycare) · entrada 1.

### Placas e cenário

<a id="route-5-route5undergroundpathsigntext"></a>
#### [Placa — Path](../../../../../data/maps/objects/Route5.asm#L12)

- Posição — (17, 29).
- Diálogo — *“UNDERGROUND PATH CERULEAN CITY - VERMILION CITY”* · [Texto](../../../../../text/Route5.asm#L1)
- Rotina — [Interação](../../../../../scripts/Route5.asm#L8).

### Encontros selvagens

#### Andando
Taxa de encontro — 15/256 por verificação.
[Tabela](../../../../../data/wild/maps/Route5.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Pidgey | 15–17 | 79/256 (30,86%) |
| Rattata | 14, 16 | 62/256 (24,22%) |
| Abra | 7 | 39/256 (15,23%) |
| Jigglypuff | 3 | 25/256 (9,77%) |
| Meowth | 14 | 25/256 (9,77%) |
| Pidgeotto | 17 | 13/256 (5,08%) |
| Eevee | 15 | 13/256 (5,08%) |

<a id="route-5-gate"></a>
## Route 5 Gate

Mapa — [Objetos e entradas](../../../../../data/maps/objects/Route5Gate.asm). · [Cabeçalho](../../../../../data/maps/headers/Route5Gate.asm) · [Script do mapa](../../../../../scripts/Route5Gate.asm)

### Acessos

- (3, 5) → mapa de origem · entrada 3.
- (4, 5) → mapa de origem · entrada 3.
- (3, 0) → mapa de origem · entrada 2.
- (4, 0) → mapa de origem · entrada 1.

### NPCs e objetos

<a id="route-5-gate-saffrongateguardtext"></a>
<a id="route-5-gate-saffrongateguardgeeimthirstytext"></a>
<a id="route-5-gate-saffrongateguardgivedrinktext"></a>
<a id="route-5-gate-saffrongateguardthanksforthedrinktext"></a>
#### [Guarda](../../../../../data/maps/objects/Route5Gate.asm#L2)

- Sprite — [Guarda](../../../../../data/maps/objects/Route5Gate.asm#L16).
- Posição — (1, 3).
- Diálogo — *“I'm on guard duty. Gee, I'm thirsty, though! Oh, wait there, the road's closed.”* · [Texto](../../../../../text/SaffronGates.asm#L1)
- Diálogo — *“Whoa, boy! I'm parched! ... Huh? I can have this drink? Gee, thanks!”* · [Texto](../../../../../text/SaffronGates.asm#L10)
- Diálogo — *“... Glug, glug... ... Gulp... If you want to go to SAFFRON CITY... ... You can go on through. I'll share this with the other guards!”* · [Texto](../../../../../text/SaffronGates.asm#L19)
- Diálogo — *“Hi, thanks for the cool drinks!”* · [Texto](../../../../../text/SaffronGates.asm#L35)
- Rotina — [Interação](../../../../../scripts/Route5Gate.asm#L70).

<a id="daycare"></a>
## Daycare

Mapa — [Objetos e entradas](../../../../../data/maps/objects/Daycare.asm). · [Cabeçalho](../../../../../data/maps/headers/Daycare.asm) · [Script do mapa](../../../../../scripts/Daycare.asm)

### Acessos

- (2, 7) → mapa de origem · entrada 5.
- (3, 7) → mapa de origem · entrada 5.

### NPCs e objetos

<a id="daycare-daycaregentlemantext"></a>
#### [Cavalheiro](../../../../../data/maps/objects/Daycare.asm#L2)

- Sprite — [Cavalheiro](../../../../../data/maps/objects/Daycare.asm#L14).
- Posição — (2, 3).
- Diálogo — *“I run a DAYCARE. Would you like me to raise one of your Pokémon?”* · [Texto](../../../../../text/Daycare.asm#L1)
- Diálogo — *“Which Pokémon should I raise?”* · [Texto](../../../../../text/Daycare.asm#L8)
- Após o evento — *“Fine, I'll look after [wNameBuffer] for a while.”* · [Texto](../../../../../text/Daycare.asm#L13)
- Diálogo — *“Come see me in a while.”* · [Texto](../../../../../text/Daycare.asm#L21)
- Diálogo — *“Your [wNameBuffer] has grown a lot! By level, it's grown by [wDayCareNumLevelsGrown, 1, 3] ! Aren't I great?”* · [Texto](../../../../../text/Daycare.asm#L26)
- Diálogo — *“You owe me ¥ [wDayCareTotalCost, 2 | LEADING_ZEROES | LEFT_ALIGN] for the return of this Pokémon.”* · [Texto](../../../../../text/Daycare.asm#L40)
- Ao receber — *“&lt;PLAYER&gt; got [wDayCareMonName] back!”* · [Texto](../../../../../text/Daycare.asm#L48)
- Diálogo — *“Back already? Your [wNameBuffer] needs some more time with me.”* · [Texto](../../../../../text/Daycare.asm#L55)
- Diálogo — *“All right then,”* · [Texto](../../../../../text/Daycare.asm#L64)
- Diálogo — *“Come again.”* · [Texto](../../../../../text/Daycare.asm#L69)
- Sem espaço na mochila — *“You have no room for this Pokémon!”* · [Texto](../../../../../text/Daycare.asm#L73)
- Diálogo — *“You only have one Pokémon with you.”* · [Texto](../../../../../text/Daycare.asm#L78)
- Diálogo — *“I can't accept a Pokémon that knows an HM move.”* · [Texto](../../../../../text/Daycare.asm#L83)
- Diálogo — *“Thank you! Here's your Pokémon!”* · [Texto](../../../../../text/Daycare.asm#L89)
- Diálogo — *“Hey, you don't have enough ¥!”* · [Texto](../../../../../text/Daycare.asm#L94)
- Rotina — [Interação](../../../../../scripts/Daycare.asm#L8).

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Desvio urbano.
**Eventos de referência** — Yellow: portão de Saffron fechado e passagem subterrânea. Hack: ocupação de Saffron.
**Conhecimento local** — Guardas e viajantes conhecem o bloqueio, sem saber sua causa secreta.
**Continuidade** — A passagem leva à Route 6 enquanto o acesso a Saffron está fechado.

- [Guarda](../../../../../data/maps/objects/Route5Gate.asm#L16) · Interação existente · [Texto](../../../../../text/SaffronGates.asm#L1) · [Rotina](../../../../../scripts/Route5Gate.asm#L70). “O portão de Saffron está fechado. Use a passagem subterrânea para chegar à Route 6.”

- Complemento da fala anterior — “Todo mundo que ia trabalhar em Saffron está dando a volta por baixo.”

**Exibição** — Usar a interação existente. Se a fala mencionar um acontecimento ainda não ocorrido, manter uma versão neutra até sua conclusão; confirmar a flag disponível antes de implementar a variante.
