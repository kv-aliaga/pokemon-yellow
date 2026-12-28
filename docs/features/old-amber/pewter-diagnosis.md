# Diagnóstico do Super Nerd em Pewter

Este relatório descreve o checkout local com alterações não publicadas. A master usada como base deste PR ainda não contém o rematch e os testes de `tests/museum/`. A reprodução exige a versão local registrada abaixo e os artefatos identificados.

## Resultado

Não reproduzi a quebra relatada com os artefatos locais. Em uma inicialização fria, o save raiz levou à fala final sem o prefixo observado nas amostras, à mensagem de HELIX FOSSIL, à inclusão do item e ao retorno ao mapa. Os três cenários preparados também passaram. O sintoma mais recente não foi descrito; a divergência com o SameBoy continua aberta.

A primeira diferença medida ocorre ao carregar Continue: o save raiz chegou a `(10,7)`, com o script do Museu em `03` e ambas as flags de escolha de Mt. Moon desligadas. O teste preparado começou em `(8,3)`, com script `00` e uma flag de escolha ligada. No percurso raiz, a seleção de recompensa usa apenas a flag HELIX e cai no ramo HELIX quando ela está desligada. Isso não prova a origem do relato nem qual fóssil o jogador escolheu.

## Identidade dos artefatos

Checkout local de Pokémon Yellow, HEAD `3fe37020c273bb814cfe7fceef2fb289be51f947`, remoto `kv-aliaga/pokemon-yellow`. Há alterações locais anteriores à investigação, inclusive em `scripts/Museum1F.asm`, `data/text/text_1.asm`, `engine/battle/core.asm`, Makefile e testes não rastreados. Nenhum código do jogo foi alterado nesta investigação.

| Arquivo | Bytes | SHA-256 |
| --- | ---: | --- |
| `pokeyellow.gbc` | 2097152 | `0a8c8da596af229132d08f1729e0f48f5f8e6da398af038ec5e78ea757c5ba8c` |
| `pokeyellow.sav` | 32768 | `ced3fc184a2a3835fa3ace866b18c3dcc66271902f3973bf6728a5f1d7499be7` |
| `build/pewter-story/pokeyellow.sym` | 876887 | `9638a8e7d64fa0e1ce93a28bb72cf5d664d01b9a3d998347681a8d257cf7284a` |
| `build/pewter-story/pokeyellow.map` | 1114983 | `a2c3747d5e0008ebdd25bd13a677311f7867d8eb7619757474e20eda10e5238e` |

O log `build/pewter-story/yellow.log` registra link e rgbfix de `pokeyellow.gbc`. Conferi os bytes da ROM nos símbolos críticos: `17:4127` chama `00:31d0` e `17:4135`; `26:4045` contém a comparação de mapa e classe de `_TrainerNameText`. Os hooks nesses símbolos executaram nas fronteiras esperadas. Isso sustenta a correspondência dos trechos usados; o log não contém hashes para provar a identidade integral da build. Não houve rebuild.

O checksum principal do save passou em `validate_checksum`, intervalo de offsets `9624..13602`, byte armazenado `13603 = 1b`. PyBoy recebeu os bytes por `BytesIO` e encerrou com `save=False`. O save canônico `build/saves/pokeyellow.sav` permaneceu fora dos testes (SHA-256 `5520f780bbe8aa3d5aa4436fede5528f229db9fabba8fd936a692c0127b8c278`).

## Reprodução executada

Python 3.12, PyBoy 2.9.1, janela null. O Python padrão não tinha PyBoy; criei um ambiente em `/tmp/pewter-py312`. A instalação pelo Python 3.15 falhou por ausência de `Python.h`. O teste lê o tilemap em WRAM, não pixels do SameBoy.

```sh
/tmp/pewter-py312/bin/python -m tests.museum.test_super_nerd_save pokeyellow.gbc build/pewter-story/pokeyellow.sym pokeyellow.sav
/tmp/pewter-py312/bin/python -m tests.museum.test_super_nerd_battle pokeyellow.gbc build/pewter-story/pokeyellow.sym pokeyellow.sav
```

Saída relevante:

```text
PASS: unchanged save, museum route, battle, reward and return to map
PASS: HELIX chosen, DOME delivered, full bag=False, overworld resumed
PASS: DOME chosen, HELIX delivered, full bag=False, overworld resumed
PASS: HELIX chosen, DOME delivered, full bag=True, overworld resumed
```

A inicialização usa o boot e Continue, sem carregar save state. No teste raiz: Start até o menu, A em Continue, A para confirmar; de `(10,7)`, cima quatro vezes, esquerda duas, cima e A. O teste controla a luta por botões e verifica texto, chamada de entrega e retorno. No teste preparado, a cópia altera as flags de ticket, Surge, escolha dos dois fósseis, vitória e entrega; define mapa, posição `(8,3)`, paridade dos blocos, ponteiro da vista, direção de movimento e scripts. Na mochila cheia injeta 101 entradas na SRAM de trabalho na entrada de GiveItem, restaura a mochila e tenta novamente. Essa não é uma campanha com mochila naturalmente cheia.

Os traces instrumentados estão em [percurso raiz](pewter-diagnostic-cold-trace.txt) e [cenários preparados](pewter-diagnostic-prepared-trace.txt). Foram obtidos repetindo os testes com hooks de entrada em rotinas executáveis e na instrução após cada call GiveItem; os campos FLAGS são lidos da WRAM. RAW_TILEMAP contém os 360 bytes de `wTileMap` em hexadecimal nas amostras; TILEMAP é uma decodificação parcial das linhas 14–16. O decodificador simplificado não expande todos os caracteres especiais. Hooks não foram instalados em dados de texto.

## Transição observada

