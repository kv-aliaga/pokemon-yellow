# Plano de implementação — card 42, Move Relearner

## Objetivo e decisões confirmadas

Transformar **o cientista já existente da Safari Zone Center Rest House** no Move Relearner para qualquer Pokémon válido da equipe. O card [42 no Trello](https://trello.com/c/7PajXsTZ/42-task-add-a-move-reminder-in-the-move-deleters-house) define o conjunto de golpes como os pares de aprendizagem por nível da **espécie atual**, até o nível atual, ainda não conhecidos. O pedido atual fixa o NPC, a interface e o preço onde difere do card.

Fluxo aprovado:

1. O cientista pergunta se o jogador quer relembrar um golpe e informa a taxa de ¥1000. Não encerra a conversa antes de o jogador responder.
2. Ao aceitar, abre a seleção da equipe. A cancela ou B retorna sem cobrar. A seleção de golpes deve ser desenhada **sobre a tela da equipe**, e não sobre o overworld.
3. Ao confirmar um Pokémon, apresenta os golpes elegíveis de seu learnset por nível, com uma linha `CANCEL`. B equivale a cancelar. Se não houver nenhum, informa isso em texto visível e permite escolher outro Pokémon ou sair.
4. Ao escolher um golpe, se houver uma vaga vazia, ensina nessa vaga sem pedir substituição. Se as quatro vagas estiverem ocupadas, apresenta os quatro golpes atuais **mais `CANCEL`**. HMs aparecem, mas escolher um HM mostra uma recusa visível e volta à escolha; não altera golpes nem dinheiro.
5. Verifica ¥1000 antes da gravação. Saldo insuficiente mostra mensagem visível e encerra essa tentativa sem alterar golpe, PP ou dinheiro. Após aprender com sucesso, debita **uma vez** ¥1000. Cancelamento em qualquer etapa não cobra.
6. Após uma tentativa bem-sucedida, pode voltar à equipe para outro aprendizado, cada um com cobrança própria, ou encerrar pela opção de cancelamento.

O MEW nível 100 é apenas um cenário ilustrativo. Em `data/pokemon/evos_moves.asm`, ele tem TRANSFORM, MEGA_PUNCH, METRONOME e PSYCHIC_M nos níveis 10, 20, 30 e 40. Se já conhecer MEGA PUNCH, aparecem as três opções do exemplo; caso contrário, MEGA PUNCH também deve aparecer. O golpe inicial POUND não entra apenas por estar nos dados iniciais. Um golpe que também pode ser ensinado por TM continua elegível **se houver um par de aprendizagem por nível**; não se deve excluir IDs por compatibilidade com TM.

## Mapa local de evidências (cricket-sherlock)

| ID | Evidência no checkout | Força | Consequência para o trabalho |
| --- | --- | --- | --- |
| R1 | `AGENTS.md`, `docs/quality/lessons.md`, `docs/engineering/maps.md` | Regra explícita | Preservar estado prévio; conferir ciclo de janela/texto, mapa e cenários de gameplay; separar build de teste runtime. |
| R2 | `scripts/SafariZoneCenterRestHouse.asm` e `data/maps/objects/SafariZoneCenterRestHouse.asm` | Fonte direta | O cientista usa o segundo texto e está inicialmente em (1,4); Sara usa o primeiro. Alterar só o despacho do cientista, preservando objetos, warps e Sara. |
| R3 | `data/pokemon/evos_moves.asm`, `engine/pokemon/evos_moves.asm` | Fonte direta | Percorrer pares até o terminador, filtrar por nível e golpes conhecidos, usar a espécie atual e manter acesso ao banco ROMX enquanto lê os pares. |
| R4 | `engine/pokemon/learn_move.asm`, `home/list_menu.asm`, `constants/list_constants.asm` | Fonte direta | `LearnMove` grava antes de retornar e seu menu não tem linha Cancel; `MOVESLISTMENU` não é contrato completo. Criar fluxo local controlado, reaproveitando rotinas seguras de nome, PP e navegação. |
| R5 | `home/money.asm`, `scripts/Daycare.asm`, `engine/events/hm_remover.asm` | Padrão repetido | Usar BCD de ¥1000 (`00 10 00`), conferir carry de `HasEnoughMoney`, debitar só após gravação válida; não confiar em temporários de `wBuffer` depois de menus. |
| R6 | `scripts/NameRatersHouse.asm`, `home/text_script.asm`, `engine/menus/display_text_id_init.asm`, fluxos Surf/Repel | Padrão repetido | Respeitar a janela iniciada pelo `text_asm`, aguardar mensagens transitórias e redesenhar caixas após restaurar a tela. |
| R7 | Render de `maps/SafariZoneCenterRestHouse.blk` com GATE e colisão examinada | Inferência provisória | A rota desde o warp parece alcançar o cientista, mas `WALK, UP_DOWN` altera a posição; verificar interação no jogo. |

Cobertura: NPC e mapa, dados de golpes, rotina de aprendizagem, menus, cobrança, textos, bancos e WRAM. A [pesquisa detalhada](research.md) registra arquivos e linhas. Permanecem sem prova runtime a acessibilidade efetiva do NPC e a visibilidade de todas as telas; isso exige teste em emulador.

## Plano de ação

### 1. Preparação e escopo

- Rodar `git status --short` antes de editar. Tratar todas as modificações e arquivos não rastreados já existentes como trabalho do usuário. Ler o card 42, `AGENTS.md`, `docs/quality/lessons.md` e a pesquisa acima; não refazer nem substituir o serviço de Sara.
- Registrar o commit base e as alterações locais relevantes. Conferir `docs/project/spec.md` para compatibilidade com as espécies atuais do projeto.
- Inspecionar `docs/engineering/install.md`, `Makefile` e a existência de um `pokeyellow.sav` estável para este cenário antes de qualquer build. Sem save adequado, parar antes da compilação e registrar esse bloqueio de verificação.

### 2. Ligar o NPC ao serviço

- Trocar somente o texto/roteiro do cientista por um ponto de entrada `text_asm` que invoque a rotina do Move Relearner via `farcall` se ela ficar em outro banco, encerrando pelo caminho normal do script de texto.
- Colocar a rotina em banco ROMX com espaço suficiente, manter a etiqueta exportada conforme as convenções de `main.asm` e verificar o mapa de link quando houver build. Preservar text IDs, warps e sprite placement.
- Não presumir que HL retornado por `farcall GetMonLearnset` ainda aponta para os dados: percorrer os pares no banco correto ou copiar candidatos enquanto esse banco está mapeado.

### 3. Construir candidatos para qualquer Pokémon

- Capturar e validar índice `0 <= índice < wPartyCount`, espécie dentro de `EvosMovesPointerTable` e `MON_LEVEL` do mesmo membro da equipe. Evitar que seleção de menu, espécie de batalha ou nickname troquem a identidade do Pokémon durante a interação.
- Percorrer todos os pares `nível, golpe` depois dos dados de evolução até `db 0`. Aplicar `nível <= nível atual` individualmente; **não parar no primeiro nível alto**: Primeape tem THRASH nível 46 antes de SCREECH nível 45.
- Excluir golpes já presentes nas quatro vagas e IDs duplicados no learnset. Preservar a ordem de dados. Não agregar golpes de pré-evolução, golpes iniciais sem par de nível nem golpes disponíveis apenas por TM/HM.
- Dimensionar a lista para os dados atuais, que chegam a nove pares por espécie, com limite verificável e comportamento seguro se dados futuros excederem a capacidade. Um buffer temporário de menu não pode sobrepor escolhas que precisem sobreviver às chamadas seguintes.

### 4. Implementar as duas interfaces

- Primeira tela: nome do Pokémon escolhido, candidatos e `CANCEL`; navegação por A/B e cursor visível. Usar paginação/rolagem para até nove candidatos mais Cancel, mantendo Cancel alcançável e sem escrever fora da caixa.
- Segunda tela, somente com quatro vagas ocupadas: os quatro golpes atuais mais `CANCEL`. Mostrar HM como os demais; ao confirmar HM, mostrar aviso de que não pode ser esquecido e retornar à mesma escolha. Confirmar Cancel ou B volta sem mutação.
- Manter a tela da equipe como fundo quando o menu de golpes abrir, seguindo a separação de buffers adotada pelo serviço de Sara. Respeitar que `YesNoChoice` e `LearnMove` também usam buffer 1. Restaurar o fundo correto ao retroceder para a equipe e ao sair para o overworld.
- Textos devem caber e permanecer na tela até confirmação: comparar `PrintText`, `text_waitbutton`/texto de NPC e o ciclo das janelas de Surf e Repel. Para `PlaceString`, usar `@` literal; `text_end` sozinho não termina a string dessa rotina. Conferir visualmente cada mensagem após transições de menus.

### 5. Fazer a aprendizagem e cobrança como uma transação

- Determinar a vaga vazia ou a vaga escolhida. Revalidar Pokémon, golpe elegível, vaga e dinheiro imediatamente antes da escrita. Em saldo insuficiente, Cancel, HM ou falha de seleção, não modificar nem `MON_MOVES`, nem `MON_PP`, nem `wPlayerMoney`.
- Escrever o novo ID de golpe na vaga exata e seu PP base conforme a tabela de movimentos, sem herdar PP Ups da vaga antiga; preservar os demais IDs e PPs. Tomar `LearnMove` como referência para o cálculo e para o fluxo padrão, mas não chamá-lo cegamente porque ele grava antes de retornar e seu menu não mostra Cancel.
- Debitar ¥1000 em BCD somente depois de uma gravação bem-sucedida; jamais debitar duas vezes. Evitar chamadas que abram outra tela entre a validação e a mutação. Garantir que temporários críticos sobrevivem a rotinas que alteram `wBuffer`, `wCurrentMenuItem`, `wWhichPokemon` ou `hMoney`.

### 6. Verificar sem confundir níveis de evidência

- Fazer revisão estática do fluxo de bancos/WRAM, saídas por B/Cancel, limites de menu e localização do cientista. Examinar o diff para garantir que Sara e os arquivos preexistentes foram preservados.
- Só compilar com um `.sav` conhecido e estável na raiz para o mesmo cenário, conforme `AGENTS.md`; executar o target exato do `Makefile` na raiz e registrar ROM, `.sym`, `.map` e log correspondentes. Registrar separadamente sucesso de assembly/link e comportamento em jogo.
- Se houver Emulicious e skill `/computer-use`, carregar ROM e símbolos pela GUI e observar as telas. Caso contrário, declarar a limitação e passar passos reprodutíveis ao humano para SameBoy.
- Testar em jogo: Sim/Não; cancelar equipe, primeira lista e segunda lista; Pokémon sem candidatos; vaga vazia; quatro vagas; HM visível e recusado; saldo 999/1000/mais de 1000; cobrança uma vez; PP inicial; vários aprendizados; retorno ao overworld. Incluir MEW nível 100 e Primeape nível 45; testar uma lista longa para confirmar paginação e Cancel. Conferir nome, caixas, cursor, mensagem de saldo e acessibilidade do NPC na posição móvel.

## Prompt pronto para o agente de implementação

> Implemente o card 42 neste checkout de Pokémon Yellow. Use `docs/features/move-relearner/plan.md` e `docs/features/move-relearner/research.md` como especificação e evidência, e releia `AGENTS.md` e `docs/quality/lessons.md` antes de editar. Execute `git status --short` primeiro; preserve todas as alterações existentes, sobretudo Sara e seu serviço de HM.
>
> O cientista existente da Safari Zone Center Rest House deve oferecer Move Relearner para **qualquer Pokémon válido da equipe** por ¥1000 por golpe aprendido. Pergunte Sim/Não, abra a equipe, mostre uma lista rolável dos pares de learnset por nível da espécie atual com nível exigido menor ou igual ao nível atual e golpe ainda não conhecido, mais `CANCEL`. B cancela. Nunca inclua golpes apenas de TM/HM, golpes iniciais sem par de nível ou golpes da pré-evolução. Não exclua um golpe do learnset por ele também ter TM. Percorra até o terminador mesmo após encontrar um nível alto, pois Primeape está fora de ordem. Deduplique IDs.
>
> Se o Pokémon tiver vaga vazia, aprenda nessa vaga e cobre ¥1000 após sucesso. Com quatro vagas, mostre os quatro golpes atuais mais `CANCEL` para o jogador escolher qual esquecer. Mostre HMs, mas recuse a escolha de HM com mensagem visível e volte ao menu, sem cobrar. Qualquer cancelamento, saldo insuficiente ou ausência de candidatos deixa golpe, PP e dinheiro intocados. Verifique dinheiro antes de escrever; depois de gravar ID e PP base na vaga correta, debite exatamente uma vez. Preserve os outros golpes e PPs. Mantenha a seleção de golpe sobre a tela da equipe, não sobre o overworld.
>
> Audite o ciclo real das janelas de texto e menus: respostas e avisos precisam ficar visíveis, caixas não podem cortar linhas, cursor e `CANCEL` devem ser alcançáveis mesmo com nove candidatos. `PlaceString` precisa de terminador `@`. Controle o banco do learnset, o limite dos buffers e temporários de WRAM; não use sem adaptação `LearnMove` nem `MOVESLISTMENU`, cujos contratos não atendem à segunda lista com Cancel. Mantenha os objetos e warps do mapa.
>
> Faça os checks estáticos e, **somente se houver `pokeyellow.sav` estável para o cenário**, compile o target correto pela raiz. Registre target e resultado. Se Emulicious estiver disponível, siga a skill `/computer-use` para testar a interface; deixe SameBoy ao humano. Relate separadamente o que foi inspecionado, compilado e efetivamente observado em jogo. Entregue passos de reprodução para todos os casos da matriz de verificação acima.

## Estado desta entrega

Este arquivo é planejamento. A pesquisa leu fonte e renderizou o mapa estaticamente; **nenhum código do jogo foi alterado, nenhuma ROM foi compilada e nenhum comportamento em emulador foi afirmado** nesta etapa.
