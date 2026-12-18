# Goal — expandir a Bag para 100 posições

## Objetivo

Implemente uma Bag com capacidade para 100 posições, preservando as 50
posições do PC e os fluxos existentes de uso, organização e compra. Use
preferencialmente a SRAM disponível do cartucho atual para o inventário.
O projeto está em desenvolvimento e não exige migração ou compatibilidade
com saves anteriores. Categorias e abas ficam fora deste goal.

## Referências obrigatórias

Leia `AGENTS.md`, `docs/project/spec.md`, `docs/quality/lessons.md`,
`docs/engineering/glossary.md`, `docs/features/bag/memory.md`,
`docs/features/bag/research.md` e `docs/features/bag/plan.md`.
A decisão deste goal substitui as propostas anteriores de migração e de
capacidade de 40 posições. Confira `docs/engineering/install.md`, `Makefile` e `layout.link`
antes de alterar o layout ou compilar.

## Execução

### 1. Validar memória e contratos

1. Execute `git status --short` antes de editar. Preserve alterações e saves
   preexistentes. Registre HEAD e identifique mapas e símbolos de referência.
2. Confira os espaços livres no mapa de link e rastreie os usos diretos e
   indiretos das regiões SRAM candidatas. Os mapas existentes podem pertencer
   a outra build. Reserve uma cópia de trabalho e uma cópia salva, cada uma
   com 202 bytes para contagem, 100 pares de ID/quantidade e terminador.
3. Avalie banco 0 para trabalho e banco 1 para save. Se a auditoria invalidar
   essa disposição, escolha outra área comprovadamente disponível e registre
   o motivo. Preserve buffers, Hall da Fama, caixas, snapshots de Pokémon
   liberados e os 50 slots do PC. Mantenha a configuração atual de hardware
   se as reservas couberem.
4. Rastreie os contratos de `wNumBagItems`, `wBagItems`,
   `AddItemToInventory`, `RemoveItemFromInventory`, buscas por ID e
   `wListPointer`. Liste os consumidores e os pontos que trocam banco,
   inclusive interrupções e chamadas aninhadas.

### 2. Implementar armazenamento e operações

1. Reserve as regiões explicitamente em `ram/sram.asm` e ajuste
   `layout.link` se necessário. Inclua ASSERTs para limites e sobreposição.
   Dimensione a partir de constantes compartilhadas.
2. Centralize acesso à SRAM em rotinas que selecionem o banco e restaurem
   o estado de acesso conforme o contrato dos chamadores. Garanta que nenhuma
   rotina use um ponteiro SRAM depois de uma troca de banco. Preserve
   registradores e flags exigidos pelas chamadas existentes.
3. Adapte `engine/items/inventory.asm` e seus wrappers em `home/item.asm`.
   Mantenha o PC funcional, pilhas de até 99, terminador $FF e operações
   corretas com pilhas duplicadas. Uma inserção sem espaço deve falhar sem
   perder ou duplicar itens. Atualize buscas e remoções em
   `engine/items/get_bag_item_quantity.asm` e consumidores diretos.
4. Atualize a inicialização de jogo novo, o salvamento e o carregamento em
   `engine/menus/save.asm`. Alterações durante a sessão só devem persistir
   após salvar. Valide assinatura, versão e integridade da extensão salva.
   Para save incompatível ou extensão inválida, aplique uma política segura
   e explícita que impeça interpretar bytes inválidos como itens. Saves antigos
   podem ser rejeitados com aviso. Preserve o checksum e os demais dados.
   Rastreie todos os caminhos de gravação antes de escolher os hooks.

### 3. Integrar interface e usos

1. Adapte o acesso à lista em `home/list_menu.asm`,
   `engine/menus/swap_items.asm`, `engine/menus/start_sub_menus.asm` e
   `engine/battle/core.asm`. Preserve menus genéricos de outros tipos.
   Use índices que alcancem o último slot e a opção Cancel. Revise rolagem,
   multiplicação por dois, carry, troca e restauração do cursor.
2. Revise compras e vendas em `engine/events/pokemart.asm`, depósito e
   retirada em `engine/menus/players_pc.asm` e `engine/menus/pc.asm`,
   recompensas em `home/give.asm`, buscas de itens-chave, uso de TMs/HMs,
   Poké Balls e seleção de Repel em `engine/battle/wild_encounters.asm`.
   Confira todas as referências encontradas no levantamento.
3. Preserve a organização manual existente e o comportamento de itens-chave.
   Em menus compartilhados, mantenha o caminho de inventários que usam WRAM
   e listas de ROM. Revise também scripts e menus de debug.

### 4. Verificar

1. Crie testes de rotina para listas com 0, 1, 20, 99 e 100 posições,
   tentativa de inserção na 101ª, pilhas 98/99, duplicatas, remoção no início
   e no fim, troca e transferência com PC cheio. Verifique ausência de
   mutação em falhas e isolamento entre bancos.
2. Teste jogo novo, salvar/carregar, reset sem salvar, extensão inválida e
   preservação de equipe, Pokédex, flags, caixas e itens do PC. Verifique
   entradas alternativas de save e checksum.
3. Siga AGENTS.md antes de compilar. Selecione um `pokeyellow.sav` estável
   para o cenário, preserve seu hash e mantenha-o inalterado. Sem save
   adequado, prepare ou solicite um antes do build.
4. Execute `make yellow yellow_debug` na raiz com o toolchain documentado.
   Confira mapas e símbolos de cada build, limites de SRAM/WRAM e hashes
   dos saves. Mantenha os artefatos na raiz.
5. Para gameplay em Emulicious siga a exigência de computer-use de AGENTS.md.
   Verifique abertura da Bag pelo Start e em batalha, rolagem até o último
   slot, troca, uso, descarte, compra, venda, depósito, retirada e Repel.
   Salve e reinicie com inventário cheio. Se a GUI estiver indisponível,
   registre o limite e passos reproduzíveis. Deixe SameBoy para o usuário.

## Critérios de conclusão

- A Bag aceita 100 posições e recusa novas posições quando cheia sem
  corromper dados. O PC mantém suas 50 posições.
- Os fluxos de inventário usam o banco correto e o estado após reset
  corresponde ao último save. A SRAM tem reservas e limites verificáveis.
- Os testes cobrem limites e persistência. Os dois alvos de ROM foram
  compilados quando os pré-requisitos de AGENTS.md estiverem disponíveis.
- O diff preserva alterações anteriores. Atualize a documentação com o
  layout final e relate separadamente inspeção, testes de rotina, builds
  e gameplay observado, incluindo qualquer verificação pendente.
