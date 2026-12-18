# Plano — tutor de Surf para Pikachu

## Escopo atual

O usuário limitou o pedido a Surf e dispensou a compatibilidade do card #28. Criar um NPC na cabana de praia da Rota 19, próxima de Fuchsia, preservando o NPC do minigame e o Pikachu da cabana. O novo NPC ensina Surf exclusivamente ao Pikachu inicial do jogador. Manter as tabelas de HM, inclusive a de Surf, sem alterações. Flash, Fly, Cut e Strength ficam fora deste trabalho.

O usuário confirmou a restrição ao parceiro inicial. A proposta assume serviço gratuito. Não há alteração de código nesta etapa.

## Evidências

- [Pesquisa do card](research.md) registra o escopo original do Trello. A instrução posterior do usuário define o escopo acima.
- Checkout `kv-aliaga/pokemon-yellow` em `238880a8aeb31f21dc4c714d43efee595142ff1a`. Referência do disassembly [pret/pokeyellow](https://github.com/pret/pokeyellow), HEAD consultado `b452f2ab07185075140061c5084ab866d5e4a794`. Os detalhes abaixo vêm da fonte local.
- [AGENTS.md](../../../AGENTS.md), [escopo](../../project/spec.md) e [lições](../../quality/lessons.md) orientam a preservação dos recursos existentes, o ciclo da janela de texto e a separação entre inspeção, build e gameplay.
- [Mapa](../../engineering/maps.md) seguido de [Route19](../../../data/maps/objects/Route19.asm), warp (5,9), [header](../../../data/maps/headers/SummerBeachHouse.asm), [layout](../../../maps/SummerBeachHouse.blk), [blockset](../../../gfx/blocksets/beach_house.bst) e [tileset](../../../gfx/tilesets/beach_house.png). O renderizador com `--grid --events` não apresentou avisos. A imagem mostra areia à esquerda e mesas à direita.
- [Objetos](../../../data/maps/objects/SummerBeachHouse.asm) colocam Surfin' Dude em (2,3), voltado para baixo, e Pikachu em (5,3), com movimento. Warps de saída em (2,7) e (3,7). [Script](../../../scripts/SummerBeachHouse.asm) chama o minigame e administra seus flags.
- Candidato para o tutor em (7,4), STAY, DOWN, usando `SPRITE_GAMBLER` existente. A abordagem (7,5) e o caminho desde (3,6) por (4,6), (5,6), (6,6), (7,6) têm tile de colisão $11 ou $01, aceitos por [BeachHouse_Coll](../../../data/tilesets/collision_tile_ids.asm). A leitura usa o tile central da célula de 16 pixels, conforme [player_state](../../../engine/overworld/player_state.asm). Nenhuma transição desse trajeto consta dos pares de colisão de Beach House em [pair_collision_tile_ids](../../../data/tilesets/pair_collision_tile_ids.asm). Confirmar posição, obstáculos móveis e interação em jogo.
- [ItemUseTMHM](../../../engine/items/item_effects.asm) mostra seleção, checagem e chamada de aprendizagem. [LearnMove](../../../engine/pokemon/learn_move.asm) trata vaga livre, substituição, PP e retorna B=1 em sucesso ou B=0 em abandono. [IsMoveKnownByPartyMon](../../../engine/items/tmhm.asm) testa golpe conhecido com carry. [TryStartSurf](../../../engine/menus/start_sub_menus.asm) mantém Soul Badge e restrições de área.

## Mapa Sherlock

Cobertura de scripts da cabana, objetos, seleção de equipe, aprendizagem e uso em campo. Sem execução em emulador.

| ID | Área e arquivos candidatos | Exemplos | Força | Convenção | Incerteza |
|---|---|---|---|---|---|
| S1 | [objetos](../../../data/maps/objects/SummerBeachHouse.asm), [script](../../../scripts/SummerBeachHouse.asm) | Surfin' Dude e Pikachu | Padrão repetido | Acrescentar constante, object_event e ponteiro na mesma ordem, preservando IDs | Posição e capacidade de sprites em execução |
| S2 | Script novo na cabana, possivelmente rotina auxiliar em engine/events | [Name Rater](../../../scripts/NameRatersHouse.asm), [ItemUseTMHM](../../../engine/items/item_effects.asm) | Padrão repetido | text_asm, PrintText, YesNoChoice, DisplayPartyMenu, TextScriptEnd | Seleção e restauração da janela precisam ser verificadas |
| S3 | Script do tutor, [tmhm.asm](../../../engine/items/tmhm.asm), [learn_move.asm](../../../engine/pokemon/learn_move.asm) | ItemUseTMHM | Convenção observada | wWhichPokemon, wMoveNum, predef LearnMove; validar parceiro inicial e golpe conhecido | Confirmar contratos de banco e registradores ao implementar |
| S6 | [pikachu_status.asm](../../../engine/pikachu/pikachu_status.asm), IsThisPartyMonStarterPikachu | Identificação usada pelo menu da equipe | Padrão observado | Usar wWhichPokemon e testar carry após farcall | A rotina identifica espécie, ID do treinador e nome do treinador, sem marcador único de origem |
| S4 | [texto da cabana](../../../text/SummerBeachHouse.asm) e script | text_far e text_end da cabana | Padrão repetido | Texto em inglês no estilo do jogo, com espera adequada | Redação final livre |
| S5 | Preservação do uso em campo e minigame | TryStartSurf e Surfin' Dude | Regra explícita do pedido | Manter checks e flags existentes | Resultado em jogo pendente |

Os caminhos são candidatos. Não há necessidade prevista de alterar dados de espécies, sprites, animações ou lógica de campo.

## Sequência de implementação

1. Acrescentar o objeto e seu ID ao fim de SummerBeachHouse, e o ponteiro de texto correspondente. Preservar o corpo de SummerBeachHouseSurfinDudeText e seus flags.
2. Criar diálogo de oferta e confirmação. Abrir o menu de equipe seguindo o Name Rater, tratar B e restaurar a tela e a janela antes de exibir mensagens. Validar o índice selecionado e chamar IsThisPartyMonStarterPikachu por farcall, seguindo o padrão de [party_menu](../../../engine/menus/party_menu.asm). Aceitar somente carry set. Recusar outros Pokémon, inclusive outros Pikachu, sem modificar dados. A rotina existente compara espécie STARTER, ID e nome do treinador; não distingue um exemplar com os mesmos dados de identidade.
3. Definir wMoveNum como SURF e verificar IsMoveKnownByPartyMon para evitar duplicação. Com o parceiro inicial validado, chamar LearnMove pelo mecanismo de banco apropriado. Conferir B antes de qualquer mensagem de sucesso. Preservar os demais golpes, PP e estado em todos os cancelamentos. A aprendizagem direta não depende de possuir HM03.
4. Acrescentar textos em text/SummerBeachHouse.asm com os terminadores e o fluxo de janela usados no projeto. Consultar a FAQ sobre `@` e `text_end` ao usar strings e restaurar a tela.
5. Revisar diff e limites de banco. Consultar docs/engineering/install.md e Makefile. Somente compilar com save estável do cenário em pokeyellow.sav, preservado sem alterações. Executar os alvos normal e debug a partir da raiz e registrar resultados separadamente.

## Verificação em jogo

Entrar na cabana pela Rota 19. A partir de (3,6), caminhar até (7,5), olhar para cima e apertar A. Conferir oferta, recusa, cancelamento da equipe e seleção de outro Pokémon e de um Pikachu capturado ou recebido em troca. Confirmar que ambos são recusados quando não correspondem à identidade do parceiro. Ensinar Surf a Pikachu com vaga livre e com quatro golpes, testando também abandono da substituição e nova tentativa com Surf já conhecido. Conferir PP e ausência de alterações em outros membros.

Conversar com o NPC original em (2,3) pela frente e conferir o minigame nas condições existentes. Testar Surf junto à água com e sem Soul Badge e em área proibida. Registrar o comportamento efetivamente observado. Usar Emulicious para verificação pelo agente se a skill de computer-use e a sessão gráfica estiverem disponíveis. SameBoy fica para o usuário.

Nenhum build ou teste de gameplay foi executado neste planejamento.
