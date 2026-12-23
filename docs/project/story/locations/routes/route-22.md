# Route 22

<a id="route-22"></a>
## Route 22

Mapa — [Objetos e entradas](../../../../../data/maps/objects/Route22.asm). · [Cabeçalho](../../../../../data/maps/headers/Route22.asm) · [Script do mapa](../../../../../scripts/Route22.asm)

### Acessos

- Norte — [Route 23](route-23.md#route-23).
- Leste — [Viridian City](../viridian-city.md#viridian-city).
- (8, 5) → [Route 22 Gate](route-22.md#route-22-gate) · entrada 1.

### NPCs e objetos

<a id="route-22-route22rival1text"></a>
<a id="route-22-route22rival1defeatedtext"></a>
<a id="route-22-route22rival1victorytext"></a>
#### [Blue](../../../../../data/maps/objects/Route22.asm#L2)

- Sprite — [Blue](../../../../../data/maps/objects/Route22.asm#L16).
- Posição — (25, 5).
- Estado inicial — oculto em [objetos alternáveis](../../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../../scripts/PewterGym.asm#L47).
- Presença — Desaparece durante [esta cena](../../../../../scripts/Route22.asm#L223).
- Presença — Aparece durante [esta cena](../../../../../scripts/OaksLab.asm#L615).
- Após a batalha — *“I heard Pokémon LEAGUE has many tough trainers! I have to figure out how to get past them! You should quit dawdling and get a move on!”* · [Texto](../../../../../text/Route22.asm#L53)
- Antes da batalha — *“&lt;RIVAL&gt;: Hey! &lt;PLAYER&gt;! You're going to Pokémon LEAGUE? Forget it! You probably don't have any BADGEs! The guard won't let you through! By the way, did your Pokémon get any stronger?”* · [Texto](../../../../../text/Route22.asm#L34)
- Diálogo — *“Awww! You just lucked out!”* · [Texto](../../../../../text/Route22.asm#L1)
- Diálogo — *“&lt;RIVAL&gt;: What? Why do I have 2 Pokémon? You should catch some more too!”* · [Texto](../../../../../text/Route22.asm#L7)
- Rotina — [Interação](../../../../../scripts/Route22.asm#L382).

<a id="route-22-route22rival2text"></a>
<a id="route-22-route22rival2defeatedtext"></a>
<a id="route-22-route22rival2victorytext"></a>
#### [Blue](../../../../../data/maps/objects/Route22.asm#L3)

- Sprite — [Blue](../../../../../data/maps/objects/Route22.asm#L16).
- Posição — (25, 5).
- Estado inicial — oculto em [objetos alternáveis](../../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../../scripts/Route22.asm#L361).
- Presença — Aparece durante [esta cena](../../../../../scripts/ViridianGym.asm#L138).
- Após a batalha — *“That loosened me up! I'm ready for Pokémon LEAGUE! &lt;PLAYER&gt;, you need more practice! But hey, you know that! I'm out of here. Smell ya!”* · [Texto](../../../../../text/Route22.asm#L88)
- Antes da batalha — *“&lt;RIVAL&gt;: What? &lt;PLAYER&gt;! What a surprise to see you here! So you're going to Pokémon LEAGUE? You collected all the BADGEs too? That's cool! Then I'll whip you, &lt;PLAYER&gt;, as a warmup for Pokémon LEAGUE! Come on!”* · [Texto](../../../../../text/Route22.asm#L67)
- Diálogo — *“What!? I was just careless!”* · [Texto](../../../../../text/Route22.asm#L16)
- Diálogo — *“&lt;RIVAL&gt;: Hahaha! &lt;PLAYER&gt;! That's your best? You're nowhere near as good as me, pal! Go train some more! You loser!”* · [Texto](../../../../../text/Route22.asm#L23)
- Rotina — [Interação](../../../../../scripts/Route22.asm#L387).

### Placas e cenário

<a id="route-22-route22pokemonleaguesigntext"></a>
#### [Placa — League](../../../../../data/maps/objects/Route22.asm#L12)

- Posição — (7, 11).
- Diálogo — *“Pokémon LEAGUE Front Gate”* · [Texto](../../../../../text/Route22.asm#L101)
- Rotina — [Interação](../../../../../scripts/Route22.asm#L392).

### Encontros selvagens

#### Andando
Taxa de encontro — 25/256 por verificação.
[Tabela](../../../../../data/wild/maps/Route22.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Nidoran_M | 2, 4 | 76/256 (29,69%) |
| Nidoran_F | 2, 4 | 76/256 (29,69%) |
| Mankey | 3, 5 | 52/256 (20,31%) |
| Rattata | 3 | 25/256 (9,77%) |
| Spearow | 2, 4, 6 | 27/256 (10,55%) |

#### Super Rod
Distribuição após a fisgada.
[Tabela](../../../../../data/wild/super_rod.asm) · [Seleção](../../../../../engine/items/super_rod.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Poliwag | 5, 10, 15 | 229/256 (89,45%) |
| Poliwhirl | 15 | 27/256 (10,55%) |

<a id="route-22-gate"></a>
## Route 22 Gate

Mapa — [Objetos e entradas](../../../../../data/maps/objects/Route22Gate.asm). · [Cabeçalho](../../../../../data/maps/headers/Route22Gate.asm) · [Script do mapa](../../../../../scripts/Route22Gate.asm)

### Acessos

- (4, 7) → mapa de origem · entrada 1.
- (5, 7) → mapa de origem · entrada 1.
- (4, 0) → mapa de origem · entrada 1.
- (5, 0) → mapa de origem · entrada 1.

### NPCs e objetos

<a id="route-22-gate-route22gateguardtext"></a>
<a id="route-22-gate-route22gateguardnoboulderbadgetext"></a>
<a id="route-22-gate-route22gateguardicantletyoupasstext"></a>
<a id="route-22-gate-route22gateguardgorightaheadtext"></a>
#### [Guarda](../../../../../data/maps/objects/Route22Gate.asm#L2)

- Sprite — [Guarda](../../../../../data/maps/objects/Route22Gate.asm#L16).
- Posição — (6, 2).
- Diálogo — *“Only truly skilled trainers are allowed through. You don't have the BOULDERBADGE yet!”* · [Texto](../../../../../text/Route22Gate.asm#L1)
- Diálogo — *“The rules are rules. I can't let you pass.”* · [Texto](../../../../../text/Route22Gate.asm#L10)
- Diálogo — *“Oh! That is the BOULDERBADGE! Go right ahead!”* · [Texto](../../../../../text/Route22Gate.asm#L18)
- Rotina — [Interação](../../../../../scripts/Route22Gate.asm#L64).

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Rivalidade e escolha.
**Eventos de referência** — Yellow: confrontos condicionais com Blue. Hack: amizade cresce e Blue assume Viridian após a Liga.
**Conhecimento local** — Treinadores conhecem a estrada; Blue conhece suas próprias motivações.
**Continuidade** — A rivalidade iniciada em Pallet chega à Liga.

- [Blue](../../../../../data/maps/objects/Route22.asm#L15) · Blue, primeiro desafio · [Texto](../../../../../text/Route22.asm#L53) · [Rotina](../../../../../scripts/Route22.asm#L382). “Você trouxe Pikachu até aqui? Quero ver como vocês se saem juntos.”

- [Blue](../../../../../data/maps/objects/Route22.asm#L16) · Blue, desafio posterior · [Texto](../../../../../text/Route22.asm#L88) · [Rotina](../../../../../scripts/Route22.asm#L387). “Minha equipe mudou desde a última vez. Ainda temos muito a aprender.”

**Exibição** — Preservar os gatilhos dos desafios de Blue. Usar cada fala na cena correspondente, preservando as condições dos desafios.
