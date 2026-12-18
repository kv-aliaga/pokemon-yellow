# Card 41 — mapa de implementação

Base local `pret/pokeyellow` em `dde02110c1fe984f7186d94c1c18e64d4eb5eea9`. O [levantamento](research.md) reúne as evidências e o [card](https://trello.com/c/W0TnfGr1/41-task-add-a-safe-capturable-missingno-easter-egg) define a aceitação.

| Requisito | Arquivos candidatos | Evidência e alteração proposta | Em aberto |
|---|---|---|---|
| Identidade única | `constants/pokemon_constants.asm`, `data/pokemon/names.asm`, `data/pokemon/dex_order.asm` | Reservar um único slot livre, candidato $20, mantendo offsets e demais IDs. | Confirmar ausência de usos indiretos e compatibilidade de saves. |
| Dados seguros | `home/pokemon.asm:GetMonHeader`, `data/pokemon/base_stats/`, `engine/gfx/mon_sprite_bank.asm` | O caminho normal subtrai 1 da dex zero. Criar cabeçalho dedicado completo e desviar antes da conversão. Definir stats, tipo, captura, experiência, golpes, crescimento e TMs. | Escolher valores e arte, verificar bancos dos ponteiros. |
| Captura comum | `engine/items/item_effects.asm:ItemUseBall`, `engine/pokemon/add_mon.asm:AddPartyMon`, `SendNewMonToBox` | Preservar fluxo normal de bolas e destino. Proteger flags da dex nos caminhos de captura e inserção. | Verificar Ditto/Transform, bolsa, box cheio e nomeação. |
| Pokédex intacta | `engine/battle/core.asm:LoadEnemyMonData`, `engine/menus/pokedex.asm`, `engine/pokemon/status_screen.asm` | A dex zero produz underflow ao marcar visto/capturado. Ignorar flags para esse ID. Exibir número especial no status sem mudar ordem ou contagem dos 151. | Auditar consumidores de conversões e impressão. |
| Interface e arte | `gfx/pics.asm:GhostPic`, `engine/gfx/mon_icons.asm`, `engine/gfx/palettes.asm` | Fantasma existente é candidato visual. Fornecer frente, costas, dimensões, banco, ícone, paleta e grito válidos. Preservar regras do fantasma original. | Avaliar costas e distinguir identidade visual. |
| Encontro opcional | `scripts/Route12.asm`, `scripts/VermilionDock.asm`, `scripts/CinnabarIsland.asm` | Route12 mostra preparação de espécie e nível para selvagem. Usar interação explícita e estado de evento, preservando tabelas de encontros. | Escolher local e texto, definir repetição após fuga, derrota e captura. |
| Persistência | `engine/menus/save.asm`, estruturas em `ram/wram.asm` | Manter ID nas estruturas existentes e evitar mudanças de tamanho. Se houver captura única, reservar flag de evento e marcá-la após sucesso confirmado. | Verificar save antigo, reload, depósito e retirada. |

## Local candidato

Cinnabar Island oferece associação temática com o glitch conhecido. O gambler em (14,6) usa STAY, NONE e a menina em (12,5) anda. Uma conversa adicional opcional com o gambler poderia preservar o texto original e oferecer confirmação antes da batalha. A proposta exige aprovação de design.

O [mapa](../../../maps/CinnabarIsland.blk) foi renderizado com `tools/render_map.py CinnabarIsland --events`, sem avisos. A cadeia passa pelo [header](../../../data/maps/headers/CinnabarIsland.asm), OVERWORLD, `gfx/blocksets/overworld.bst` e `gfx/tilesets/overworld.png`. Há warps e sinais próximos. A prévia não simula colisões nem movimento de sprites. Antes de editar, verificar a aproximação ao gambler com Overworld_Coll, TilePairCollisionsLand e CollisionCheckOnLand, incluindo a menina e o estado do evento. Evitar sobrepor warps ou sinais.

## Sequência sugerida

1. Fixar ID e cabeçalho seguro, inspecionando tabelas de gritos, golpes, nomes e sprites.
2. Proteger consumidores da dex e verificar a identidade em batalha, equipe, PC e status.
3. Adicionar interação e estado persistente. Preferir nova tentativa após fuga ou derrota e encerramento após captura confirmada. Distinguir captura de vitória e falha, inclusive com box cheio.
4. Com `pokeyellow.sav` estável para o cenário, executar os targets normal e debug do Makefile, preservando o save. Verificar em jogo captura para equipe e box, falha, fuga, derrota, bolsa sem bolas, equipe e box cheios, status, troca de posição, save/reload, Pokédex e encontros comuns. Conferir nome do treinador e inventário.

## Limites

Nenhuma alteração de código, build ou teste em jogo foi executado. A renderização confirma a composição visual, sem comprovar acesso ou comportamento. A segurança da identidade proposta permanece por demonstrar.
