# Expansão de golpes

## Decisão de escopo

Expansão de 76 golpes adicionais, mantendo os 165 golpes atuais. Consulte o [registro de implementação e verificação](implementation.md). A meta é ter pelo menos oito golpes por tipo. O total projetado é 241. A seleção usa golpes de outras gerações e prevê distribuição por nível, TMs e tutores. Os efeitos e a compatibilidade por espécie estão implementados no código da expansão.

## Contagem projetada

| Tipo | Atual | Adições | Planejado |
|---|---:|---:|---:|
| Normal | 75 | 3 | 78 |
| Lutador | 8 | 3 | 11 |
| Voador | 6 | 3 | 9 |
| Veneno | 8 | 3 | 11 |
| Terra | 5 | 3 | 8 |
| Pedra | 2 | 6 | 8 |
| Inseto | 4 | 4 | 8 |
| Fantasma | 3 | 5 | 8 |
| Aço | 1 | 7 | 8 |
| Fogo | 5 | 3 | 8 |
| Água | 9 | 3 | 12 |
| Planta | 10 | 3 | 13 |
| Elétrico | 5 | 3 | 8 |
| Psíquico | 15 | 3 | 18 |
| Gelo | 6 | 3 | 9 |
| Dragão | 1 | 7 | 8 |
| Sombrio | 1 | 7 | 8 |
| Fada | 1 | 7 | 8 |
| **Total** | **165** | **76** | **241** |

## Atributos propostos

A categoria segue a regra do motor local. Golpes de dano dos tipos Normal a Aço são físicos e os de Fogo a Fada são especiais. Golpes de status não causam dano direto. Os valores de poder, precisão e PP vêm da tabela atual do PokeAPI e servem como ponto de partida para balanceamento.

Um travessão em poder indica ausência de poder base. Em precisão, indica que a fonte não define teste de precisão, inclusive para golpes de alvo próprio ou de campo. A categoria dos ataques pode diferir da categoria moderna.


### Normal

| Golpe | Tipo | Categoria | Poder | Precisão | PP |
|---|---|---|---:|---:|---:|
| Crush Claw | Normal | Físico | 75 | 95% | 10 |
| Facade | Normal | Físico | 70 | 100% | 20 |
| Encore | Normal | Status | — | 100% | 5 |

### Lutador

| Golpe | Tipo | Categoria | Poder | Precisão | PP |
|---|---|---|---:|---:|---:|
| Brick Break | Lutador | Físico | 75 | 100% | 15 |
| Mach Punch | Lutador | Físico | 40 | 100% | 30 |
| Bulk Up | Lutador | Status | — | — | 20 |

### Voador

| Golpe | Tipo | Categoria | Poder | Precisão | PP |
|---|---|---|---:|---:|---:|
| Air Cutter | Voador | Físico | 60 | 95% | 25 |
| Aerial Ace | Voador | Físico | 60 | — | 20 |
| Feather Dance | Voador | Status | — | 100% | 15 |

### Veneno

| Golpe | Tipo | Categoria | Poder | Precisão | PP |
|---|---|---|---:|---:|---:|
| Sludge Bomb | Veneno | Físico | 90 | 100% | 10 |
| Poison Jab | Veneno | Físico | 80 | 100% | 20 |
| Toxic Spikes | Veneno | Status | — | — | 20 |

### Terra

| Golpe | Tipo | Categoria | Poder | Precisão | PP |
|---|---|---|---:|---:|---:|
| Earth Power | Terra | Físico | 90 | 100% | 10 |
| Bulldoze | Terra | Físico | 60 | 100% | 20 |
| Mud Sport | Terra | Status | — | — | 15 |

### Pedra

