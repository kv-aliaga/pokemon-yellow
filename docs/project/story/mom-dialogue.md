# Diálogos da mãe

A interação em Red's House mantém a introdução anterior ao starter e a sequência compartilhada de cura. Os textos ficam em [mom_dialogue.asm](../../../text/mom_dialogue.asm) para caber nos bancos ROM. O seletor está em [RedsHouse1F_2.asm](../../../scripts/RedsHouse1F_2.asm).

## Prioridade

A primeira condição satisfeita vence. A ordem é fixa mesmo quando o jogador obtém insígnias em outra sequência.

| Ordem | Condição | Fala |
|---:|---|---|
| 1 | Pokédex oficial completa e MissingNo. capturado | Coleção |
| 2 | Mewtwo registrado como possuído | Mewtwo |
| 3 | Vitória completa na Liga, `BIT_UNUSED_BEAT_ELITE_4` | Campeão |
| 4 | `EVENT_MOM_MEWTWO_ESCAPED` | Fuga de Mewtwo |
| 5 | Earth Badge | Giovanni em Viridian |
| 6 | Volcano Badge | Blaine |
| 7 | `EVENT_MOM_MANSION_RUINS` | Ruínas |
| 8 | `EVENT_BEAT_SILPH_CO_GIOVANNI` | Giovanni na Silph |
| 9 | `EVENT_MOM_SABRINA_SYNC` | Sabrina e Silph Sync |
| 10 | Marsh Badge | Sabrina |
| 11 | Soul Badge | Koga |
| 12 | `EVENT_BEAT_ROCKET_HIDEOUT_GIOVANNI` | Giovanni em Celadon |
| 13 | Rainbow Badge | Erika |
| 14 | Thunder Badge | Lt. Surge |
| 15 | `EVENT_MOM_SS_ANNE_GIOVANNI` | Giovanni no S.S. Anne |
| 16 | Cascade Badge | Misty |
| 17 | Visita a Cerulean | Cerulean |
| 18 | Boulder Badge | Brock |
| 19 | Starter recebido | Pikachu |
| 20 | Starter ainda não recebido | Introdução original, sem cura |

## Marcadores e integrações

Os bits novos em `constants/event_constants.asm` pertencem à área de eventos salva. A primeira entrada na Mansion após a vitória na Silph apresenta uma breve descoberta textual e grava a flag após a mensagem. O mapa mantém sua arte atual. A cena visual das ruínas e a saída de Giovanni ainda dependem do arco descrito na direção narrativa.

As flags de Giovanni no S.S. Anne, neutralização do Silph Sync por Sabrina e fuga de Mewtwo estão reservadas para as respectivas cenas. Os scripts atuais não encenam esses acontecimentos. Ao implementar cada cena, grave sua flag após a conclusão bem-sucedida. A vitória na insígnia de Sabrina continua disponível como fala alternativa.

Saves antigos mantêm os bits existentes. Para a Mansion, uma visita após carregar um save com a Silph concluída registra a descoberta. Os demais marcadores novos começam desligados em saves anteriores criados com esses bits livres. A captura de Mewtwo usa a Pokédex, pois o evento de encontro pode ser reiniciado.

**TODO — Kavhsao:** adicionar a fala quando existir um registro permanente da vitória definitiva. O POC reinicia `EVENT_BEAT_KAVHSAO_POC` ao interagir.

## Verificação

Consulte `tools/test_mom_dialogue.py` para os testes do seletor em PyBoy e a revisão das condições. A cura, a música e a despedida continuam no caminho compartilhado. Registre resultados de builds e limitações de execução junto ao relatório da alteração.

## Resultados

RGBDS 1.0.4 montou e linkou os dois alvos com `make DEBUG=1 pokeyellow.gbc pokeyellow_debug.gbc`. Os registros estão em [build/mom-dialogue](../../../build/mom-dialogue/). A ROM principal está na raiz com o save selecionado, idêntico ao save canônico de `build/saves/pokeyellow.sav`.

Os sete testes passaram nas duas ROMs em PyBoy. Eles exercitam o seletor compilado com RAM controlada, as prioridades, o limite da Pokédex, o registro único da descoberta, a cópia de dados principais para SRAM e a cura de HP/status. As chamadas de texto, áudio e transições foram interceptadas no teste de cura. A largura das linhas foi verificada estaticamente.

Para repetir após montar com `DEBUG=1`, use os símbolos correspondentes:

```bash
python3 tools/test_mom_dialogue.py --sym build/mom-dialogue/pokeyellow.sym
python3 tools/test_mom_dialogue.py --rom build/mom-dialogue/pokeyellow_debug.gbc
```

Os scripts exigem PyBoy e RGBDS no ambiente. Os arquivos de símbolos devem ser movidos para o domínio de build após cada montagem.

## Verificação visual pendente

Em uma cópia do save, entre em Red's House antes de receber Pikachu e converse com a mãe. Repita após receber o starter, obter insígnias em ordens diferentes e vencer Giovanni na Silph Co. Confira a fala da conquista de maior prioridade, a recuperação de uma equipe ferida e o retorno da música. Após vencer a Liga, volte à casa, capture Mewtwo e confira a mudança de fala. Salve e recarregue em cada etapa.

Após a vitória na Silph, entre na Mansion pela primeira vez e confirme a mensagem de descoberta. Volte a entrar para verificar que ela não se repete. A arte das ruínas depende do arco visual futuro. As cenas de Giovanni no S.S. Anne, neutralização do Silph Sync e fuga de Mewtwo também aguardam integração narrativa. Os testes injetam seus marcadores para verificar a seleção.

Com todas as entradas oficiais e MissingNo. capturado, confira a fala da coleção. Os testes de seleção não verificam a paginação na tela nem a sequência completa de jogo.
