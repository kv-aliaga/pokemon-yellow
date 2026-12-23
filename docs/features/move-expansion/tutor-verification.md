# Revisão dos tutores de Kanto

A seção 2 de [learnset-proposal.md](learnset-proposal.md) contém os 16 serviços ativos, cada um em um mapa distinto. Os IDs históricos foram preservados. Cada ensino concluído custa ¥1000. A compatibilidade por espécie está em [tutor_moves.asm](../../../data/moves/tutor_moves.asm).

## Decisões da revisão

A seleção reserva os tutores para técnicas de função especial ou distribuição restrita. Os IDs abaixo foram retirados do serviço. Seus golpes continuam disponíveis pelos métodos registrados na proposta.

| IDs retirados | Golpes | Motivo |
|---|---|---|
| 01–06 | Quick Attack, Headbutt, Comet Punch, Slam, Fury Swipes, Hyper Fang | Ataques físicos comuns, já distribuídos por nível em suas famílias. Quick Attack conserva sua prioridade no aprendizado por nível. |
| 07–12 | Bubble, Aurora Beam, Waterfall, Mach Punch, Low Kick, Sonic Boom | Técnicas de nível já disponíveis às famílias relevantes. O tutor acrescentava pouco à progressão. |
| 13–17 | Thunder Punch, Thunder Fang, Bonemerang, Mud Sport, Screech | Cobertura ou utilidade já oferecida por nível. Bonemerang permanece associado à família de Cubone. |
| 20, 24, 25, 27 | Bug Bite, Extrasensory, Zen Headbutt, Ice Shard | Alternativas de combate com distribuição por nível suficiente para as famílias selecionadas. |
| 31, 32, 35, 38, 39, 41 | Dragon Breath, Twister, Crunch, Feint Attack, Night Slash, Fake Tears | Golpes já disponíveis por nível. Os serviços Dragon e Dark mantidos oferecem funções ou potência mais distintas. |
| 43–46, 48 | Dazzling Gleam, Charm, Fairy Wind, Draining Kiss, Baby Doll Eyes | Opções por nível. Moonblast e Play Rough preservam as opções Fairy ofensivas fortes nos tutores. |

Os motivos das 16 ofertas mantidas constam na seção 2 da proposta. Nenhuma oferta coincide com uma TM.

## Verificação estática

Execute `python3 tools/check_tutor_distribution.py` na raiz. O verificador compara a matriz com a proposta, os eventos e scripts ativos, os sprites, as coordenadas e os caminhos de terreno. Os resultados de inspeção estão em `tutor-map-inspection.json`. A análise não cobre todas as condições de eventos, movimentos de NPCs e regras de borda.

## Testes em jogo pendentes

Em uma cópia do save, visite os locais ativos da seção 2. Confira o nome do golpe antes da oferta, recuse e confira o retorno ao mapa. Aceite com uma espécie incompatível e depois com uma compatível. Confira os PP e o débito de ¥1000. Com quatro golpes, cancele a substituição e repita aceitando. Em Pewter Speech House, confirme que os personagens originais continuam presentes e que não há tutor de Quick Attack. Na Power Plant, recolha Reflect no ponto original e confira o sprite da Poké Bola. Salve e recarregue.

## Evidências da revisão

- `python3 tools/check_tutor_distribution.py` conferiu 16 ofertas, 40 linhas de compatibilidade e os caminhos de terreno.
- `make -j4 yellow` e `make -j4 yellow_debug` concluíram montagem e link na raiz. Os logs e símbolos estão em `build/tutor-review/`. O save canônico permaneceu com o mesmo checksum.
- Em ambos os ROMs, PyBoy verificou os 16 nomes na tilemap, a transação de ensino com rejeições e 13552 decisões de compatibilidade TM/HM e tutor. A interação visual com os NPCs continua pendente.
