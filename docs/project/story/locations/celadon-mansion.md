# Celadon Mansion

## Descrição

Prédio residencial de Celadon com acesso aos andares e ao terraço.

<a id="celadon-mansion-1f"></a>
## Celadon Mansion 1F

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeladonMansion1F.asm). · [Cabeçalho](../../../../data/maps/headers/CeladonMansion1F.asm) · [Script do mapa](../../../../scripts/CeladonMansion1F.asm)

### Acessos

- (4, 11) → mapa de origem · entrada 3.
- (5, 11) → mapa de origem · entrada 3.
- (4, 0) → mapa de origem · entrada 5.
- (7, 1) → [Celadon Mansion 2F](celadon-mansion.md#celadon-mansion-2f) · entrada 2.
- (2, 1) → [Celadon Mansion 2F](celadon-mansion.md#celadon-mansion-2f) · entrada 3.

### NPCs e objetos

<a id="celadon-mansion-1f-celadonmansion1fmeowthtext"></a>
#### [Pokémon](../../../../data/maps/objects/CeladonMansion1F.asm#L2)

- Sprite — [Pokémon](../../../../data/maps/objects/CeladonMansion1F.asm#L21).
- Posição — (0, 5).
- Diálogo — *“MEOWTH: Meow!”* · [Texto](../../../../text/CeladonMansion1F.asm#L1)
- Rotina — [Interação](../../../../scripts/CeladonMansion1F.asm#L13).

<a id="celadon-mansion-1f-celadonmansion1fgrannytext"></a>
#### [Senhora idosa](../../../../data/maps/objects/CeladonMansion1F.asm#L3)

- Sprite — [Senhora idosa](../../../../data/maps/objects/CeladonMansion1F.asm#L22).
- Posição — (1, 5).
- Diálogo — *“My dear Pokémon keep me company. MEOWTH even brings money home!”* · [Texto](../../../../text/CeladonMansion1F.asm#L20)
- Diálogo — *“Oh, you have an adorable PIKACHU with you.”* · [Texto](../../../../text/CeladonMansion1F.asm#L28)
- Diálogo — *“It seems like it hasn't been tamed at all.”* · [Texto](../../../../text/CeladonMansion1F.asm#L34)
- Diálogo — *“Why don't you take more care with PIKACHU?”* · [Texto](../../../../text/CeladonMansion1F.asm#L40)
- Diálogo — *“You must be happy to have a Pokémon that cute.”* · [Texto](../../../../text/CeladonMansion1F.asm#L46)
- Diálogo — *“Your PIKACHU seems tamed.”* · [Texto](../../../../text/CeladonMansion1F.asm#L52)
- Diálogo — *“Your PIKACHU looks happy with you.”* · [Texto](../../../../text/CeladonMansion1F.asm#L57)
- Diálogo — *“You look like a fantastic duo. You're making me jealous!”* · [Texto](../../../../text/CeladonMansion1F.asm#L62)
- Rotina — [Interação](../../../../scripts/CeladonMansion1F.asm#L20).

<a id="celadon-mansion-1f-celadonmansion1fclefairytext"></a>
#### [Fairy](../../../../data/maps/objects/CeladonMansion1F.asm#L4)

- Sprite — [Fairy](../../../../data/maps/objects/CeladonMansion1F.asm#L23).
- Posição — (1, 8).
- Movimento — Horizontal.
- Diálogo — *“CLEFAIRY: Pi pippippi!”* · [Texto](../../../../text/CeladonMansion1F.asm#L5)
- Rotina — [Interação](../../../../scripts/CeladonMansion1F.asm#L33).

<a id="celadon-mansion-1f-celadonmansion1fnidoranftext"></a>
#### [Pokémon](../../../../data/maps/objects/CeladonMansion1F.asm#L5)

- Sprite — [Pokémon](../../../../data/maps/objects/CeladonMansion1F.asm#L24).
- Posição — (4, 4).
- Movimento — Vertical.
- Diálogo — *“NIDORAN: Kya kyaoo!”* · [Texto](../../../../text/CeladonMansion1F.asm#L10)
- Rotina — [Interação](../../../../scripts/CeladonMansion1F.asm#L40).

### Placas e cenário

<a id="celadon-mansion-1f-celadonmansion1fmanagerssuitesigntext"></a>
#### [Placa — Suite](../../../../data/maps/objects/CeladonMansion1F.asm#L18)

- Posição — (4, 9).
- Diálogo — *“CELADON MANSION Manager's Suite”* · [Texto](../../../../text/CeladonMansion1F.asm#L15)
- Rotina — [Interação](../../../../scripts/CeladonMansion1F.asm#L47).

<a id="celadon-mansion-2f"></a>
## Celadon Mansion 2F

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeladonMansion2F.asm). · [Cabeçalho](../../../../data/maps/headers/CeladonMansion2F.asm) · [Script do mapa](../../../../scripts/CeladonMansion2F.asm)

### Acessos

- (6, 1) → [Celadon Mansion 3F](celadon-mansion.md#celadon-mansion-3f) · entrada 1.
- (7, 1) → [Celadon Mansion 1F](celadon-mansion.md#celadon-mansion-1f) · entrada 4.
- (2, 1) → [Celadon Mansion 1F](celadon-mansion.md#celadon-mansion-1f) · entrada 5.
- (4, 1) → [Celadon Mansion 3F](celadon-mansion.md#celadon-mansion-3f) · entrada 4.

### Placas e cenário

<a id="celadon-mansion-2f-celadonmansion2fmeetingroomsigntext"></a>
#### [Placa — Room](../../../../data/maps/objects/CeladonMansion2F.asm#L11)

- Posição — (4, 9).
- Diálogo — *“GAME FREAK Meeting Room”* · [Texto](../../../../text/CeladonMansion2F.asm#L1)
- Rotina — [Interação](../../../../scripts/CeladonMansion2F.asm#L9).


### Interações ocultas e cenário

#### Computador do Centro Pokémon

- Posição — (0, 5).
- [Declaração](../../../../data/events/hidden_events.asm#L470) · [Rotina](../../../../engine/events/hidden_events/pokecenter_pc.asm#L1).
- Ação — Abre o menu do computador.

<a id="celadon-mansion-3f"></a>
## Celadon Mansion 3F

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeladonMansion3F.asm). · [Cabeçalho](../../../../data/maps/headers/CeladonMansion3F.asm) · [Script do mapa](../../../../scripts/CeladonMansion3F.asm)

### Acessos

- (6, 1) → [Celadon Mansion 2F](celadon-mansion.md#celadon-mansion-2f) · entrada 1.
- (7, 1) → [Celadon Mansion Roof](celadon-mansion.md#celadon-mansion-roof) · entrada 1.
- (2, 1) → [Celadon Mansion Roof](celadon-mansion.md#celadon-mansion-roof) · entrada 2.
- (4, 1) → [Celadon Mansion 2F](celadon-mansion.md#celadon-mansion-2f) · entrada 4.

### NPCs e objetos

<a id="celadon-mansion-3f-celadonmansion3fprogrammertext"></a>
<a id="celadon-mansion-3f-celadonmansion3fprogrammertext1"></a>
<a id="celadon-mansion-3f-celadonmansion3fprogrammertext2"></a>
#### [Bike Shop Clerk](../../../../data/maps/objects/CeladonMansion3F.asm#L2)

- Sprite — [Bike Shop Clerk](../../../../data/maps/objects/CeladonMansion3F.asm#L23).
- Posição — (0, 4).
- Diálogo — *“Me? I'm the programmer! What a surprise! I never expected anyone to fill a Pokédex.”* · [Texto](../../../../text/CeladonMansion3F.asm#L6)
- Diálogo — *“Me? I'm the programmer!”* · [Texto](../../../../text/CeladonMansion3F.asm#L1)
- Rotina — [Interação](../../../../scripts/CeladonMansion3F.asm#L23).

<a id="celadon-mansion-3f-celadonmansion3fgraphicartisttext"></a>
#### [Atendente](../../../../data/maps/objects/CeladonMansion3F.asm#L3)

- Sprite — [Atendente](../../../../data/maps/objects/CeladonMansion3F.asm#L24).
- Posição — (3, 4).
- Diálogo — *“I'm the graphic artist! I drew you!”* · [Texto](../../../../text/CeladonMansion3F.asm#L16)
- Diálogo — *“I'm the graphic artist! Wow, you finished your Pokédex! Want me to PRINT out a DIPLOMA as proof?”* · [Texto](../../../../text/CeladonMansion3F.asm#L22)
- Diálogo — *“Just tell me if you want to PRINT out a DIPLOMA.”* · [Texto](../../../../text/CeladonMansion3F.asm#L33)
- Diálogo — *“All done!”* · [Texto](../../../../text/CeladonMansion3F.asm#L39)
- Diálogo — *“OK, let's not PRINT.”* · [Texto](../../../../text/CeladonMansion3F.asm#L43)
- Rotina — [Interação](../../../../scripts/CeladonMansion3F.asm#L42).

<a id="celadon-mansion-3f-celadonmansion3fwritertext"></a>
#### [Super Nerd](../../../../data/maps/objects/CeladonMansion3F.asm#L4)

- Sprite — [Super Nerd](../../../../data/maps/objects/CeladonMansion3F.asm#L25).
- Posição — (0, 7).
- Diálogo — *“I wrote the story! Isn't ERIKA cute? I like MISTY a lot too! Oh, and SABRINA, I like her!”* · [Texto](../../../../text/CeladonMansion3F.asm#L48)
- Diálogo — *“I wrote the story! It's great you caught all the Pokémon! Thanks!”* · [Texto](../../../../text/CeladonMansion3F.asm#L59)
- Rotina — [Interação](../../../../scripts/CeladonMansion3F.asm#L104).

<a id="celadon-mansion-3f-celadonmansion3fgamedesignertext"></a>
#### [Funcionário da Silph](../../../../data/maps/objects/CeladonMansion3F.asm#L5)

- Sprite — [Funcionário da Silph](../../../../data/maps/objects/CeladonMansion3F.asm#L26).
- Posição — (2, 3).
- Diálogo — *“Is that right? I'm the game designer! Filling up your Pokédex is tough, but don't quit! When you finish, come tell me!”* · [Texto](../../../../text/CeladonMansion3F.asm#L67)
- Diálogo — *“Wow! Excellent! You completed your Pokédex! Congratulations! ...”* · [Texto](../../../../text/CeladonMansion3F.asm#L81)
- Diálogo — *“Go show off your DIPLOMA to the development crew.”* · [Texto](../../../../text/CeladonMansion3F.asm#L89)
- Rotina — [Interação](../../../../scripts/CeladonMansion3F.asm#L123).

### Placas e cenário

<a id="celadon-mansion-3f-celadonmansion3fgameprogrampctext"></a>
#### [Pc](../../../../data/maps/objects/CeladonMansion3F.asm#L17)

- Posição — (1, 3).
- Diálogo — *“It's the game program! Messing with it could bug out the game!”* · [Texto](../../../../text/CeladonMansion3F.asm#L96)
- Rotina — [Interação](../../../../scripts/CeladonMansion3F.asm#L158).

<a id="celadon-mansion-3f-celadonmansion3fplayinggamepctext"></a>
#### [Pc](../../../../data/maps/objects/CeladonMansion3F.asm#L18)

- Posição — (4, 3).
- Diálogo — *“Someone's playing a game instead of working!”* · [Texto](../../../../text/CeladonMansion3F.asm#L103)
- Rotina — [Interação](../../../../scripts/CeladonMansion3F.asm#L163).

<a id="celadon-mansion-3f-celadonmansion3fgamescriptpctext"></a>
#### [Pc](../../../../data/maps/objects/CeladonMansion3F.asm#L19)

- Posição — (1, 6).
- Diálogo — *“It's the script! Better not look at the ending!”* · [Texto](../../../../text/CeladonMansion3F.asm#L109)
- Rotina — [Interação](../../../../scripts/CeladonMansion3F.asm#L168).

<a id="celadon-mansion-3f-celadonmansion3fdevroomsigntext"></a>
#### [Placa — Room](../../../../data/maps/objects/CeladonMansion3F.asm#L20)

- Posição — (4, 9).
- Diálogo — *“GAME FREAK Development Room”* · [Texto](../../../../text/CeladonMansion3F.asm#L115)
- Rotina — [Interação](../../../../scripts/CeladonMansion3F.asm#L173).

<a id="celadon-mansion-roof"></a>
## Celadon Mansion Roof

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeladonMansionRoof.asm). · [Cabeçalho](../../../../data/maps/headers/CeladonMansionRoof.asm) · [Script do mapa](../../../../scripts/CeladonMansionRoof.asm)

### Acessos

- (6, 1) → [Celadon Mansion 3F](celadon-mansion.md#celadon-mansion-3f) · entrada 2.
- (2, 1) → [Celadon Mansion 3F](celadon-mansion.md#celadon-mansion-3f) · entrada 3.
- (2, 7) → [Celadon Mansion Roof House](celadon-mansion.md#celadon-mansion-roof-house) · entrada 1.

### Placas e cenário

<a id="celadon-mansion-roof-celadonmansionroofhousesigntext"></a>
#### [Placa — House](../../../../data/maps/objects/CeladonMansionRoof.asm#L10)

- Posição — (3, 7).
- Diálogo — *“I KNOW EVERYTHING!”* · [Texto](../../../../text/CeladonMansionRoof.asm#L1)
- Rotina — [Interação](../../../../scripts/CeladonMansionRoof.asm#L9).

<a id="celadon-mansion-roof-house"></a>
## Celadon Mansion Roof House

Mapa — [Objetos e entradas](../../../../data/maps/objects/CeladonMansionRoofHouse.asm). · [Cabeçalho](../../../../data/maps/headers/CeladonMansionRoofHouse.asm) · [Script do mapa](../../../../scripts/CeladonMansionRoofHouse.asm)

### Acessos

- (2, 7) → [Celadon Mansion Roof](celadon-mansion.md#celadon-mansion-roof) · entrada 3.
- (3, 7) → [Celadon Mansion Roof](celadon-mansion.md#celadon-mansion-roof) · entrada 3.

### NPCs e objetos

<a id="celadon-mansion-roof-house-celadonmansionroofhousehikertext"></a>
#### [Montanhista](../../../../data/maps/objects/CeladonMansionRoofHouse.asm#L2)

- Sprite — [Montanhista](../../../../data/maps/objects/CeladonMansionRoofHouse.asm#L15).
- Posição — (2, 2).
- Diálogo — *“I know everything about the world of Pokémon in your GAME BOY! Get together with your friends and trade Pokémon!”* · [Texto](../../../../text/CeladonMansionRoofHouse.asm#L1)
- Rotina — [Interação](../../../../scripts/CeladonMansionRoofHouse.asm#L10).

<a id="celadon-mansion-roof-house-celadonmansionroofhouseeeveepokeballtext"></a>
#### [Item no chão](../../../../data/maps/objects/CeladonMansionRoofHouse.asm#L3)

- Sprite — [Poké Ball](../../../../data/maps/objects/CeladonMansionRoofHouse.asm#L16).
- Posição — (4, 3).
- Estado inicial — visível em [objetos alternáveis](../../../../data/maps/toggleable_objects.asm).
- Presença — Desaparece durante [esta cena](../../../../scripts/CeladonMansionRoofHouse.asm#L14).
- Rotina — [Interação](../../../../scripts/CeladonMansionRoofHouse.asm#L14).

### Interações ocultas e cenário

#### Quadro

- Posição — (3, 0), (4, 0).
- [Declaração](../../../../data/events/hidden_events.asm#L474) · [Rotina](../../../../engine/events/hidden_events/school_blackboard.asm#L1).
- *“TRAINER TIPS<br>Using a Game Link Cable”* · [Texto](../../../../data/text/text_2.asm#L650)
- *“Which heading do you want to read?”* · [Texto](../../../../data/text/text_2.asm#L657)

#### Caderno

- Posição — (3, 4).
- [Declaração](../../../../data/events/hidden_events.asm#L476) · [Rotina](../../../../engine/events/hidden_events/school_notebooks.asm#L1).

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Circulação de notícias e comércio.
**Eventos de referência** — Yellow: moradores, acesso ao terraço e serviços no prédio. Hack: missão futura de Imposter Oak em Celadon.
**Referências narrativas** — [imposter-oak](../postgame/imposter-oak.md).
**Conhecimento local** — Moradores conhecem visitas e negócios locais.
**Continuidade** — As notícias de Celadon chegam a Pallet pela carta da missão pós-Liga.

- [Senhora idosa](../../../../data/maps/objects/CeladonMansion1F.asm#L22) · Interação existente · [Texto](../../../../text/CeladonMansion1F.asm#L20) · [Rotina](../../../../scripts/CeladonMansion1F.asm#L20). “Todo mundo passa por Celadon para fazer compras. As notícias chegam junto com as encomendas.”

- [Bike Shop Clerk](../../../../data/maps/objects/CeladonMansion3F.asm#L23) · Interação existente · [Texto](../../../../text/CeladonMansion3F.asm#L6) · [Rotina](../../../../scripts/CeladonMansion3F.asm#L23). “Vi um vendedor oferecendo Pokémon por preços estranhos. Eu conferiria a entrega antes de pagar.”

**Exibição** — Usar a interação existente. Se a fala mencionar um acontecimento ainda não ocorrido, manter uma versão neutra até sua conclusão; confirmar a flag disponível antes de implementar a variante.

### Expansão de diálogos

Propostas adicionais para objetos existentes. Preservar as ações, condições e informações funcionais da rotina original. O trecho proposto substitui a fala de ambientação ou pode ser inserido no ponto indicado após a preservação das mensagens obrigatórias.

- [Super Nerd](../../../../data/maps/objects/CeladonMansion3F.asm#L25) · Ambientação na interação existente; preservar os serviços · [Texto](../../../../text/CeladonMansion3F.asm#L48) · [Rotina](../../../../scripts/CeladonMansion3F.asm#L104). “Escrevi sobre os líderes de Kanto. Cada um me respondeu de um jeito; Erika foi a única que mandou flores.”
  - Original catalogado — `I wrote the story! Isn't ERIKA cute? I like MISTY a lot too! Oh, and SABRINA, I like her!`.
  - Exibição — Interação existente em CeladonMansion3F. Manter as condições originais; conferir o ponto de inserção na rotina.