No percurso raiz, `PrintEndBattleText` viu `wBattleResult=00`, `wIsInBattle=02`, mapa `34`, `wTrainerClass=08`, `wEngagedTrainerClass=36`, scripts `02/02` e banco de texto `17`. A amostra de fala contém “You've made your / point!” sem SUPER NERD na mesma caixa. O texto usa um glifo de contração que o decodificador parcial mostra como ponto médio. Não examinei cada frame de apresentação.

Em `Museum1FEndBattleScript`, `wIsInBattle=00`. Na entrada de `Museum1FGiveFossilReward`, o script global já era `00`, o do Museu ainda `02`, a vitória estava marcada e a entrega ainda não. `GiveItem` recebeu B=`2a` (HELIX); na volta F=`90` tinha carry ligado. A caixa “You received the / HELIX FOSSIL!” apareceu e o teste confirmou o item na mochila, a flag e o retorno ao mapa. Nos cenários preparados, B foi `29` para DOME ou `2a` para HELIX. Na falha por mochila cheia, F=`20` tinha carry desligado; apareceu o aviso, a flag de entrega ficou desligada e a segunda tentativa teve sucesso.

## Mapa de candidatos

| Área e símbolos | Evidência e força |
| --- | --- |
| `scripts/Museum1F.asm:108` e `:126`, `Museum1FSuperNerdText` | Regra explícita: exige Lt. Surge; usa a flag de escolha para configurar a equipe antes de TalkToTrainer. Sem vitória inicia luta; vitória sem entrega tenta novamente. |
| `scripts/Museum1F.asm:35`, `Museum1FEndBattleScript`, `Museum1FGiveFossilReward` | Regra explícita: encerra treinador, exige vitória e ausência de entrega, escolhe o fóssil oposto e só marca entrega após carry. Confirmado na execução descrita. |
| `home/trainers.asm:179`, `:334`, `:374`; `engine/battle/core.asm:985` | Regra explícita: EndTrainerBattle marca vitória salvo derrota; PrintEndBattleText salva/restaura banco e usa o texto salvo. SaveTrainerName usa wTrainerClass. A diferença entre classe e classe engajada foi observada. |
| `data/text/text_1.asm:16`, `_TrainerNameText` | Alteração local: omite prefixo para MUSEUM_1F e SUPER_NERD usando wTrainerClass. Evidência de código e bytes, mais amostra de tela; a condição abrange a classe no mapa inteiro. |
| `home/text.asm:49`, `:209`, `:322`, `:467`; `home/text_script.asm:87`; `macros/scripts/text.asm` | Regra explícita: @ termina PlaceString; prompt espera A/B e encerra a cadeia de caracteres; done encerra sem essa espera; text_end encerra comandos. text_asm executa código e pode retornar ao interpretador. O fechamento da janela também espera entrada em DisplayTextID. |
| `home/give.asm:1`, `engine/items/inventory.asm:7`, `engine/items/bag_storage.asm:47` | Regra explícita: GiveItem retorna carry no sucesso; a lista de trabalho fica em sBagWorking e o contador é espelhado. A cópia persistente da mochila ocorre no save. Sucesso e falha observados. |
| `scripts/MtMoonB2F.asm:531`, `:558` | Regra explícita: as interações dão o item e marcam a flag correspondente após sucesso. A ausência das duas flags no save raiz é observada, a origem é desconhecida. |
| `scripts/Museum1F_2.asm:146`, `data/maps/objects/Museum1F.asm:27` | Fluxo distinto: cientista dá dica de Old Amber; o objeto de exposição mantém índice próprio. Não é a recompensa do rematch. |

O render de `python3 -m tools.maps.render_map Museum1F --output /tmp/pewter-museum-diagnostic.png --grid --events` resolveu MUSEUM, layout `maps/Museum1F.blk`, blockset `gate.bst` e imagem `gate.png`, sem avisos. O Super Nerd está em `(8,2)`, voltado para baixo; a aproximação `(8,3)` foi alcançada e acionada no PyBoy. O render sozinho não simula colisão.

## Lacunas e próximos passos

Não há causa confirmada para a queixa atual. A seleção quando nenhuma flag de Mt. Moon existe merece investigação se esse for o save usado: reproduzir com ambas desligadas e comparar equipe e item com as duas escolhas válidas. Se a inconsistência for confirmada como causa, a menor correção candidata é tratar explicitamente esse estado na seleção de equipe e recompensa; acrescentar regressão com ambas desligadas. Não aplicar uma política de recuperação sem confirmar o estado real.

Se o jogador usa outra ROM ou um save state, comparar hashes e repetir via boot e Continue com a cópia exata do save. Se o problema for avanço de texto, registrar a sequência de A/B e a duração de cada pressão; comparar com os intervalos dos testes. Se o problema for falta de entrega, capturar flags, retorno de GiveItem e mochila antes/depois. Esses caminhos são hipóteses, não falhas observadas.

### Conferência no SameBoy

1. Preserve o save atual. Em uma cópia, carregue `pokeyellow.gbc` e `pokeyellow.sav` de mesmo nome pelo menu Continue, sem state.
2. Após vencer Lt. Surge, entre no Museu de Pewter. Fique em `(8,3)`, olhe para cima e pressione A diante do Super Nerd. Confirme cada página e vença a luta.
3. Observe a fala final, pressione A uma vez por página e confira a mensagem do fóssil, o item na mochila e a volta ao mapa. Com mochila cheia, libere espaço após o aviso e fale de novo.
4. Se divergir, envie uma gravação ou captura com a sequência de botões, o momento da falha, os arquivos ROM/save usados e se entrou por Continue ou state. Informe também o fóssil escolhido em Mt. Moon.

Não executei SameBoy nem verificação visual em hardware. O código do jogo e os saves foram preservados.
