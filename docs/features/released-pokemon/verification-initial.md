# Card 21 — Implementação e verificação

Registro histórico da versão de três slots. Para o layout atual, a migração e os testes de 100 registros, consulte [a verificação do banco ROM](bank-verification.md).

## Comportamento

A soltura ocorre exclusivamente em **Bill's PC / Someone's PC → Release**. O Pikachu inicial continua protegido. Após confirmação, o jogo registra espécie, nível final, apelido e rota antes de remover o Pokémon do box. Há três registros simultâneos. Quando estão cheios ou a localização não tem associação, a soltura é recusada e o Pokémon permanece no box.

Os registros ocupam 56 bytes antes reservados em `wMainData`, mantendo o tamanho e os offsets do save. A assinatura inicializa saves antigos sem registros. Ao carregar, o jogo valida os campos e limpa o índice transitório de batalha. Um novo jogo começa com os registros vazios.

O aumento é sorteado uniformemente entre 0 e 5 na soltura, com teto 100. Evoluções por nível são aplicadas quando o limiar é cruzado, inclusive em cadeia. Pedras são ignoradas. Cada evolução por troca elegível tem 25% de chance. O resultado fica gravado.

Em encontros de caminhada ou Surf na rota associada, há 10% de chance de substituir o encontro normal por um registro local, escolhido uniformemente. Pesca e eventos roteirizados mantêm seu fluxo. O registro permanece após fuga, derrota ou captura falha e é removido após armazenamento da captura. O apelido é mantido na equipe e no box.

A taxa efetiva de captura é reduzida à metade, com mínimo 1. Para taxa efetiva 1, há uma chance adicional de falha de 50%. A Master Ball mantém a garantia original.

## Locais

A tabela `ReleasedCenterRoutes` em [released_pokemon.asm](../../../engine/pokemon/released_pokemon.asm) associa cada Centro a uma rota. Para outros PCs, `ReleasedOutdoorRoutes` associa o mapa externo a uma rota próxima de um Centro. Em interiores, a referência é o último mapa externo de entrada. A associação é uma escolha de design quando há mais de uma rota próxima.

| Centro | Rota |
|---|---|
| Viridian | 1 |
| Pewter | 2 |
| Cerulean | 24 |
| Mt. Moon | 4 |
| Rock Tunnel | 10 |
| Vermilion | 11 |
| Celadon | 7 |
| Lavender | 8 |
| Fuchsia | 15 |
| Cinnabar | 21 |
| Saffron | 5 |

Foram renderizados os 11 Centros e as 11 rotas da tabela com `tools/render_map.py`, sem avisos do renderizador. Foram conferidos os eventos de warp de entrada dos Centros nos mapas externos e as tabelas de encontros de grama das rotas. Os previews ficam em `/tmp/card21-*.png`. A inspeção não comprova a navegação em jogo.

## Compilação

`make -j4 yellow yellow_debug` concluiu montagem, link e `rgbfix` para os dois targets. [Log](../../../build/card-21/pokeyellow-card-21-build.log).

- `pokeyellow.gbc` SHA-256 `d0186dbdd65ab7f4d2caed754bf7680f14f41ad75d27466e97e62acf4bae8f0f`
- `pokeyellow_debug.gbc` SHA-256 `58a73f836f6b9f34cd85dd96aee0baf1995c474fed16f9e67407a4633240826b`

O `pokeyellow.sav` selecionado tem checksum válido, seis integrantes na equipe e cinco no box. Está no Safari Zone Center Rest House e permite chegar ao Centro de Fuchsia. Permaneceu inalterado, SHA-256 `39eef974f07996c6225b9698dfd472bc60a2b134b7355583d3949b91a7972eaf`.

## Rotinas executadas

[tools/test_released_pokemon.py](../../../tools/test_released_pokemon.py) executa código da ROM normal em PyBoy 2.9 com RAM e sorteios controlados. Usa cópia temporária da ROM e descarta o estado do emulador. Execute na raiz com Python que tenha PyBoy 2.9 instalado.

```sh
python3 tools/test_released_pokemon.py
```

O [log](../../../build/card-21/pokeyellow-card-21-routine-tests.log) registra sucesso. Os casos cobrem ganhos 0–5, evolução em cadeia, pedra, teto 100, fronteira da chance de troca, lotação, mapa desconhecido, indivíduos iguais com apelidos distintos, seleção por rota, carregamento de inimigo repetido e estado Transform, seleção com Repel ativo e expirando, taxa efetiva, armazenamento na equipe e no box, remoção do registro, validação e save/load. A inicialização de novo jogo também foi exercitada. A decisão de captura foi executada com Poké Ball, Master Ball e taxa mínima, interrompendo a rotina antes da animação. As verificações de colisão e apresentação foram substituídas por retornos controlados nesses testes.

## Gameplay pendente

A skill `computer-use` e o Emulicious não estavam disponíveis neste ambiente. Os testes de rotinas usam PyBoy com estado injetado e não cobrem a interface completa. Para conferir em Emulicious ou no SameBoy pelo usuário, use uma cópia do save e a ROM gerada.

1. Saia do Safari Zone Center Rest House, vá ao Centro de Fuchsia e abra o PC. Deposite um Pokémon que não seja o Pikachu inicial. Escolha Release, cancele e confirme que ele permanece no box. Repita confirmando a soltura.
2. Saia de Fuchsia pela leste até a Route 15. Caminhe na grama até encontrar o indivíduo. Capture e confira o apelido e o nível. Repita com a equipe cheia para receber no box.
3. Em outra tentativa, fuja ou derrote o encontro. Confirme que ele continua disponível. Salve antes de reencontrá-lo, reinicie e repita.
4. Solte dois indivíduos com apelidos distintos e confirme que capturar um mantém o outro disponível. Preencha os três registros e verifique a recusa de uma quarta soltura.
5. Compare capturas com a mesma bola, HP e status. Confira também Master Ball, Repel, encontros comuns e batalhas roteirizadas. Para limites de evolução e sorteios, use os símbolos e o debugger do Emulicious quando disponível.