| Golpe | Tipo | Categoria | Poder | Precisão | PP |
|---|---|---|---:|---:|---:|
| Rock Tomb | Pedra | Físico | 60 | 95% | 15 |
| Power Gem | Pedra | Físico | 80 | 100% | 20 |
| Rock Polish | Pedra | Status | — | — | 20 |
| [Rock Blast](https://pokeapi.co/api/v2/move/rock-blast/) | Pedra | Físico | 25 | 90% | 10 |
| [Stone Edge](https://pokeapi.co/api/v2/move/stone-edge/) | Pedra | Físico | 100 | 80% | 5 |
| [Sandstorm](https://pokeapi.co/api/v2/move/sandstorm/) | Pedra | Status | — | — | 10 |

### Inseto

| Golpe | Tipo | Categoria | Poder | Precisão | PP |
|---|---|---|---:|---:|---:|
| X Scissor | Inseto | Físico | 80 | 100% | 15 |
| Bug Buzz | Inseto | Físico | 90 | 100% | 10 |
| Quiver Dance | Inseto | Status | — | — | 20 |
| [Bug Bite](https://pokeapi.co/api/v2/move/bug-bite/) | Inseto | Físico | 60 | 100% | 20 |

### Fantasma

| Golpe | Tipo | Categoria | Poder | Precisão | PP |
|---|---|---|---:|---:|---:|
| Shadow Ball | Fantasma | Físico | 80 | 100% | 15 |
| Shadow Claw | Fantasma | Físico | 70 | 100% | 15 |
| Spite | Fantasma | Status | — | 100% | 10 |
| [Shadow Sneak](https://pokeapi.co/api/v2/move/shadow-sneak/) | Fantasma | Físico | 40 | 100% | 30 |
| [Ominous Wind](https://pokeapi.co/api/v2/move/ominous-wind/) | Fantasma | Físico | 60 | 100% | 5 |

### Aço

| Golpe | Tipo | Categoria | Poder | Precisão | PP |
|---|---|---|---:|---:|---:|
| Iron Head | Aço | Físico | 80 | 100% | 15 |
| Flash Cannon | Aço | Físico | 80 | 100% | 10 |
| Iron Defense | Aço | Status | — | — | 15 |
| [Metal Claw](https://pokeapi.co/api/v2/move/metal-claw/) | Aço | Físico | 50 | 95% | 35 |
| [Steel Wing](https://pokeapi.co/api/v2/move/steel-wing/) | Aço | Físico | 70 | 90% | 25 |
| [Meteor Mash](https://pokeapi.co/api/v2/move/meteor-mash/) | Aço | Físico | 90 | 90% | 10 |
| [Metal Sound](https://pokeapi.co/api/v2/move/metal-sound/) | Aço | Status | — | 85% | 40 |

### Fogo

| Golpe | Tipo | Categoria | Poder | Precisão | PP |
|---|---|---|---:|---:|---:|
| Fire Fang | Fogo | Especial | 65 | 95% | 15 |
| Heat Wave | Fogo | Especial | 95 | 90% | 10 |
| Will O Wisp | Fogo | Status | — | 85% | 15 |

### Água

| Golpe | Tipo | Categoria | Poder | Precisão | PP |
|---|---|---|---:|---:|---:|
| Aqua Tail | Água | Especial | 90 | 90% | 10 |
| Scald | Água | Especial | 80 | 100% | 15 |
| Rain Dance | Água | Status | — | — | 5 |

### Planta

| Golpe | Tipo | Categoria | Poder | Precisão | PP |
|---|---|---|---:|---:|---:|
| Leaf Blade | Planta | Especial | 90 | 100% | 15 |
| Energy Ball | Planta | Especial | 90 | 100% | 10 |
| Cotton Spore | Planta | Status | — | 100% | 40 |

### Elétrico

| Golpe | Tipo | Categoria | Poder | Precisão | PP |
|---|---|---|---:|---:|---:|
| Thunder Fang | Elétrico | Especial | 65 | 95% | 15 |
| Discharge | Elétrico | Especial | 80 | 100% | 15 |
| Charge | Elétrico | Status | — | — | 20 |

### Psíquico

| Golpe | Tipo | Categoria | Poder | Precisão | PP |
|---|---|---|---:|---:|---:|
| Extrasensory | Psíquico | Especial | 80 | 100% | 20 |
| Zen Headbutt | Psíquico | Especial | 80 | 90% | 15 |
| Calm Mind | Psíquico | Status | — | — | 20 |

### Gelo

| Golpe | Tipo | Categoria | Poder | Precisão | PP |
|---|---|---|---:|---:|---:|
| Ice Shard | Gelo | Especial | 40 | 100% | 30 |
| Icy Wind | Gelo | Especial | 55 | 95% | 15 |
| Hail | Gelo | Status | — | — | 10 |

### Dragão

| Golpe | Tipo | Categoria | Poder | Precisão | PP |
|---|---|---|---:|---:|---:|
| Dragon Claw | Dragão | Especial | 80 | 100% | 15 |
| Dragon Pulse | Dragão | Especial | 85 | 100% | 10 |
| Dragon Dance | Dragão | Status | — | — | 20 |
| [Dragon Breath](https://pokeapi.co/api/v2/move/dragon-breath/) | Dragão | Especial | 60 | 100% | 20 |
| [Twister](https://pokeapi.co/api/v2/move/twister/) | Dragão | Especial | 40 | 100% | 20 |
| [Outrage](https://pokeapi.co/api/v2/move/outrage/) | Dragão | Especial | 120 | 100% | 10 |
| [Dragon Tail](https://pokeapi.co/api/v2/move/dragon-tail/) | Dragão | Especial | 60 | 90% | 10 |

### Sombrio

| Golpe | Tipo | Categoria | Poder | Precisão | PP |
|---|---|---|---:|---:|---:|
| Crunch | Sombrio | Especial | 80 | 100% | 15 |
| Dark Pulse | Sombrio | Especial | 80 | 100% | 15 |
| Nasty Plot | Sombrio | Status | — | — | 20 |
| [Feint Attack](https://pokeapi.co/api/v2/move/feint-attack/) | Sombrio | Especial | 60 | — | 20 |
| [Night Slash](https://pokeapi.co/api/v2/move/night-slash/) | Sombrio | Especial | 70 | 100% | 15 |
| [Sucker Punch](https://pokeapi.co/api/v2/move/sucker-punch/) | Sombrio | Especial | 70 | 100% | 5 |
| [Fake Tears](https://pokeapi.co/api/v2/move/fake-tears/) | Sombrio | Status | — | 100% | 20 |

### Fada

| Golpe | Tipo | Categoria | Poder | Precisão | PP |
|---|---|---|---:|---:|---:|
| Play Rough | Fada | Especial | 90 | 90% | 10 |
| Dazzling Gleam | Fada | Especial | 80 | 100% | 10 |
| Charm | Fada | Status | — | 100% | 20 |
| [Fairy Wind](https://pokeapi.co/api/v2/move/fairy-wind/) | Fada | Especial | 40 | 100% | 30 |
| [Draining Kiss](https://pokeapi.co/api/v2/move/draining-kiss/) | Fada | Especial | 50 | 100% | 10 |
| [Moonblast](https://pokeapi.co/api/v2/move/moonblast/) | Fada | Especial | 95 | 100% | 15 |
| [Baby Doll Eyes](https://pokeapi.co/api/v2/move/baby-doll-eyes/) | Fada | Status | — | 100% | 30 |

## Distribuição e implementação

Para os 54 golpes da primeira rodada, a meta sugerida era distribuir 30 por nível, 16 por TMs e 8 por tutores. Os 22 golpes adicionais ainda precisam de uma distribuição por método. A atribuição individual de golpes e espécies permanece em aberto. Reutilizar as 50 TMs atuais sempre que possível.

A divisão física/especial permanece baseada no tipo. Por exemplo, Shadow Ball será físico e Fire Fang será especial. Charge substitui a sugestão anterior de Thunder Wave, que já existe no jogo.

Priorizar ataques de dano simples e depois revisar efeitos secundários, prioridade, clima, efeitos de campo e alterações de atributos. Os valores acima são propostas de dados, sem validação em batalha.

## Direção das animações

Priorizar o reaproveitamento das animações de Yellow. Quando necessário, criar sequências curtas com os subefeitos existentes, variando ordem, duração, paleta e som. Reservar gráficos novos para detalhes pequenos que façam falta à leitura do golpe.

| Golpe proposto | Base visual a avaliar |
|---|---|
| Shadow Claw | Corte de Slash ou Scratch |
| Dragon Pulse | Projétil de Psybeam ou efeito de Dragon Rage |
| Moonblast | Projétil de Psybeam com ajuste de paleta |
| Aqua Tail | Água de Water Gun combinada com um impacto |
| Bulk Up | Sequência de Swords Dance com ajuste de paleta |
| Rock Blast | Repetição curta do efeito de Rock Throw |

As bases são sugestões para protótipos. Conferir os tilesets, os sons e o espaço disponível antes de definir cada sequência. Avaliar fluidez e legibilidade em batalha quando os scripts estiverem integrados.

Os scripts existentes estão em [data/moves/animations.asm](../../../data/moves/animations.asm) e são executados pelo [motor de animação](../../../engine/battle/animations.asm).

## Fontes

- [PokéAPI, recurso de golpes](https://pokeapi.co/docs/v2/#moves), consultada para os 22 golpes adicionais. Os links nas linhas identificam cada consulta.

- [Catálogo PokeAPI, moves.csv, revisão acf7a9d3](https://github.com/PokeAPI/pokeapi/blob/acf7a9d3a061c6865648e8dc6ce970ae664962fc/data/v2/csv/moves.csv)
- [Tabela local de golpes](../../../data/moves/moves.asm)
- [Constantes de tipo](../../../constants/type_constants.asm)
- [Regra de categoria no motor](../../../engine/battle/core.asm)
