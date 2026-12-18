# Pesquisa do card 33 — removedora de HMs

## Fonte do pedido

[Card 33 no Trello](https://trello.com/c/OGDNGipe/33-task-remove-hm-moves-for-1000-pok%C3%A9-dollars), consultado pelo conector Trello. Nome `[TASK] Remove HM moves for 1,000 Poké Dollars`, lista `ready`. A descrição define a moeda normal, não fichas do Game Corner. Sem comentários ou checklists retornados.

Critérios do card

- Confirmar uma remoção de HM com saldo de pelo menos 1.000 remove o golpe escolhido e desconta exatamente 1.000.
- Com saldo inferior, preservar golpe e saldo e mostrar mensagem clara.
- Cancelar preserva golpe e saldo.
- A opção paga não remove golpes que não sejam HM.
- Preservar a interação existente de remoção de golpes.

O usuário especificou adicionalmente Sara na casa central da Safari Zone, pergunta inicial, seleção da equipe e lista filtrada com Cancel. O card não define o comportamento para um Pokémon sem HMs ou com um único golpe.

### Descrição original do card

> ## Objective
> Let the player remove an HM move from a Pokémon for a fixed fee.
>
> ## Context
> The player requested an HM remover costing 1,000 Pokécoins. This card interprets that as the game's regular currency (Poké Dollars), rather than Game Corner tokens.
>
> ## Scope
> - Included: Allow the player to remove a learned HM move through the existing move-removal interaction and charge 1,000 Poké Dollars per successful removal.
> - Excluded: Removing regular moves for a fee, changing HM compatibility, or using Game Corner tokens.
>
> ## Acceptance criteria
> - [ ] Given a Pokémon knows an HM move and the player confirms removal with at least 1,000 Poké Dollars, remove the selected move and deduct exactly 1,000 Poké Dollars.
> - [ ] Given the player has fewer than 1,000 Poké Dollars, leave the move and balance unchanged and show a clear message.
> - [ ] Given the player cancels, leave the move and balance unchanged.
> - [ ] Given the selected move is not an HM move, this paid HM-removal option does not remove it.
> - [ ] The existing move-removal interaction remains available for its current behavior.
>
> ## Definition of Done
> - [ ] Acceptance criteria verified.
> - [ ] Changes reviewed according to the team workflow.
> - [ ] Related documentation and artifacts updated when applicable.
> - [ ] Verification evidence recorded or linked.
>
> ## Verification
> - Status: Pending
> - Evidence: Pending

## Evidências do checkout Yellow

Inspeção de `kv-aliaga/pokemon-yellow`, revisão `1fba01354fdbc7a87f99ed73014988ef7116ebfb`, com estado local preservado. Nenhuma ROM foi compilada ou executada nesta pesquisa.

### Identificação de HMs

- [Lista de golpes HM](../../../data/moves/hm_moves.asm) contém CUT, FLY, SURF, STRENGTH e FLASH, terminada por `-1`. A lista define os golpes, não os IDs dos itens.
- [IsMoveHM](../../../home/names.asm#L120-L127) usa `IsInArray` e devolve carry se o ID em A estiver na lista. [IsInArray](../../../home/array2.asm#L23-L47) usa DE como passo e altera B, C e HL. Preserve o índice da vaga original ao chamar.
- [KnowsHMMove](../../../engine/pokemon/bills_pc.asm#L393-L415) percorre as quatro vagas do Pokémon da equipe indicado por `wWhichPokemon`. Pode confirmar a existência de HM, mas não devolve uma lista filtrada de vagas.
- [TryingToLearn](../../../engine/pokemon/learn_move.asm#L110-L185) mostra a escolha de golpe a substituir, rejeita HMs e retorna ponteiro à vaga com carry em cancelamento. O chamador `LearnMove` escreve o novo golpe e seus PP. Não foi encontrada nessa busca uma NPC independente de remoção. Preserve esse fluxo de aprendizagem; a nova opção paga deve poder remover HMs sem mudar a regra global de aprendizagem.
- [MoveSelectionMenu](../../../engine/battle/core.asm#L2994-L3115) tem modos de batalha, Mimic e reaprendizagem. [FormatMovesString](../../../engine/battle/misc.asm#L2-L52) formata até quatro nomes; não filtra HMs e preenche vagas vazias com traços. O menu solicitado requer mapear cada linha visível à vaga original e acrescentar Cancel.

### Dados da equipe

- [Layout de Pokémon](../../../constants/pokemon_data_constants.asm#L30-L57) define quatro IDs em `MON_MOVES`, quatro bytes em `MON_PP` e `PARTYMON_STRUCT_LENGTH` de 44 bytes. Os bits superiores de PP guardam PP Ups e os inferiores o PP atual. [PP_MASK](../../../constants/pokemon_data_constants.asm#L103-L104) e `PP_UP_MASK` documentam a divisão.
- [GetSelectedMoveOffset](../../../engine/items/item_effects.asm#L2862-L2871) combina `wWhichPokemon`, passo da estrutura e `wCurrentMenuItem`. Uma lista filtrada tem índice diferente da vaga da estrutura. Guarde a vaga real antes de modificar dados.
- [WriteMonMoves_ShiftMoveData](../../../engine/pokemon/evos_moves.asm#L608-L618) desloca três bytes a partir dos ponteiros recebidos. Seu uso na aprendizagem desloca a partir da primeira vaga e repete a operação para PP em certos caminhos. Para remover uma vaga arbitrária, preserve a ordem das demais, copie os bytes completos de PP associados e zere a última vaga e seu PP. O helper existente não limpa o último byte.
- [AnyMoveToSelect](../../../engine/battle/core.asm#L3303-L3319) seleciona Struggle quando não há PP disponível. A decisão sobre permitir remover o único golpe conhecido precisa ser explicitada no plano e verificada no jogo; o card não declara proibição.

### Dinheiro e transação

- [HasEnoughMoney](../../../home/money.asm#L1-L8) compara os três bytes BCD em `wPlayerMoney` e `hMoney` por [StringCmp](../../../home/compare.asm#L1-L12). Para 1.000, `hMoney` deve conter `00 10 00`. O caminho de [Daycare](../../../scripts/Daycare.asm#L150-L180) testa com `jr nc` e usa `SubBCDPredef` após validação.
- [SubtractAmountPaidFromMoney](../../../engine/items/subtract_paid_money.asm#L1-L18) verifica saldo e subtrai, mas também redesenha a caixa de dinheiro. Avalie esse efeito antes de reutilizar em diálogo. `hMoney` é memória temporária, portanto recarregue o preço antes da operação final.
- A sequência proposta é selecionar e confirmar, validar saldo e vaga, executar remoção e débito sem uma saída intermediária que deixe metade da transação aplicada. Cancelamento e falta de saldo saem antes de qualquer mutação.

### Ciclo de texto e menus

- [Name Rater](../../../scripts/NameRatersHouse.asm#L13-L50) demonstra `text_asm`, salvar tela, pergunta, `DisplayPartyMenu`, restauração de tela/paleta, teste de carry para cancelar e saída por `TextScriptEnd`. [Daycare](../../../scripts/Daycare.asm#L8-L44) mostra uma sequência semelhante.
- [DisplayPartyMenu](../../../home/pokemon.asm#L187-L199) desliga animações e muda a tela. Verifique e restaure `wUpdateSpritesEnabled` e o estado de menu ao sair. [YesNoChoice](../../../home/yes_no.asm#L3-L10) salva a tela no buffer 1; o chamador pode salvar no buffer 2. Evite sobrescrever o buffer que ainda será restaurado.
- [PrintText](../../../home/window.asm#L281-L292) cria uma caixa; [DisplayTextID](../../../home/text_script.asm#L11-L22) inicializa a janela e troca para o banco do mapa. [CloseTextDisplay](../../../home/text_script.asm#L105-L132) restaura o banco retirando um valor da pilha e recarrega sprites. Siga o contrato de chamada e a FAQ de texto invisível em [lições aprendidas](../../quality/lessons.md). Confira terminadores de strings e scripts e a visibilidade de cada mensagem após voltar dos menus.
- [Sara](../../../text/SafariZoneCenterRestHouse.asm#L1-L5) já possui diálogo na casa central. [Objeto](../../../data/maps/objects/SafariZoneCenterRestHouse.asm) e [script do mapa](../../../scripts/SafariZoneCenterRestHouse.asm) ligam a fala da garota ao ID de texto. A mudança deve conservar as demais interações do mapa.
