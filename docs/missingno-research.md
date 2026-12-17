# Card 41 — MissingNo. capturável

## Fonte e escopo

[Card 41](https://trello.com/c/W0TnfGr1/41-task-add-a-safe-capturable-missingno-easter-egg), consultado em 2026-12-16, está em refinement. A base local é `pret/pokeyellow`, revisão `dde02110c1fe984f7186d94c1c18e64d4eb5eea9`. O remoto configurado é `kv-aliaga/pokemon-yellow`. O card exige identidade única controlada, captura comum, equipe/PC e save/load seguros, Pokédex sem corrupção e arte existente. Exclui o glitch clássico, índices arbitrários e mudança da ordem dos 151. Ambos os builds e evidência de jogo são exigidos na entrega. [Spec](../agents/PROJECT_SPEC.md) restringe fakemon e prioriza recursos existentes.

## Evidências de identidade

- [IDs](../constants/pokemon_constants.asm) são índices internos, com lacunas `const_skip` como $20. O projeto já usa $1F para Ho-Oh e $B6–$B8 para IDs especiais. O limite dos índices e o deslocamento de classes de treinador são conceitos diferentes.
- [Nomes](../data/pokemon/names.asm), [ordem da dex](../data/pokemon/dex_order.asm), [entradas](../data/pokemon/dex_entries.asm), [evoluções](../data/pokemon/evos_moves.asm) e [gritos](../data/pokemon/cries.asm) incluem placeholders MissingNo. Vários slots têm nome semelhante. A ordem atribui zero aos placeholders.
- [BaseStats](../data/pokemon/base_stats.asm) contém uma entrada por número de dex local, incluindo Ho-Oh como 152, sem entrada MissingNo. [GetMonHeader](../home/pokemon.asm#L404) converte o índice via IndexToPokedex, decrementa o resultado e usa-o para endereçar BaseStats. Para dex zero isso resulta em índice 255, fora da tabela. O nome existente por si só não torna o slot seguro.
- [IndexToPokedex](../engine/menus/pokedex.asm#L735) lê a tabela pelo índice menos um. [PokedexToIndex](../engine/menus/pokedex.asm#L714) procura até encontrar uma entrada e não tem limite explícito. Evitar passar zero ou um número fora da tabela para rotinas que esperam dex válida.
- [StatusScreen](../engine/pokemon/status_screen.asm#L140), [GetPartyMonSpriteID](../engine/gfx/mon_icons.asm#L270) e [paletas](../engine/gfx/palettes.asm#L300) convertem espécie em dex para exibição. A tela de status e os ícones precisam tratar a identidade especial. [menu_icons](../data/pokemon/menu_icons.asm) e [palettes](../data/pokemon/palettes.asm) são indexados por dex.

## Arte e alternativas

[Sprites](../gfx/pics.asm) incluem `GhostPic` em Pics 5, de `gfx/battle/ghost.pic`, com byte inicial $66. [GetMonHeader](../home/pokemon.asm#L418) já usa esse sprite para MON_GHOST. [GetMonSpriteBank](../engine/gfx/mon_sprite_bank.asm) seleciona o banco por faixa do índice e tem exceções para Ho-Oh e fósseis. [UncompressMonSprite](../home/pics.asm) usa o ponteiro do cabeçalho e banco escolhido. O fantasma é arte existente, com identidade visual distinta da aparência clássica do glitch. O uso como frente e costas exige verificar a composição visual e o banco correto para ambos. O tratamento de fantasma em batalha é separado e depende de local e Silph Scope em [IsGhostBattle](../engine/battle/core.asm#L3907).
- Alternativa de menor alcance a investigar é reservar um único índice existente, fornecer cabeçalho próprio com stats, tipos, golpes, crescimento e ponteiros válidos, e tratar a dex zero explicitamente. Manter o ID em estruturas de equipe e box, com opção de ícone e grito válidos. Não atribuir dex 1 a MissingNo. apenas para satisfazer a busca. Auditoria de todos os consumidores do ID é necessária.
- [PokedexOrder](../data/pokemon/dex_order.asm) zero pode representar ausência de dex. [Flags](../engine/pokemon/add_mon.asm#L92) e [captura](../engine/items/item_effects.asm#L543) decrementam o valor antes de atualizar o bit. Para zero isso gera índice $FF e pode escrever fora do conjunto de flags. [LoadEnemyMonData](../engine/battle/core.asm#L6740) também marca visto. Proteger os três caminhos e exibir número especial em status, sem alterar a contagem da dex.
- [Captura](../engine/items/item_effects.asm#L520) preserva espécie capturada e envia para equipe ou box. O início do uso da bola contém tratamento especial do Old Man e [cópia do nome do jogador](../engine/items/item_effects.asm#L168) associada ao glitch. Também verificar a restauração de dados quando Ditto usa Transform. [AddPartyMon](../engine/pokemon/add_mon.asm) e [SendNewMonToBox](../engine/items/item_effects.asm#L2984) precisam conservar o ID nos dois caminhos. [Save](../engine/menus/save.asm) copia estruturas existentes e checksum, sem uma nova estrutura por espécie, desde que os tamanhos permaneçam iguais.

## Trigger e validação

O card pede interação opcional em local documentado. [maps/README.md](../maps/README.md) explica a cadeia de blocos, tilesets, coordenadas e colisão. Nenhum local foi selecionado ou renderizado nesta pesquisa. Antes de escolher, renderizar o mapa com `tools/render_map.py`, seguir o bloco e tileset, conferir posição da interação e caminho passável, e verificar eventos existentes. Scripts como [VermilionDock](../scripts/VermilionDock.asm) já têm eventos especiais, portanto qualquer reutilização exige verificar conflitos.

O [comentário do motor](../engine/battle/core.asm#L2528) explica o caminho clássico associado a buffers de encontro e nota correção em Yellow. Não utilizar essa corrupção como entrada. Um encontro roteirizado deve inicializar espécie e nível por um caminho controlado e preservar a distinção entre batalha selvagem e treinador. Testar captura, fuga, derrota, bolsa sem bolas, equipe/box cheios, múltiplas tentativas, tela de status, depósito/retirada, save/reload e dex antes/depois. Verificar também encontros comuns e local do fantasma.

## Limites

Pesquisa por leitura estática. Nenhuma identidade foi demonstrada segura em execução. Nenhum código foi alterado e nenhum build ou teste de gameplay foi executado. Os caminhos candidatos precisam de auditoria de referências indiretas e verificação em emulador.
