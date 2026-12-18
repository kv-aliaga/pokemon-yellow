# Glossário de Pokémon Yellow

Termos usados nas investigações deste checkout. O código Yellow e a ROM do build examinado determinam endereços e comportamento; veja [as lições aprendidas](../quality/lessons.md) para casos concretos.

## Memória e endereços

| Termo | Significado neste projeto |
| --- | --- |
| PC | Contador de programa da CPU: endereço da próxima instrução. Compare o valor com a região de memória antes de atribuí-lo a um banco ROM. |
| SP | Ponteiro da pilha da CPU. O jogo o inicializa em `wStack`, mas uma rotina pode reutilizá-lo temporariamente; um valor final isolado não identifica a causa de um travamento. |
| ROM0 | Janela fixa da ROM em `$0000–$3FFF`. |
| ROMX / banco ROM selecionado | Janela comutável em `$4000–$7FFF`. O banco selecionado determina os bytes vistos nessa janela, não transforma um PC em RAM em endereço de ROM. |
| WRAM | RAM de trabalho em `$C000–$DFFF`; as variáveis `w*` são declaradas principalmente em `ram/wram.asm`. |
| Echo RAM | Espelho em `$E000–$FDFF` de `$C000–$DDFF`. Por exemplo, `$E450` espelha `$C450`. Executar bytes dessa região pode significar que dados foram usados como código. |
| SRAM | RAM persistente do cartucho, exposta em `$A000–$BFFF` por banco. O layout do save está em `ram/sram.asm`. |
| HRAM | RAM rápida em `$FF80–$FFFE`; variáveis `h*` são usadas por rotinas de baixo nível. |
| VRAM | Memória de vídeo em `$8000–$9FFF`. Distinta do buffer `wTileMap` em WRAM. |
| `wTileMap` | Buffer de IDs de tiles da tela em WRAM, declarado em `ram/wram.asm`. Não é o layout de blocos de um mapa em `maps/*.blk`. |
| `UNION` / `NEXTU` | Declarações que reutilizam o mesmo espaço de WRAM para finalidades diferentes. Um valor deixado por uma finalidade pode ser lido pela seguinte se o novo uso não inicializar seu campo. |

## Movimento e animação de batalha

| Termo | Significado neste projeto |
| --- | --- |
| Treinador que avista o jogador | Interação iniciada pela linha de visão e pelo movimento do NPC, sem pressionar A. O script de aproximação está em `engine/overworld/trainer_sight.asm`. |
| Treinador abordado com A | Interação iniciada pelo jogador ao falar com o NPC. É um caminho de entrada distinto da aproximação automática, embora ambos possam chegar ao mesmo envio de Pokémon. |
| `wNPCMovementDirections` | Buffer de comandos de movimento copiado por `MoveSprite_` em `home/pathfinding.asm`. Sobrepõe `wAnimationType` no layout de WRAM examinado no card #54. |
| `NPC_MOVEMENT_UP` | Comando de movimento para cima, definido em `constants/sprite_data_constants.asm`; vale `$40` no layout examinado no card #54. |
| `SendOutMon` | Rotina comum de envio do Pokémon do jogador em `engine/battle/core.asm`. O Pikachu inicial tem um ramo de entrada próprio; outros Pokémon usam `POOF_ANIM`. |
| `wAnimationID` / `POOF_ANIM` | `wAnimationID` seleciona a animação individual. `POOF_ANIM` é a animação de fumaça usada no envio regular; seu ID vem de `constants/move_constants.asm`. |
| `wAnimationType` | Seleciona o efeito genérico posterior à animação individual: zero significa nenhum efeito e 1–6 selecionam as seis entradas atuais de `AnimationTypePointerTable`. A declaração está em `ram/wram.asm`; os valores, em `constants/battle_anim_constants.asm`. |
| `PlayMoveAnimation` / `MoveAnimation` | Entrada de animação em `engine/battle/core.asm` e rotina de execução em `engine/battle/animations.asm`. Para animações regulares, `MoveAnimation` também chama o despacho do efeito genérico. |
| `AnimationTypePointerTable` / `jp hl` | Tabela de seis endereços de efeito e salto indireto em `engine/battle/animations.asm`. O índice precisa estar na faixa válida antes da leitura da tabela. |

## Artefatos e evidência

| Termo | Significado neste projeto |
| --- | --- |
| `.gbc` normal / debug | ROMs geradas pelos alvos `pokeyellow.gbc` e `pokeyellow_debug.gbc` do `Makefile`. Arquivos com o mesmo nome de builds diferentes podem conter bytes diferentes; identifique-os por hash. |
| `.sym` / `.map` | Saídas do linker com símbolos e organização de seções. Use-as como mapa da ROM somente após confirmar que pertencem ao build examinado. |
| `.sav` | Save persistente do jogo. Pode oferecer um ponto de partida anterior a uma batalha, mas posição, equipe e flags precisam ser conferidas na cópia usada. |
| `.sna` | Save state do BGB, com estado instantâneo de CPU e memória. Um state capturado depois do travamento mostra o ponto de parada, não a sequência anterior nem uma reprodução pré-batalha. |
| Trace | Registro ordenado de instruções executadas. Pode mostrar o desvio que levou ao travamento; confirme a origem da ROM e os bytes críticos antes de combinar trace, símbolos e fonte. |
| Sinal de falha / probe isolado | Checagem que dá vermelho para o mecanismo observado, como o índice fora da tabela. Um probe do despacho testa essa rotina, não a batalha completa. |
| Montagem / link / pós-processamento | Etapas de build executadas por `rgbasm`, `rgblink` e `rgbfix`; `rgbgfx` prepara gráficos quando necessário. A conclusão dessas etapas não demonstra comportamento em gameplay. |
| Verificação de gameplay | Execução observada da ROM em emulador ou hardware, incluindo animação e resposta do menu. Registre separadamente o cenário e o resultado; inspeção de fonte e build não substituem essa evidência. |
