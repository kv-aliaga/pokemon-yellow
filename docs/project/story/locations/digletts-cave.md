# Digletts Cave

## Descrição

Túnel com entradas nas rotas 2 e 11.

<a id="digletts-cave"></a>
## Digletts Cave

Mapa — [Objetos e entradas](../../../../data/maps/objects/DiglettsCave.asm). · [Cabeçalho](../../../../data/maps/headers/DiglettsCave.asm) · [Script do mapa](../../../../scripts/DiglettsCave.asm)

### Acessos

- (5, 5) → [Digletts Cave Route 2](routes/route-02.md#digletts-cave-route-2) · entrada 3.
- (37, 31) → [Digletts Cave Route 11](routes/route-11.md#digletts-cave-route-11) · entrada 3.

### NPCs e objetos

<a id="digletts-cave-diglettscavetradenpctext"></a>
#### [NPC de troca](../../../../data/maps/objects/DiglettsCave.asm#L1)

- Sprite — [Super Nerd](../../../../data/maps/objects/DiglettsCave.asm#L14).
- Posição — (10, 9).
- Recebe do jogador **HAUNTER** e entrega **GRAVELER** (apelido GRANITE). [Diálogos](shared-interactions.md#servico-trocas) · [Dados](../../../../data/events/trades.asm).
- Rotina — [Interação](../../../../scripts/DiglettsCave.asm#L8).

### Encontros selvagens

#### Andando
Taxa de encontro — 20/256 por verificação.
[Tabela](../../../../data/wild/maps/DiglettsCave.asm)

| Pokémon | Níveis | Chance |
|---|---|---|
| Diglett | 15–22 | 242/256 (94,53%) |
| Dugtrio | 29, 31 | 14/256 (5,47%) |

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Geologia viva e curiosidade.
**Eventos de referência** — Yellow: túnel entre Routes 2 e 11 e troca de Pokémon. Hack: nenhuma cena específica definida.
**Conhecimento local** — Viajantes conhecem a passagem e o trabalho dos Diglett.
**Continuidade** — A Route 11 e a Route 2 se conectam pelo trabalho dos Pokémon.

**Diálogos** — O [NPC de troca](../../../../scripts/DiglettsCave.asm) presta um serviço. Preserve as falas da troca e distribua os relatos sobre o túnel nas Routes 2 e 11.
