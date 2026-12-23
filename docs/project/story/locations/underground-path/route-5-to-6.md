# Underground Path — rotas 5 e 6

<a id="underground-path-route-5"></a>
## Underground Path Route 5

Mapa — [Objetos e entradas](../../../../../data/maps/objects/UndergroundPathRoute5.asm). · [Cabeçalho](../../../../../data/maps/headers/UndergroundPathRoute5.asm) · [Script do mapa](../../../../../scripts/UndergroundPathRoute5.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 4.
- (4, 7) → mapa de origem · entrada 4.
- (4, 4) → [Underground Path North South](route-5-to-6.md#underground-path-north-south) · entrada 1.

### NPCs e objetos

<a id="underground-path-route-5-undergroundpathroute5littlegirltext"></a>
#### [Menina](../../../../../data/maps/objects/UndergroundPathRoute5.asm#L2)

- Sprite — [Menina](../../../../../data/maps/objects/UndergroundPathRoute5.asm#L15).
- Posição — (2, 3).
- Recebe do jogador **CUBONE** e entrega **MACHOKE** (apelido RICKY). [Diálogos](../shared-interactions.md#servico-trocas) · [Dados](../../../../../data/events/trades.asm).
- Rotina — [Interação](../../../../../scripts/UndergroundPathRoute5.asm#L13).

<a id="underground-path-route-6"></a>
## Underground Path Route 6

Mapa — [Objetos e entradas](../../../../../data/maps/objects/UndergroundPathRoute6.asm). · [Cabeçalho](../../../../../data/maps/headers/UndergroundPathRoute6.asm) · [Script do mapa](../../../../../scripts/UndergroundPathRoute6.asm)

### Acessos

- (3, 7) → mapa de origem · entrada 4.
- (4, 7) → mapa de origem · entrada 4.
- (4, 4) → [Underground Path North South](route-5-to-6.md#underground-path-north-south) · entrada 2.

### NPCs e objetos

<a id="underground-path-route-6-undergroundpathroute6girltext"></a>
#### [Garota](../../../../../data/maps/objects/UndergroundPathRoute6.asm#L2)

- Sprite — [Garota](../../../../../data/maps/objects/UndergroundPathRoute6.asm#L15).
- Posição — (2, 3).
- Diálogo — *“People often lose things in that UNDERGROUND PATH.”* · [Texto](../../../../../text/UndergroundPathRoute6.asm#L1)
- Rotina — [Interação](../../../../../scripts/UndergroundPathRoute6.asm#L10).

<a id="underground-path-north-south"></a>
## Underground Path North South

Mapa — [Objetos e entradas](../../../../../data/maps/objects/UndergroundPathNorthSouth.asm). · [Cabeçalho](../../../../../data/maps/headers/UndergroundPathNorthSouth.asm) · [Script do mapa](../../../../../scripts/UndergroundPathNorthSouth.asm)

### Acessos

- (5, 4) → [Underground Path Route 5](route-5-to-6.md#underground-path-route-5) · entrada 3.
- (2, 41) → [Underground Path Route 6](route-5-to-6.md#underground-path-route-6) · entrada 3.

### Interações ocultas e cenário

#### Item oculto — Full Restore

- Posição — (3, 4).
- [Declaração](../../../../../data/events/hidden_events.asm#L190).
- Ação — Pode ser recolhido ao interagir com o cenário.

#### Item oculto — X Special

- Posição — (4, 34).
- [Declaração](../../../../../data/events/hidden_events.asm#L191).
- Ação — Pode ser recolhido ao interagir com o cenário.

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Passagem discreta.
**Eventos de referência** — Yellow: túnel entre Routes 5 e 6. Hack: sem cena própria definida.
**Conhecimento local** — Viajantes conhecem o desvio de Saffron.
**Continuidade** — A travessia liga o bloqueio urbano à chegada a Vermilion.

- [Garota](../../../../../data/maps/objects/UndergroundPathRoute6.asm#L15) · Interação existente · [Texto](../../../../../text/UndergroundPathRoute6.asm#L1) · [Rotina](../../../../../scripts/UndergroundPathRoute6.asm#L10). “Uso este caminho quando o portão de Saffron está fechado.”

**Exibição** — Usar a interação existente. Se a fala mencionar um acontecimento ainda não ocorrido, manter uma versão neutra até sua conclusão; confirmar a flag disponível antes de implementar a variante.
