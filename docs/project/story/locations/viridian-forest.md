# Viridian Forest

## Descrição

Área de floresta entre as regiões de Viridian e Pewter.

<a id="viridian-forest-north-gate"></a>
## Viridian Forest North Gate

Mapa — [Objetos e entradas](../../../../data/maps/objects/ViridianForestNorthGate.asm). · [Cabeçalho](../../../../data/maps/headers/ViridianForestNorthGate.asm) · [Script do mapa](../../../../scripts/ViridianForestNorthGate.asm)

### Acessos

- (4, 0) → mapa de origem · entrada 2.
- (5, 0) → mapa de origem · entrada 2.
- (4, 7) → [Viridian Forest](viridian-forest.md#viridian-forest) · entrada 1.
- (5, 7) → [Viridian Forest](viridian-forest.md#viridian-forest) · entrada 1.

### NPCs e objetos

<a id="viridian-forest-north-gate-viridianforestnorthgatesupernerdtext"></a>
#### [Super Nerd](../../../../data/maps/objects/ViridianForestNorthGate.asm#L2)

- Sprite — [Super Nerd](../../../../data/maps/objects/ViridianForestNorthGate.asm#L17).
- Posição — (3, 2).
- Diálogo — *“Many Pokémon live only in forests and caves. You need to look everywhere to get different kinds!”* · [Texto](../../../../text/ViridianForestNorthGate.asm#L1)
- Rotina — [Interação](../../../../scripts/ViridianForestNorthGate.asm#L9).

<a id="viridian-forest-north-gate-viridianforestnorthgategrampstext"></a>
#### [Senhor idoso](../../../../data/maps/objects/ViridianForestNorthGate.asm#L3)

- Sprite — [Senhor idoso](../../../../data/maps/objects/ViridianForestNorthGate.asm#L18).
- Posição — (2, 5).
- Diálogo — *“Have you noticed the bushes on the roadside? They can be cut down by a special Pokémon move.”* · [Texto](../../../../text/ViridianForestNorthGate.asm#L11)
- Rotina — [Interação](../../../../scripts/ViridianForestNorthGate.asm#L13).

<a id="viridian-forest-south-gate"></a>
## Viridian Forest South Gate

Mapa — [Objetos e entradas](../../../../data/maps/objects/ViridianForestSouthGate.asm). · [Cabeçalho](../../../../data/maps/headers/ViridianForestSouthGate.asm) · [Script do mapa](../../../../scripts/ViridianForestSouthGate.asm)

### Acessos

- (4, 0) → [Viridian Forest](viridian-forest.md#viridian-forest) · entrada 4.
- (5, 0) → [Viridian Forest](viridian-forest.md#viridian-forest) · entrada 4.
- (4, 7) → mapa de origem · entrada 6.
- (5, 7) → mapa de origem · entrada 6.

### NPCs e objetos

<a id="viridian-forest-south-gate-viridianforestsouthgategirltext"></a>
#### [Garota](../../../../data/maps/objects/ViridianForestSouthGate.asm#L2)

- Sprite — [Garota](../../../../data/maps/objects/ViridianForestSouthGate.asm#L17).
- Posição — (8, 4).
- Diálogo — *“Are you going to VIRIDIAN FOREST? Be careful, it's a natural maze!”* · [Texto](../../../../text/ViridianForestSouthGate.asm#L1)
- Rotina — [Interação](../../../../scripts/ViridianForestSouthGate.asm#L10).

<a id="viridian-forest-south-gate-viridianforestsouthgatelittlegirltext"></a>
#### [Menina](../../../../data/maps/objects/ViridianForestSouthGate.asm#L3)

- Sprite — [Menina](../../../../data/maps/objects/ViridianForestSouthGate.asm#L18).
- Posição — (2, 4).
- Movimento — Vertical.
- Diálogo — *“You have to roam far to get new kinds of Pokémon. Look for other types outside of VIRIDIAN FOREST.”* · [Texto](../../../../text/ViridianForestSouthGate.asm#L8)
- Rotina — [Interação](../../../../scripts/ViridianForestSouthGate.asm#L14).

<a id="viridian-forest"></a>
## Viridian Forest

Mapa — [Objetos e entradas](../../../../data/maps/objects/ViridianForest.asm). · [Cabeçalho](../../../../data/maps/headers/ViridianForest.asm) · [Script do mapa](../../../../scripts/ViridianForest.asm)

### Acessos

- (1, 0) → [Viridian Forest North Gate](viridian-forest.md#viridian-forest-north-gate) · entrada 3.
- (2, 0) → [Viridian Forest North Gate](viridian-forest.md#viridian-forest-north-gate) · entrada 3.
- (15, 47) → [Viridian Forest South Gate](viridian-forest.md#viridian-forest-south-gate) · entrada 2.
- (16, 47) → [Viridian Forest South Gate](viridian-forest.md#viridian-forest-south-gate) · entrada 2.
- (17, 47) → [Viridian Forest South Gate](viridian-forest.md#viridian-forest-south-gate) · entrada 2.
- (18, 47) → [Viridian Forest South Gate](viridian-forest.md#viridian-forest-south-gate) · entrada 2.

### NPCs e objetos

<a id="viridian-forest-viridianforestyoungster1text"></a>
#### [Jovem treinador](../../../../data/maps/objects/ViridianForest.asm#L2)

- Sprite — [Jovem treinador](../../../../data/maps/objects/ViridianForest.asm#L33).
- Posição — (16, 43).
- Diálogo — *“I came here with some friends! They're out for Pokémon fights!”* · [Texto](../../../../text/ViridianForest.asm#L1)
- Rotina — [Interação](../../../../scripts/ViridianForest.asm#L49).

<a id="viridian-forest-viridianforestyoungster2text"></a>
<a id="viridian-forest-viridianforestyoungster2battletext"></a>
<a id="viridian-forest-viridianforestyoungster2endbattletext"></a>
<a id="viridian-forest-viridianforestyoungster2afterbattletext"></a>
#### [Jovem treinador](../../../../data/maps/objects/ViridianForest.asm#L3)

- Sprite — [Jovem treinador](../../../../data/maps/objects/ViridianForest.asm#L34).
- Posição — (30, 33).
- Equipe — Caterpie niv. 7, Caterpie niv. 7. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Hey! You have Pokémon! Come on! Let's battle 'em!”* · [Texto](../../../../text/ViridianForest.asm#L9)
- Ao terminar a batalha — *“No! CATERPIE can't cut it!”* · [Texto](../../../../text/ViridianForest.asm#L15)
- Após a batalha — *“Ssh! You'll scare the bugs away!”* · [Texto](../../../../text/ViridianForest.asm#L21)
- Rotina — [Interação](../../../../scripts/ViridianForest.asm#L53).

<a id="viridian-forest-viridianforestyoungster3text"></a>
<a id="viridian-forest-viridianforestyoungster3battletext"></a>
<a id="viridian-forest-viridianforestyoungster3endbattletext"></a>
<a id="viridian-forest-viridianforestyoungster3afterbattletext"></a>
#### [Jovem treinador](../../../../data/maps/objects/ViridianForest.asm#L4)

- Sprite — [Jovem treinador](../../../../data/maps/objects/ViridianForest.asm#L35).
- Posição — (30, 19).
- Equipe — Metapod niv. 6, Caterpie niv. 6, Metapod niv. 6. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Yo! You can't jam out if you're a Pokémon trainer!”* · [Texto](../../../../text/ViridianForest.asm#L26)
- Ao terminar a batalha — *“Huh? I ran out of Pokémon!”* · [Texto](../../../../text/ViridianForest.asm#L32)
- Após a batalha — *“Darn! I'm going to catch some stronger ones!”* · [Texto](../../../../text/ViridianForest.asm#L38)
- Rotina — [Interação](../../../../scripts/ViridianForest.asm#L58).

<a id="viridian-forest-viridianforestyoungster4text"></a>
<a id="viridian-forest-viridianforestyoungster4battletext"></a>
<a id="viridian-forest-viridianforestyoungster4endbattletext"></a>
<a id="viridian-forest-viridianforestyoungster4afterbattletext"></a>
#### [Jovem treinador](../../../../data/maps/objects/ViridianForest.asm#L5)

- Sprite — [Jovem treinador](../../../../data/maps/objects/ViridianForest.asm#L36).
- Posição — (2, 18).
- Equipe — Caterpie niv. 10. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Hey, wait up! What's the hurry?”* · [Texto](../../../../text/ViridianForest.asm#L44)
- Ao terminar a batalha — *“I give! You're good at this!”* · [Texto](../../../../text/ViridianForest.asm#L49)
- Após a batalha — *“Sometimes, you can find stuff on the ground! I'm looking for the stuff I dropped!”* · [Texto](../../../../text/ViridianForest.asm#L55)
- Rotina — [Interação](../../../../scripts/ViridianForest.asm#L63).

<a id="viridian-forest-viridianforestcooltrainerftext"></a>
<a id="viridian-forest-viridianforestcooltrainerfbattletext"></a>
<a id="viridian-forest-viridianforestcooltrainerfendbattletext"></a>
<a id="viridian-forest-viridianforestcooltrainerfafterbattletext"></a>
#### [Treinadora](../../../../data/maps/objects/ViridianForest.asm#L6)

- Sprite — [Treinadora](../../../../data/maps/objects/ViridianForest.asm#L37).
- Posição — (2, 41).
- Equipe — Nidoran_F niv. 6, Nidoran_M niv. 6. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“Hi, do you have a PIKACHU?”* · [Texto](../../../../text/ViridianForest.asm#L65)
- Ao terminar a batalha — *“Oh no, really?”* · [Texto](../../../../text/ViridianForest.asm#L70)
- Após a batalha — *“I looked forever, but I never found a PIKACHU here!”* · [Texto](../../../../text/ViridianForest.asm#L75)
- Rotina — [Interação](../../../../scripts/ViridianForest.asm#L68).

<a id="viridian-forest-viridianforestyoungster5text"></a>
<a id="viridian-forest-viridianforestyoungster5battletext"></a>
<a id="viridian-forest-viridianforestyoungster5endbattletext"></a>
<a id="viridian-forest-viridianforestyoungster5afterbattletext"></a>
#### [Jovem treinador](../../../../data/maps/objects/ViridianForest.asm#L7)

- Sprite — [Jovem treinador](../../../../data/maps/objects/ViridianForest.asm#L38).
- Posição — (13, 17).
- Equipe — Caterpie niv. 8, Metapod niv. 8. [Dados de treinadores](../../../../data/trainers/parties.asm).
- Antes da batalha — *“I'm gonna be the best. You just can't beat me!”* · [Texto](../../../../text/ViridianForest.asm#L81)
- Ao terminar a batalha — *“After all I did...”* · [Texto](../../../../text/ViridianForest.asm#L87)
- Após a batalha — *“A METAPOD is cool because its attack is its defense!”* · [Texto](../../../../text/ViridianForest.asm#L92)
- Rotina — [Interação](../../../../scripts/ViridianForest.asm#L73).

#### [Item no chão](../../../../data/maps/objects/ViridianForest.asm#L8)

- Sprite — [Poké Ball](../../../../data/maps/objects/ViridianForest.asm#L39).
- Posição — (25, 11).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Potion.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/ViridianForest.asm#L9)

- Sprite — [Poké Ball](../../../../data/maps/objects/ViridianForest.asm#L40).
- Posição — (12, 29).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Potion.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

#### [Item no chão](../../../../data/maps/objects/ViridianForest.asm#L10)

- Sprite — [Poké Ball](../../../../data/maps/objects/ViridianForest.asm#L41).
- Posição — (1, 31).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Item — Poke Ball.
- Interação — [PickUpItemText](shared-interactions.md#compartilhada-pickupitemtext)..

<a id="viridian-forest-viridianforestyoungster6text"></a>
#### [Jovem treinador](../../../../data/maps/objects/ViridianForest.asm#L11)

- Sprite — [Jovem treinador](../../../../data/maps/objects/ViridianForest.asm#L42).
- Posição — (27, 40).
- Diálogo — *“I ran out of # BALLs to catch Pokémon with! You should carry extras!”* · [Texto](../../../../text/ViridianForest.asm#L99)
- Rotina — [Interação](../../../../scripts/ViridianForest.asm#L140).

### Placas e cenário

<a id="viridian-forest-viridianforesttrainertips1text"></a>
#### [Tips1](../../../../data/maps/objects/ViridianForest.asm#L25)

- Posição — (24, 40).
- Rotina — [Interação](../../../../scripts/ViridianForest.asm#L144).

<a id="viridian-forest-viridianforestuseantidotesigntext"></a>
#### [Placa — Antidote](../../../../data/maps/objects/ViridianForest.asm#L26)

- Posição — (16, 32).
- Rotina — [Interação](../../../../scripts/ViridianForest.asm#L149).

<a id="viridian-forest-viridianforesttrainertips2text"></a>
#### [Tips2](../../../../data/maps/objects/ViridianForest.asm#L27)

- Posição — (26, 17).
- Rotina — [Interação](../../../../scripts/ViridianForest.asm#L154).

<a id="viridian-forest-viridianforesttrainertips3text"></a>
#### [Tips3](../../../../data/maps/objects/ViridianForest.asm#L28)

- Posição — (4, 24).
- Rotina — [Interação](../../../../scripts/ViridianForest.asm#L159).

<a id="viridian-forest-viridianforesttrainertips4text"></a>
#### [Tips4](../../../../data/maps/objects/ViridianForest.asm#L29)

- Posição — (18, 45).
- Rotina — [Interação](../../../../scripts/ViridianForest.asm#L164).

<a id="viridian-forest-viridianforestleavingsigntext"></a>
#### [Placa — Leaving](../../../../data/maps/objects/ViridianForest.asm#L30)

- Posição — (2, 1).
- Rotina — [Interação](../../../../scripts/ViridianForest.asm#L169).


### Interações ocultas e cenário

#### Item oculto — Potion

- Posição — (1, 18).
- [Declaração](../../../../data/events/hidden_events.asm#L170).
- Ação — Pode ser recolhido ao interagir com o cenário.

#### Item oculto — Antidote

- Posição — (16, 42).
- [Declaração](../../../../data/events/hidden_events.asm#L171).
- Ação — Pode ser recolhido ao interagir com o cenário.

### Encontros selvagens

#### Andando
Taxa de encontro — 25/256 por verificação.
[Tabela](../../../../data/wild/maps/ViridianForest.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Weedle | 4 | 51/256 (19,92%) |
| Caterpie | 3–4, 6 | 89/256 (34,77%) |
| Metapod | 4 | 39/256 (15,23%) |
| Pidgey | 4, 6 | 50/256 (19,53%) |
| Pikachu | 5 | 24/256 (9,38%) |
| Pidgeotto | 9 | 3/256 (1,17%) |

#### [Trainertips1Text](../../../../text/ViridianForest.asm#L108)

*“TRAINER TIPS If you want to avoid battles, stay away from grassy areas!”*

#### [Useantidotesigntext](../../../../text/ViridianForest.asm#L117)

*“For poison, use ANTIDOTE! Get it at Pokémon MARTs!”*

#### [Trainertips2Text](../../../../text/ViridianForest.asm#L123)

*“TRAINER TIPS Contact PROF.OAK via PC to get your Pokédex evaluated!”*

#### [Trainertips3Text](../../../../text/ViridianForest.asm#L132)

*“TRAINER TIPS No stealing of Pokémon from other trainers! Catch only wild Pokémon!”*

#### [Trainertips4Text](../../../../text/ViridianForest.asm#L142)

*“TRAINER TIPS Weaken Pokémon before attempting capture! When healthy, they may escape!”*

#### [Leavingsigntext](../../../../text/ViridianForest.asm#L153)

*“LEAVING VIRIDIAN FOREST PEWTER CITY AHEAD”*

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Observação natural.
**Eventos de referência** — Yellow: travessia e treinadores com Pokémon inseto. Hack: sem cena própria definida.
**Conhecimento local** — Treinadores observam espécies e mudanças de comportamento locais.
**Continuidade** — A saída leva ao museu de Pewter e à pesquisa sobre vida antiga.

- [Super Nerd](../../../../data/maps/objects/ViridianForestNorthGate.asm#L17) · Interação existente · [Texto](../../../../text/ViridianForestNorthGate.asm#L1) · [Rotina](../../../../scripts/ViridianForestNorthGate.asm#L9). “Os Pokémon pequenos se escondem quando os Pidgey passam. Repare nas folhas.”

- [Senhor idoso](../../../../data/maps/objects/ViridianForestNorthGate.asm#L18) · Interação existente · [Texto](../../../../text/ViridianForestNorthGate.asm#L11) · [Rotina](../../../../scripts/ViridianForestNorthGate.asm#L13). “Esperei quietinho e vi um Caterpie sair de novo. Ele conhece bem este caminho.”

**Exibição** — Usar a interação existente. Se a fala mencionar um acontecimento ainda não ocorrido, manter uma versão neutra até sua conclusão; confirmar a flag disponível antes de implementar a variante.

### Expansão de diálogos

Propostas adicionais para objetos existentes. Preservar as ações, condições e informações funcionais da rotina original. O trecho proposto substitui a fala de ambientação ou pode ser inserido no ponto indicado após a preservação das mensagens obrigatórias.

- [Jovem treinador](../../../../data/maps/objects/ViridianForest.asm#L34) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/ViridianForest.asm#L21) · [Rotina](../../../../scripts/ViridianForest.asm#L53). “Ouvi um Pidgey passar e meu Caterpie se escondeu. Vamos ver se você consegue encontrá-lo.”
  - Original catalogado — `Ssh! You'll scare the bugs away!`.
  - Exibição — Interação existente em ViridianForest. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Garota](../../../../data/maps/objects/ViridianForestSouthGate.asm#L17) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/ViridianForestSouthGate.asm#L1) · [Rotina](../../../../scripts/ViridianForestSouthGate.asm#L10). “Na grama, meu Pokémon se orienta pelas folhas. Eu ainda preciso das marcas nas árvores.”
  - Original catalogado — `Are you going to VIRIDIAN FOREST? Be careful, it's a natural maze!`.
  - Exibição — Interação existente em ViridianForestSouthGate. Manter as condições originais; conferir o ponto de inserção na rotina.

- [Jovem treinador](../../../../data/maps/objects/ViridianForest.asm#L35) · Após a batalha, preservando a conclusão e recompensas · [Texto](../../../../text/ViridianForest.asm#L38) · [Rotina](../../../../scripts/ViridianForest.asm#L58). “Cheguei a uma clareira que parecia a saída. Era o mesmo tronco que eu tinha visto antes.”
  - Original catalogado — `Darn! I'm going to catch some stronger ones!`.
  - Exibição — Interação existente em ViridianForest. Manter as condições originais; conferir o ponto de inserção na rotina.
