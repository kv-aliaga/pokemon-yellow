# Route 18

<a id="route-18"></a>
## Route 18

Mapa — [Objetos e entradas](../../../../../data/maps/objects/Route18.asm). · [Cabeçalho](../../../../../data/maps/headers/Route18.asm) · [Script do mapa](../../../../../scripts/Route18.asm)

### Acessos

- Norte — [Route 17](route-17.md#route-17).
- Leste — [Fuchsia City](../fuchsia-city.md#fuchsia-city).
- (33, 8) → [Route 18 Gate 1F](route-18.md#route-18-gate-1f) · entrada 1.
- (33, 9) → [Route 18 Gate 1F](route-18.md#route-18-gate-1f) · entrada 1.
- (40, 8) → [Route 18 Gate 1F](route-18.md#route-18-gate-1f) · entrada 3.
- (40, 9) → [Route 18 Gate 1F](route-18.md#route-18-gate-1f) · entrada 3.

### NPCs e objetos

<a id="route-18-route18cooltrainerm1text"></a>
<a id="route-18-route18cooltrainerm1battletext"></a>
<a id="route-18-route18cooltrainerm1endbattletext"></a>
<a id="route-18-route18cooltrainerm1afterbattletext"></a>
#### [Treinador (masculino)](../../../../../data/maps/objects/Route18.asm#L2)

- Sprite — [Treinador (masculino)](../../../../../data/maps/objects/Route18.asm#L20).
- Posição — (36, 11).
- Equipe — Spearow niv. 29, Fearow niv. 29. [Dados de treinadores](../../../../../data/trainers/parties.asm).
- Antes da batalha — *“I always check every grassy area for new Pokémon.”* · [Texto](../../../../../text/Route18.asm#L1)
- Ao terminar a batalha — *“Tch!”* · [Texto](../../../../../text/Route18.asm#L7)
- Após a batalha — *“I wish I had a BIKE!”* · [Texto](../../../../../text/Route18.asm#L11)
- Rotina — [Interação](../../../../../scripts/Route18.asm#L34).

<a id="route-18-route18cooltrainerm2text"></a>
<a id="route-18-route18cooltrainerm2battletext"></a>
<a id="route-18-route18cooltrainerm2endbattletext"></a>
<a id="route-18-route18cooltrainerm2afterbattletext"></a>
#### [Treinador (masculino)](../../../../../data/maps/objects/Route18.asm#L3)

- Sprite — [Treinador (masculino)](../../../../../data/maps/objects/Route18.asm#L21).
- Posição — (40, 15).
- Equipe — Dodrio niv. 34. [Dados de treinadores](../../../../../data/trainers/parties.asm).
- Antes da batalha — *“Kurukkoo! How do you like my bird call?”* · [Texto](../../../../../text/Route18.asm#L16)
- Ao terminar a batalha — *“I had to bug you!”* · [Texto](../../../../../text/Route18.asm#L22)
- Após a batalha — *“I also collect sea Pokémon on weekends!”* · [Texto](../../../../../text/Route18.asm#L27)
- Rotina — [Interação](../../../../../scripts/Route18.asm#L52).

<a id="route-18-route18cooltrainerm3text"></a>
<a id="route-18-route18cooltrainerm3battletext"></a>
<a id="route-18-route18cooltrainerm3endbattletext"></a>
<a id="route-18-route18cooltrainerm3afterbattletext"></a>
#### [Treinador (masculino)](../../../../../data/maps/objects/Route18.asm#L4)

- Sprite — [Treinador (masculino)](../../../../../data/maps/objects/Route18.asm#L22).
- Posição — (42, 13).
- Equipe — Spearow niv. 26, Spearow niv. 26, Fearow niv. 26, Spearow niv. 26. [Dados de treinadores](../../../../../data/trainers/parties.asm).
- Antes da batalha — *“This is my turf! Get out of here!”* · [Texto](../../../../../text/Route18.asm#L33)
- Ao terminar a batalha — *“Darn!”* · [Texto](../../../../../text/Route18.asm#L38)
- Após a batalha — *“This is my fave Pokémon hunting area!”* · [Texto](../../../../../text/Route18.asm#L42)
- Rotina — [Interação](../../../../../scripts/Route18.asm#L70).

### Placas e cenário

<a id="route-18-route18signtext"></a>
#### [Placa](../../../../../data/maps/objects/Route18.asm#L16)

- Posição — (43, 7).
- Diálogo — *“ROUTE 18 CELADON CITY - FUCHSIA CITY”* · [Texto](../../../../../text/Route18.asm#L48)
- Rotina — [Interação](../../../../../scripts/Route18.asm#L88).

<a id="route-18-route18cyclingroadsigntext"></a>
#### [Placa — Road](../../../../../data/maps/objects/Route18.asm#L17)

- Posição — (33, 5).
- Diálogo — *“CYCLING ROAD No pedestrians permitted!”* · [Texto](../../../../../text/Route18.asm#L54)
- Rotina — [Interação](../../../../../scripts/Route18.asm#L92).

### Encontros selvagens

#### Andando
Taxa de encontro — 25/256 por verificação.
[Tabela](../../../../../data/wild/maps/Route18.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Spearow | 22–23 | 64/256 (25,00%) |
| Doduo | 22, 24, 26 | 101/256 (39,45%) |
| Rattata | 23–24 | 64/256 (25,00%) |
| Fearow | 24 | 13/256 (5,08%) |
| Raticate | 25–26 | 14/256 (5,47%) |

#### Super Rod
Distribuição após a fisgada.
[Tabela](../../../../../data/wild/super_rod.asm) · [Seleção](../../../../../engine/items/super_rod.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Tentacool | 15 | 102/256 (39,84%) |
| Shellder | 20, 30, 40 | 154/256 (60,16%) |

<a id="route-18-gate-1f"></a>
## Route 18 Gate 1F

Mapa — [Objetos e entradas](../../../../../data/maps/objects/Route18Gate1F.asm). · [Cabeçalho](../../../../../data/maps/headers/Route18Gate1F.asm) · [Script do mapa](../../../../../scripts/Route18Gate1F.asm)

### Acessos

- (0, 4) → mapa de origem · entrada 1.
- (0, 5) → mapa de origem · entrada 2.
- (7, 4) → mapa de origem · entrada 3.
- (7, 5) → mapa de origem · entrada 4.
- (6, 8) → [Route 18 Gate 2F](route-18.md#route-18-gate-2f) · entrada 1.

### NPCs e objetos

<a id="route-18-gate-1f-route18gate1fguardtext"></a>
<a id="route-18-gate-1f-route18gate1fguardexcusemetext"></a>
#### [Guarda](../../../../../data/maps/objects/Route18Gate1F.asm#L2)

- Sprite — [Guarda](../../../../../data/maps/objects/Route18Gate1F.asm#L17).
- Posição — (4, 1).
- Diálogo — *“You need a BICYCLE for CYCLING ROAD!”* · [Texto](../../../../../text/Route18Gate1F.asm#L1)
- Diálogo — *“CYCLING ROAD is all uphill from here.”* · [Texto](../../../../../text/Route18Gate1F.asm#L6)
- Diálogo — *“Excuse me!”* · [Texto](../../../../../text/Route18Gate1F.asm#L12)
- Rotina — [Interação](../../../../../scripts/Route18Gate1F.asm#L91).

<a id="route-18-gate-2f"></a>
## Route 18 Gate 2F

Mapa — [Objetos e entradas](../../../../../data/maps/objects/Route18Gate2F.asm). · [Cabeçalho](../../../../../data/maps/headers/Route18Gate2F.asm) · [Script do mapa](../../../../../scripts/Route18Gate2F.asm)

### Acessos

- (7, 7) → [Route 18 Gate 1F](route-18.md#route-18-gate-1f) · entrada 5.

### NPCs e objetos

<a id="route-18-gate-2f-route18gate2fcooktext"></a>
#### [Cozinheiro](../../../../../data/maps/objects/Route18Gate2F.asm#L2)

- Sprite — [Cozinheiro](../../../../../data/maps/objects/Route18Gate2F.asm#L15).
- Posição — (4, 2).
- Movimento — Horizontal.
- Recebe do jogador **TANGELA** e entrega **PARASECT** (apelido SPIKE). [Diálogos](../shared-interactions.md#servico-trocas) · [Dados](../../../../../data/events/trades.asm).
- Rotina — [Interação](../../../../../scripts/Route18Gate2F.asm#L10).

### Placas e cenário

<a id="route-18-gate-2f-route18gate2fleftbinocularstext"></a>
#### [Binoculars](../../../../../data/maps/objects/Route18Gate2F.asm#L11)

- Posição — (1, 2).
- Diálogo — *“Looked into the binoculars. PALLET TOWN is in the west!”* · [Texto](../../../../../text/Route18Gate2F.asm#L1)
- Rotina — [Interação](../../../../../scripts/Route18Gate2F.asm#L17).

<a id="route-18-gate-2f-route18gate2frightbinocularstext"></a>
#### [Binoculars](../../../../../data/maps/objects/Route18Gate2F.asm#L12)

- Posição — (6, 2).
- Diálogo — *“Looked into the binoculars. There are people swimming!”* · [Texto](../../../../../text/Route18Gate2F.asm#L9)
- Rotina — [Interação](../../../../../scripts/Route18Gate2F.asm#L26).

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Fim da descida.
**Eventos de referência** — Yellow: saída da Cycling Road para Fuchsia. Hack: sem cena própria definida.
**Conhecimento local** — Viajantes conhecem a travessia.
**Continuidade** — Fuchsia recebe quem desce de Celadon.

- [Treinador (masculino)](../../../../../data/maps/objects/Route18.asm#L20) · Após a batalha, preservando desafio e recompensa · [Texto](../../../../../text/Route18.asm#L1) · [Rotina](../../../../../scripts/Route18.asm#L34). “A descida termina logo ali. Confira a equipe antes de entrar em Fuchsia.”

- [Treinador (masculino)](../../../../../data/maps/objects/Route18.asm#L21) · Após a batalha, preservando desafio e recompensa · [Texto](../../../../../text/Route18.asm#L16) · [Rotina](../../../../../scripts/Route18.asm#L52). “Fiz a viagem depressa demais e quase não vi os Pokémon à beira da estrada.”

**Exibição** — Usar a interação existente. Se a fala mencionar um acontecimento ainda não ocorrido, manter uma versão neutra até sua conclusão; confirmar a flag disponível antes de implementar a variante.

### Expansão de diálogos

Propostas adicionais para objetos existentes. Preservar as ações, condições e informações funcionais da rotina original. O trecho proposto substitui a fala de ambientação ou pode ser inserido no ponto indicado após a preservação das mensagens obrigatórias.

- [Treinador (masculino)](../../../../../data/maps/objects/Route18.asm#L22) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../../text/Route18.asm#L42) · [Rotina](../../../../../scripts/Route18.asm#L70). “Já me chamaram de dono da estrada. A descida termina aqui; para entrar em Fuchsia, siga em frente.”
  - Original catalogado — `This is my fave Pokémon hunting area!`.
  - Exibição — Interação existente em Route18. Manter as condições originais; conferir o ponto de inserção na rotina.
