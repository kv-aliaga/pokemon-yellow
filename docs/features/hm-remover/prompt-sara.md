# Sara como HM Remover

## Plano de ação

1. Confirmar o contrato do card 33 e do usuário na [pesquisa](research.md). Inspecionar o estado local antes de editar.
2. Ligar a interação da Sara ao fluxo de serviço. Preservar os outros NPCs, o mapa e o código desativado de Kavhsao.
3. Implementar seleção de equipe, filtragem por ID de golpe HM, menu com Cancel e mapeamento para a vaga original.
4. Validar saldo e vaga antes de alterar dados. Remover o golpe e seus PP associados, compactar as vagas e debitar 1.000 uma única vez.
5. Conferir o ciclo das janelas e restaurar a cena em todos os caminhos. Verificar builds e preparar a matriz de gameplay.

## Mapa Sherlock

Área e cobertura abrangem a casa central, menus de equipe, aprendizagem, dinheiro e texto. A pesquisa cita os contratos dos símbolos. A escolha final do banco de código depende do mapa do link.

| ID | Arquivos candidatos e exemplos | Força | Convenção e incerteza |
|---|---|---|---|
| R1 | `scripts/SafariZoneCenterRestHouse.asm`, `text/SafariZoneCenterRestHouse.asm`, `data/maps/objects/SafariZoneCenterRestHouse.asm` | Regra explícita do usuário e padrão local | Reutilizar a garota e seu ID de texto. Não alterar o objeto de Kavhsao. |
| R2 | `scripts/NameRatersHouse.asm`, `scripts/Daycare.asm`, `home/pokemon.asm` | Padrão repetido | Usar text_asm, DisplayPartyMenu e retorno por carry. Verificar a restauração após cada tela. |
| R3 | `home/names.asm`, `data/moves/hm_moves.asm`, `engine/pokemon/bills_pc.asm` | Padrão repetido | IsMoveHM identifica golpes; KnowsHMMove não fornece vagas filtradas. |
| R4 | `engine/pokemon/learn_move.asm`, `engine/battle/misc.asm`, `constants/pokemon_data_constants.asm` | Padrão comparável | O menu de aprendizagem não aceita HMs e FormatMovesString tem quatro posições. O menu novo precisa de Cancel e mapa de vagas. |
| R5 | `home/money.asm`, `scripts/Daycare.asm`, `scripts/MtMoonPokecenter_2.asm` | Padrão repetido | Comparar BCD e subtrair com SubBCDPredef. Recarregar temporários antes do débito. |
| R6 | `home/window.asm`, `home/text_script.asm`, `home/yes_no.asm`, `docs/quality/lessons.md` | Regra explícita e exemplos locais | PrintText cria caixa; YesNoChoice usa buffer 1; preservar buffer 2 para a cena. A visibilidade exige teste em jogo. |
| R7 | `engine/battle/core.asm`, `ram/wram.asm`, `layout.link` | Inferência provisória | Conferir Struggle com zero golpes e espaço de RAM/ROM antes de escolher scratch e banco. |

## Prompt para o agente de implementação

Implemente o card 33 no checkout local de Pokémon Yellow. Leia AGENTS.md, a FAQ de janelas em docs/quality/lessons.md e docs/features/hm-remover/research.md. Execute git status --short antes de editar e preserve alterações existentes. Use o código Yellow local como autoridade.

### Comportamento

- Sara, a garota da casa de descanso central da Safari Zone, oferece remover um golpe HM por 1.000 Poké Dollars. Preserve os demais NPCs, warps e o código de Kavhsao, atualmente desativado.
- Ao falar com Sara, mostre a oferta e o preço e pergunte Sim/Não. Não encerra a conversa sem modificar dinheiro ou equipe. Sim abre a equipe do jogador. B volta ao diálogo de encerramento.
- Após A em um Pokémon, liste somente os golpes que ele conhece e que são HMs na lista local. Os cinco IDs são CUT, FLY, SURF, STRENGTH e FLASH. Preserve a ordem das vagas. Mostre Cancel como última opção, inclusive com quatro HMs. B equivale a Cancel.
- Se o Pokémon não conhecer HM, mostre uma mensagem visível e retorne à equipe. Cancel volta à equipe. O jogador pode selecionar outro Pokémon e repetir o serviço após uma remoção.
- A seleção de uma HM indica a intenção de removê-la. O preço já deve estar visível na oferta. Confira saldo e vaga antes da alteração. Com menos de 1.000, mostre mensagem de falta de dinheiro e mantenha golpe e saldo. Com saldo suficiente, remova somente a vaga escolhida, cobre exatamente 1.000 e mostre a confirmação. Volte à equipe para permitir outra operação. Cada remoção é cobrada separadamente.
- O card não define a remoção do último golpe. O plano propõe permitir a remoção e verificar a seleção de Struggle no motor com as quatro vagas vazias. Se encontrar uma incompatibilidade real, registre-a e resolva o caminho antes de concluir. Evite criar restrições para Pokémon sem base no pedido.

