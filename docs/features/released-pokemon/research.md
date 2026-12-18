# Card 21 — Pesquisa sobre Pokémon liberados

> A decisão posterior restringe a soltura ao PC. Consulte [a implementação e a verificação](verification-initial.md) para o comportamento atual. As propostas abaixo registram a pesquisa inicial.

Fonte de requisitos: [card 21](https://trello.com/c/iRImgJa1/21-epic-make-released-pok%C3%A9mon-encounterable-again), consultado em 2026-12-16. O card está em ready, sem comentários ou checklists adicionais. Base local inspecionada: `pret/pokeyellow`, revisão `1fba01354fdbc7a87f99ed73014988ef7116ebfb`, com alterações locais preexistentes. A [especificação](../../project/spec.md) orienta aproveitar estruturas existentes e registrar mudanças de motor e armazenamento.

## Contrato

O card pede que o indivíduo liberado da equipe possa ser encontrado na rota mais próxima do Centro Pokémon da liberação, independentemente do habitat original. Deve manter o apelido, ganhar de 0 a 5 níveis até 100, evoluir por nível quando cruzar o requisito, ignorar pedras e ter chance não nula de evolução por troca. A captura deve ser mais difícil em condições equivalentes. As duas probabilidades/ajustes precisam de definição e documentação durante o refinamento. O card não define frequência de encontro, número de indivíduos simultâneos nem duração do registro.

## Evidências do código Yellow

- [BillsPCRelease](../../../engine/pokemon/bills_pc.asm) confirma a liberação de um Pokémon do **box** antes de chamar `RemovePokemon`; esse caminho sozinho não cobre a equipe exigida pelo card. [RemovePokemon](../../../engine/pokemon/remove_mon.asm) compacta estruturas, OT e apelidos. O registro deve ser copiado antes da remoção e apenas após confirmação.
- [TryDoWildEncounter](../../../engine/battle/wild_encounters.asm) escolhe um slot de grama/água após verificar terreno e taxa. O resultado escreve espécie e nível em `wCurPartySpecies`, `wEnemyMonSpecies2` e `wCurEnemyLevel`. Há verificações de Repel. Uma seleção adicional para registros da rota precisaria preservar esses contratos e distinguir encontros comuns.
- [Inicialização do inimigo](../../../engine/battle/core.asm#L6725) carrega o catch rate e inicializa `wEnemyMonNick` com o nome da espécie. O apelido salvo precisa sobreviver a essa inicialização e ao caminho de captura. [Captura](../../../engine/items/item_effects.asm#L310) compara `wEnemyMonActualCatchRate` com o sorteio. Alterar o valor apenas no encontro identificado permite manter a tabela da espécie intacta.
- [Evoluções](../../../engine/pokemon/evos_moves.asm) consultam entradas `EVOLVE_LEVEL`, `EVOLVE_TRADE` e `EVOLVE_ITEM`. A rotina pós-batalha usa interface e estado de equipe, portanto não é diretamente adequada ao processamento silencioso de um registro. O algoritmo novo deve verificar o intervalo entre nível original e final e definir como tratar cadeias.
- [Save](../../../engine/menus/save.asm#L200) copia regiões de WRAM para SRAM e calcula checksum. Registros persistentes precisam integrar a região salva e considerar espaço, carregamento, checksum e compatibilidade com saves existentes.

## Decisões de refinamento sugeridas

Proposta inicial para discussão, ainda sem implementação. Uma chance de 25% por indivíduo elegível para troca e redução do catch rate à metade (mínimo 1) são valores simples de testar. O resultado da evolução e o nível podem ser sorteados uma vez ao registrar a liberação, evitando rerrolagem ao mudar de mapa. A seleção do encontro precisa de frequência própria e regra de remoção após captura. Definir também como associar cada Centro à rota e tratar cidades com múltiplas rotas adjacentes. Validar visualmente a associação nos mapas conforme [docs/engineering/maps.md](../../engineering/maps.md).

## Limites

Inspeção estática. Nenhum build ou teste em emulador foi executado. A entrada de liberação da equipe e a transferência do apelido até o armazenamento final exigem rastreamento específico antes de editar. Não foram alterados arquivos de código.
