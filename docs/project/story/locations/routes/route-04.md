# Route 4

<a id="route-4"></a>
## Route 4

Mapa — [Objetos e entradas](../../../../../data/maps/objects/Route4.asm). · [Cabeçalho](../../../../../data/maps/headers/Route4.asm) · [Script do mapa](../../../../../scripts/Route4.asm)

### Acessos

- Sul — [Route 3](route-03.md#route-3).
- Leste — [Cerulean City](../cerulean-city.md#cerulean-city).
- (11, 5) → [Mt Moon Pokecenter](route-04.md#mt-moon-pokecenter) · entrada 1.
- (18, 5) → [Mt Moon 1F](../mt-moon.md#mt-moon-1f) · entrada 1.
- (24, 5) → [Mt Moon B1F](../mt-moon.md#mt-moon-b1f) · entrada 8.

### NPCs e objetos

<a id="route-4-route4cooltrainerf1text"></a>
#### [Treinadora](../../../../../data/maps/objects/Route4.asm#L2)

- Sprite — [Treinadora](../../../../../data/maps/objects/Route4.asm#L20).
- Posição — (9, 8).
- Movimento — Livre.
- Diálogo — *“Ouch! I tripped over a rocky Pokémon, GEODUDE!”* · [Texto](../../../../../text/Route4.asm#L1)
- Rotina — [Interação](../../../../../scripts/Route4.asm#L31).

<a id="route-4-route4cooltrainerf2text"></a>
<a id="route-4-route4cooltrainerf2battletext"></a>
<a id="route-4-route4cooltrainerf2endbattletext"></a>
<a id="route-4-route4cooltrainerf2afterbattletext"></a>
#### [Treinadora](../../../../../data/maps/objects/Route4.asm#L3)

- Sprite — [Treinadora](../../../../../data/maps/objects/Route4.asm#L21).
- Posição — (63, 3).
- Equipe — Paras niv. 31, Paras niv. 31, Parasect niv. 31. [Dados de treinadores](../../../../../data/trainers/parties.asm).
- Antes da batalha — *“I came to get my mushroom Pokémon!”* · [Texto](../../../../../text/Route4.asm#L7)
- Ao terminar a batalha — *“Oh! My cute mushroom Pokémon!”* · [Texto](../../../../../text/Route4.asm#L12)
- Após a batalha — *“There might not be any more mushrooms here. I think I got them all.”* · [Texto](../../../../../text/Route4.asm#L17)
- Rotina — [Interação](../../../../../scripts/Route4.asm#L35).

#### [Item no chão](../../../../../data/maps/objects/Route4.asm#L4)

- Sprite — [Poké Ball](../../../../../data/maps/objects/Route4.asm#L22).
- Posição — (57, 3).
- Estado inicial — visível em [objetos alternáveis](../../../../../data/maps/toggleable_objects.asm).
- Item — TM Whirlwind.
- Interação — [PickUpItemText](../shared-interactions.md#compartilhada-pickupitemtext)..

### Placas e cenário

#### [Placa — Pokecenter](../../../../../data/maps/objects/Route4.asm#L15)

- Posição — (12, 5).
- Interação — [PokeCenterSignText](../shared-interactions.md#compartilhada-pokecentersigntext).

<a id="route-4-route4mtmoonsigntext"></a>
#### [Placa — Moon](../../../../../data/maps/objects/Route4.asm#L16)

- Posição — (17, 7).
- Diálogo — *“MT.MOON Tunnel Entrance”* · [Texto](../../../../../text/Route4.asm#L26)
- Rotina — [Interação](../../../../../scripts/Route4.asm#L53).

<a id="route-4-route4signtext"></a>
#### [Placa](../../../../../data/maps/objects/Route4.asm#L17)

- Posição — (27, 7).
- Diálogo — *“ROUTE 4 MT.MOON - CERULEAN CITY”* · [Texto](../../../../../text/Route4.asm#L31)
- Rotina — [Interação](../../../../../scripts/Route4.asm#L57).


### Interações ocultas e cenário

#### Item oculto — Great Ball

- Posição — (40, 3).
- [Declaração](../../../../../data/events/hidden_events.asm#L272).
- Ação — Pode ser recolhido ao interagir com o cenário.

### Encontros selvagens

#### Andando
Taxa de encontro — 20/256 por verificação.
[Tabela](../../../../../data/wild/maps/Route4.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Spearow | 8–12 | 141/256 (55,08%) |
| Mankey | 9 | 39/256 (15,23%) |
| Sandshrew | 8, 10 | 38/256 (14,84%) |
| Rattata | 10, 12 | 38/256 (14,84%) |

#### Super Rod
Distribuição após a fisgada.
[Tabela](../../../../../data/wild/super_rod.asm) · [Seleção](../../../../../engine/items/super_rod.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Goldeen | 20, 25, 30 | 229/256 (89,45%) |
| Seaking | 30 | 27/256 (10,55%) |

<a id="mt-moon-pokecenter"></a>
## Mt Moon Pokecenter

Mapa — [Objetos e entradas](../../../../../data/maps/objects/MtMoonPokecenter.asm). · [Cabeçalho](../../../../../data/maps/headers/MtMoonPokecenter.asm) · [Script do mapa](../../../../../scripts/MtMoonPokecenter.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 1.
- (4, 7) → mapa de origem · entrada 1.

### NPCs e objetos

<a id="mt-moon-pokecenter-mtmoonpokecenternursetext"></a>
#### [Enfermeira](../../../../../data/maps/objects/MtMoonPokecenter.asm#L2)

- Sprite — [Enfermeira](../../../../../data/maps/objects/MtMoonPokecenter.asm#L20).
- Posição — (3, 1).
- Rotina — [Interação](../../../../../scripts/MtMoonPokecenter.asm#L15).

<a id="mt-moon-pokecenter-mtmoonpokecenteryoungstertext"></a>
#### [Jovem treinador](../../../../../data/maps/objects/MtMoonPokecenter.asm#L3)

- Sprite — [Jovem treinador](../../../../../data/maps/objects/MtMoonPokecenter.asm#L21).
- Posição — (4, 3).
- Diálogo — *“I've 6 Poké Balls set in my belt. At most, you can carry 6 Pokémon.”* · [Texto](../../../../../text/MtMoonPokecenter.asm#L1)
- Rotina — [Interação](../../../../../scripts/MtMoonPokecenter.asm#L18).

<a id="mt-moon-pokecenter-mtmoonpokecentergentlemantext"></a>
#### [Cavalheiro](../../../../../data/maps/objects/MtMoonPokecenter.asm#L4)

- Sprite — [Cavalheiro](../../../../../data/maps/objects/MtMoonPokecenter.asm#L22).
- Posição — (7, 3).
- Diálogo — *“TEAM ROCKET attacks CERULEAN citizens... TEAM ROCKET is always in the news!”* · [Texto](../../../../../text/MtMoonPokecenter.asm#L9)
- Rotina — [Interação](../../../../../scripts/MtMoonPokecenter.asm#L22).

<a id="mt-moon-pokecenter-mtmoonpokecentermagikarpsalesmantext"></a>
#### [Homem de meia-idade](../../../../../data/maps/objects/MtMoonPokecenter.asm#L5)

- Sprite — [Homem de meia-idade](../../../../../data/maps/objects/MtMoonPokecenter.asm#L23).
- Posição — (10, 6).
- Movimento — Horizontal.
- Ao receber — *“MAN: Hello, there! Have I got a deal just for you! I'll let you have a swell MAGIKARP for just ¥500! What do you say?”* · [Texto](../../../../../text/MtMoonPokecenter.asm#L23)
- Diálogo — *“No? I'm only doing this as a favor to you!”* · [Texto](../../../../../text/MtMoonPokecenter.asm#L34)
- Diálogo — *“You'll need more money than that!”* · [Texto](../../../../../text/MtMoonPokecenter.asm#L40)
- Diálogo — *“MAN: Well, I don't give refunds!”* · [Texto](../../../../../text/MtMoonPokecenter.asm#L45)
- Rotina — [Interação](../../../../../scripts/MtMoonPokecenter.asm#L26).

<a id="mt-moon-pokecenter-mtmoonpokecenterclipboardtext"></a>
#### [Clipboard](../../../../../data/maps/objects/MtMoonPokecenter.asm#L6)

- Sprite — [Clipboard](../../../../../data/maps/objects/MtMoonPokecenter.asm#L24).
- Posição — (7, 2).
- Rotina — [Interação](../../../../../scripts/MtMoonPokecenter.asm#L31).

<a id="mt-moon-pokecenter-mtmoonpokecenterlinkreceptionisttext"></a>
#### [Recepcionista de conexão](../../../../../data/maps/objects/MtMoonPokecenter.asm#L7)

- Sprite — [Recepcionista de conexão](../../../../../data/maps/objects/MtMoonPokecenter.asm#L25).
- Posição — (11, 2).
- Rotina — [Interação](../../../../../scripts/MtMoonPokecenter.asm#L35).

<a id="mt-moon-pokecenter-mtmoonpokecenterchanseytext"></a>
#### [Chansey](../../../../../data/maps/objects/MtMoonPokecenter.asm#L8)

- Sprite — [Chansey](../../../../../data/maps/objects/MtMoonPokecenter.asm#L26).
- Posição — (4, 1).
- Rotina — [Interação](../../../../../scripts/MtMoonPokecenter.asm#L38).

### Interações ocultas e cenário

#### Pessoa no banco

- Posição — (0, 4).
- [Declaração](../../../../../data/events/hidden_events.asm#L276) · [Rotina](../../../../../engine/events/hidden_events/bench_guys.asm#L1).
- Ação — Fala ao interagir pelo lado indicado.
- *“If you have too many Pokémon, you should store them via PC!”* · [Texto](../../../../../data/text/text_2.asm#L201)

#### Computador do Centro Pokémon

- Posição — (13, 3).
- [Declaração](../../../../../data/events/hidden_events.asm#L277) · [Rotina](../../../../../engine/events/hidden_events/pokecenter_pc.asm#L1).
- Ação — Abre o menu do computador.

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Vestígios de expedição.
**Eventos de referência** — Yellow: saída de Mt. Moon e acesso a Cerulean. Hack: Rocket busca material ancestral.
**Conhecimento local** — Viajantes veem pedras e carregamentos sem conhecer o destino final.
**Continuidade** — A disputa em Mt. Moon precede os relatos de roubo em Cerulean.

- [Treinadora](../../../../../data/maps/objects/Route4.asm#L20) · Interação existente · [Texto](../../../../../text/Route4.asm#L1) · [Rotina](../../../../../scripts/Route4.asm#L31). “Vi gente saindo da montanha com sacos de pedras. Pareciam pesados demais para uma lembrança.”

- [Treinadora](../../../../../data/maps/objects/Route4.asm#L21) · Após a batalha, preservando desafio e recompensa · [Texto](../../../../../text/Route4.asm#L7) · [Rotina](../../../../../scripts/Route4.asm#L35). “Saí pela encosta errada e precisei saltar os degraus. Agora marco o caminho antes de entrar.”

**Exibição** — Usar a interação existente. Se a fala mencionar um acontecimento ainda não ocorrido, manter uma versão neutra até sua conclusão; confirmar a flag disponível antes de implementar a variante.

### Expansão de diálogos

Propostas adicionais para objetos existentes. Preservar as ações, condições e informações funcionais da rotina original. O trecho proposto substitui a fala de ambientação ou pode ser inserido no ponto indicado após a preservação das mensagens obrigatórias.

- [Jovem treinador](../../../../../data/maps/objects/MtMoonPokecenter.asm#L21) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../../text/MtMoonPokecenter.asm#L1) · [Rotina](../../../../../scripts/MtMoonPokecenter.asm#L18). “Na estrada, conto seis espaços no cinto. Se todos estiverem ocupados, preciso pensar antes de capturar outro.”
  - Original catalogado — `I've 6 Poké Balls set in my belt. At most, you can carry 6 Pokémon.`.
  - Exibição — Interação existente em MtMoonPokecenter. Manter as condições originais; conferir o ponto de inserção na rotina.