### Dados e transação

1. Use IsMoveHM ou a lista compartilhada em data/moves/hm_moves.asm. Guarde o índice real de cada vaga filtrada e a quantidade. A rotina IsMoveHM altera registradores; preserve os contadores necessários. Não confunda posição do menu com posição do golpe.
2. Verifique limites do índice da equipe e da vaga, e revalide o ID HM escolhido. Use PARTYMON_STRUCT_LENGTH e os offsets MON_MOVES e MON_PP. Desloque os golpes posteriores e seus bytes completos de PP, incluindo PP Ups. Zere a última vaga de golpe e PP. Preserve todos os demais dados.
3. O preço BCD é 00 10 00. Recarregue hMoney antes de HasEnoughMoney. Confira a direção do carry no código local. Para SubBCDPredef, prepare novamente o preço e os ponteiros conforme Daycare. Após validar o saldo, aplique a remoção e o débito sem menus ou saídas entre as duas operações. Cancelamento e saldo insuficiente saem antes de qualquer mutação.
4. Respeite os dados temporários usados pelos menus. Reserve apenas o scratch necessário depois de auditar as sobreposições em WRAM. Não dependa de wCurrentMenuItem ou wWhichPokemon após rotinas que os sobrescrevem. Persista o resultado pelo fluxo normal de save.

### Interface e bancos

1. Siga NameRatersHouse e Daycare para text_asm, PrintText, YesNoChoice e DisplayPartyMenu. Retorne de text_asm por TextScriptEnd. Preserve a seleção e o estado de animação conforme o contrato de cada chamada.
2. Implemente uma lista de até cinco linhas com cursor e Cancel. MoveSelectionMenu e FormatMovesString são referências visuais, mas seus contratos não filtram HMs nem reservam uma quinta linha. Use nomes de golpes existentes, mapeie linhas às vagas e calcule os limites de HandleMenuInput. Desenhe moldura e cursor inteiros dentro de 20×18 tiles.
3. Salve a cena no buffer 2 quando necessário. YesNoChoice usa o buffer 1. Restaure padrões de tiles, paleta, sprites e flags de atualização após cada menu conforme os exemplos locais. Confira que o buffer a restaurar não foi sobrescrito.
4. Trace DisplayTextID → DisplayTextIDInit → text_asm → PrintText → TextScriptEnd → CloseTextDisplay. Identifique quem cria a caixa e quem espera A/B em cada ramo. Use terminadores válidos para strings e scripts. Uma mensagem após menu deve redesenhar a caixa sobre a tela restaurada. Evite chamar CloseTextDisplay diretamente fora do contrato da pilha.
5. Prefira um handler em ROMX com chamada far a partir do script do mapa se o código crescer. Consulte layout.link e o mapa do link para escolher banco com espaço. Preserve ROM0, que tem pouca folga. Confira que os textos e seus ponteiros são acessados no banco correto.

### Verificação

- Inspecione o diff e confira todos os ramos de saída, offsets, PP e preço.
- Antes de compilar, selecione o save estável da raiz conforme AGENTS.md e preserve-o. Execute make yellow e make yellow_debug na raiz, mantenha logs e artefatos na raiz. Confira montagem, link e rgbfix de ambos.
- Prepare testes em cópia do save com Pokémon sem HM, com uma HM em cada posição e com quatro HMs. Inclua golpes comuns intercalados, PP reduzidos e PP Ups. Confira a ordem e os PP após excluir a primeira, a do meio e a última vaga.
- Teste saldo de 999, 1.000 e mais de 1.000. Confira o saldo exato e o golpe após sucesso. Teste Não, B e Cancel em cada menu. Confirme que nenhuma dessas saídas altera a equipe ou o saldo.
- Confira a visibilidade da oferta, pergunta, lista, mensagem sem HM, falta de dinheiro e sucesso. Teste retorno ao mapa, movimento e nova conversa. Com a última HM removida, entre em batalha e verifique o caminho de Struggle.
- Siga AGENTS.md para Emulicious e deixe SameBoy para o usuário. Relate separadamente inspeção, build e comportamento observado. Se não houver GUI disponível, registre os passos pendentes.

### Critérios de conclusão

A opção paga remove exclusivamente a HM escolhida da vaga correta e cobra uma vez. Todos os cancelamentos e a falta de dinheiro preservam os dados. Sara funciona na casa central e as demais interações permanecem intactas. Os dois builds concluem e o relatório registra a evidência real de gameplay ou sua ausência.
