# Classificação dos glitches restantes (#20)

Escopo da ROM internacional do fork. O [card #20](https://trello.com/c/9WSHW8cw)
pede classificação, sem alterações na lógica da ROM. A referência comparada é
[pret/pokeyellow, revisão b452f2ab07185075140061c5084ab866d5e4a794](https://github.com/pret/pokeyellow/tree/b452f2ab07185075140061c5084ab866d5e4a794).
Base do fork para comparação `b215257c4837c3f3261a989fca4c07e311fbcf1a`.
As classificações distinguem relato externo, código e execução.

## Classificação

| Relato | Fonte e versão | Evidência no código | PyBoy | Recomendação |
| --- | --- | --- | --- | --- |
| Pikachu fora da tela | [Bulbapedia](https://bulbapedia.bulbagarden.net/wiki/List_of_overworld_glitches_in_Generation_I#Pikachu_off-screen_glitches), Yellow. Eventos de Jigglypuff, Bill ou Clefairy; há variantes com Glitch City e itens de glitch. | `engine/pikachu/pikachu_follow.asm`, `AppendPikachuFollowCommandToBuffer`, escreve sem limite no upstream. O fork em `a2bc781a` limita o índice e reconstrói a fila quando cheia. | **Reproduzido com pausa injetada** no teste #18. Normal e debug: índice máximo 15, zero escritas adjacentes, recuperação e save/reload válidos. Sem a injeção, a exploração com Jigglypuff não reproduziu a corrupção. Outras variantes seguem pendentes. | Preservar a proteção e consolidar a corrupção da fila em [#18](https://trello.com/c/cHHhERGH). A mesma causa não está demonstrada para todas as variantes. |
| Pokédex antes de recebê-la | [Bulbapedia](https://bulbapedia.bulbagarden.net/wiki/List_of_overworld_glitches_in_Generation_I#Pok%C3%A9dex_assumption_glitch): Yellow 1.0–1.3; duas espécies registradas antes de entregar o pacote. Em Yellow internacional, o caminho não é acessível normalmente, pois o Pikachu inicial não evolui e não há troca antes da Pokédex. | `scripts/OaksLab.asm`, `OaksLabOak1Text`, consulta `wPokedexOwned` e encaminha para avaliação com pelo menos duas espécies. A condição também existe no upstream. | **Reproduzido o desvio em save sintético**. Com uma espécie, Oak segue para a verificação de itens; com duas, para a avaliação. A obtenção legítima da segunda espécie antes da Pokédex não foi reproduzida. | Preservar a condição herdada. Encerrar como inacessível no fluxo normal de Yellow, mantendo a ressalva para saves alterados. |
| Old Man / costa de Cinnabar | [Bulbapedia](https://bulbapedia.bulbagarden.net/wiki/Old_man_glitch): exploração de Red/Blue internacional, removida em todas as versões de Yellow. A listagem de [Fandom](https://glitches.fandom.com/wiki/Pokemon_Yellow) indicada no card não pôde ser conferida diretamente. | `data/wild/grass_water.asm` aponta Cinnabar para `NothingWildMons`. `engine/battle/wild_encounters.asm` testa o tile inferior esquerdo e só aceita água `$14`; a margem de Route 20 usa `$32`. O upstream tem a mesma seleção de tile. | **Não reproduzido** na margem em cópia posicionada de save. Com sorteio favorável forçado, margem `$32` recusou encontro; água `$14` na mesma rota iniciou encontro. | Encerrar como não aplicável ao Yellow para o glitch clássico. |
| Mew glitch | [Bulbapedia](https://bulbapedia.bulbagarden.net/wiki/Mew_bug), geração I, inclusive Yellow. Exige treinadores ainda não derrotados, saída por Fly ou Teleport no início do alcance e batalha intermediária apropriada. | `engine/overworld/trainer_sight.asm` e `home/trainers.asm` mantêm o fluxo de detecção e início de batalha do upstream. A geração do encontro usa estado de batalha; o Mew legítimo sob o caminhão é uma alteração independente documentada em [legendary-encounters.md](../encounters/legendaries.md). | **Pendente** para o fluxo completo. O save de equipe forte não é um cenário preparado com os dois treinadores disponíveis. | Preservar como exploração herdada por ora. Se houver decisão de design para restringir o acesso antecipado a Mew, abrir ticket próprio após reprodução. |
| Glitch City | [Bulbapedia](https://bulbapedia.bulbagarden.net/wiki/Glitch_City), geração I. A sequência da Zona Safari depende da sessão continuar após recusar a saída, salvar e reiniciar. | `engine/events/hidden_events/safari_game.asm` decrementa `wSafariSteps` e força warp ao acabar; `home/overworld.asm` chama a rotina sob `EVENT_IN_SAFARI_ZONE`. O fork adiciona `EVENT_SAFARI_UNLIMITED_MODE` e mudanças em `scripts/SafariZoneGate.asm` ao fluxo upstream. O evento de modo ilimitado precisa estar desligado para testar o caso clássico. | **Pendente** para a sequência completa. Falta um save de início de sessão Safari preparado para verificar a persistência e o warp. | Preservar o comportamento herdado enquanto a reprodução no fork estiver pendente. Se a decisão for impedir a saída com sessão ativa, tratar como decisão de design após verificar o fluxo. |
| Atraso do Pikachu na torre | [Delayed Pikachu follow](https://bulbapedia.bulbagarden.net/wiki/List_of_overworld_glitches_in_Generation_I#Delayed_Pikachu_follow), Yellow. Entrar na zona purificada com o inicial desmaiado, pressionar B e andar duas vezes. | `scripts/PokemonTower5F.asm` cura ao entrar em (10,8), (11,8), (10,9), (11,9). `HealParty` restaura HP/PP e status. O fork `5482090f` acrescenta corrida com B e seguimento rápido; o upstream não tem esse ramo. | **Não reproduzido** na posição controlada. Em ambas as ROMs o seguidor mudou de posição no frame 12 com B, antes do segundo passo do jogador no frame 16. Sem B, frames 20 e 32. | Preservar a corrida e manter o relato separado da corrupção da fila. A sequência natural ainda pode precisar de investigação. |

## Estado relevante para o glitch de Mew

`scripts/Route8.asm` e `scripts/Route25.asm` usam `CheckFightingMapTrainers`
e `DisplayEnemyTrainerTextAndStartBattle`. Em `engine/overworld/trainer_sight.asm`,
`TrainerEngage` verifica o alcance com `CheckSpriteCanSeePlayer` e chama
`EngageMapTrainer`. Em `home/trainers.asm`, esta última rotina copia os dados
do sprite para `wEngagedTrainerClass` e `wEngagedTrainerSet`.
`InitBattleEnemyParameters` copia a classe para `wCurOpponent` e o conjunto
para `wTrainerNo` quando se trata de um treinador.

Em `engine/battle/init_battle.asm`, `InitBattle` escolhe `InitOpponent` quando
`wCurOpponent` é diferente de zero. Em `engine/battle/wild_encounters.asm`,
`TryDoWildEncounter` normalmente obtém espécie e nível das tabelas de encontro
e grava `wEnemyMonSpecies2` e `wCurEnemyLevel`. O estado do adversário inclui
`wEnemyMonSpecial`, lido pela rotina de dano em `engine/battle/core.asm`.
A fonte externa relaciona a espécie do encontro indevido ao Special do último
adversário e o nível ao estágio de Attack. A inspeção dessas rotinas confirma
os pontos de estado envolvidos, porém ainda não demonstra a sequência completa
nem a reutilização desse estado no fork.

## Sequências para verificações pendentes

- **Mew**. Deixe o Gambler da Route 8 e o Youngster com Slowpoke da Route 25 sem derrota. Tenha Fly disponível. Na entrada subterrânea da Route 8, fique abaixo da porta, dê um passo para baixo e abra Start durante o movimento antes da reação do Gambler. Voe para Cerulean, caminhe até a Route 25 e deixe o Youngster andar pelo menos um passo até você. Vença, voe para Lavender e retorne à Route 8. Abra o menu Start pelo menos uma vez no trajeto e feche-o quando reaparecer na rota. Observe o encontro e registre espécie e nível. Recarregue o save anterior se a preparação falhar.
- **Glitch City**. Entre na Safari Zone com o modo ilimitado desligado. Tente sair imediatamente e responda não à pergunta de saída. Salve, reinicie e tente sair de novo. Se a pergunta for para entrar na Safari, responda não e saia pelo sul. Em uma rota sem warp 4, caminhe até o contador terminar, evitando interiores e cidades. Após o anúncio e o warp, saia pelo sul do portão. Registre se a posição de destino corresponde ao mapa esperado. Use uma cópia do save anterior para evitar perder o progresso.
- **Pikachu fora da tela**. Para as variantes ainda pendentes, teste Bill na Cape e Clefairy no Fan Club com o inicial ativo. Durante a interação, verifique se o seguidor fica parado e se a fila excede o limite. Registre separadamente qualquer variante dependente de Glitch City.
- **Torre**. Entre naturalmente na zona purificada com Pikachu inicial desmaiado e pressione B imediatamente ao terminar o texto. Observe os dois passos seguintes e a posição do seguidor. O teste controlado abaixo não mede todas as condições de entrada.

## Evidência de execução

PyBoy 2.9, símbolos correspondentes e cópias em memória do save. ROM normal
SHA-256 `5d664c511e74e8303f22b15a3adef30f0a661be7afaf0a5c4a581007014cf8bc`;
debug `f6e4bee8719ed66e8dc376004213b02f9217f4a4b4d677a65b37dc437e8f4eae`;
save original `5520f780bbe8aa3d5aa4436fede5528f229db9fabba8fd936a692c0127b8c278`.

O teste `tools/test_pikawalk.py` usa Jigglypuff em Pewter e injeta uma
pausa no consumidor para alcançar o limite da fila. Sem a injeção, a sessão
não reproduziu a corrupção. O teste da torre posiciona uma cópia em (10,7),
zera o HP do inicial, entra na zona e compara andar com correr. As coordenadas
do seguidor incluem o deslocamento de quatro células do mapa.

`tools/test_glitch_classification.py` carrega cópias posicionadas no
laboratório e na Route 20, envia entradas e observa os ramos executados.
No laboratório, o script mantém a cena de introdução concluída e altera
somente a contagem de espécies e a flag necessária. Na costa, força um
sorteio favorável no ponto de verificação e compara margem e água. São
testes controlados de gameplay com instrumentação, sem reproduzir a
progressão completa do jogo. Ambos os ROMs passaram.

```sh
python tools/test_pikawalk.py
python tools/test_pikawalk.py --rom pokeyellow_debug.gbc --sym pokeyellow_debug.sym
python tools/test_pikachu_tower.py
python tools/test_pikachu_tower.py --rom pokeyellow_debug.gbc --sym pokeyellow_debug.sym
python tools/test_glitch_classification.py
python tools/test_glitch_classification.py --rom pokeyellow_debug.gbc --sym pokeyellow_debug.sym
```

Os ROMs existentes foram identificados pelos hashes acima. Nenhum build foi
necessário para esta classificação, pois a lógica da ROM permaneceu intacta.
O save original permanece inalterado.

## Fontes e limites

As páginas de [glitches de geração I](https://bulbapedia.bulbagarden.net/wiki/List_of_glitches_in_Generation_I)
e [overworld](https://bulbapedia.bulbagarden.net/wiki/List_of_overworld_glitches_in_Generation_I)
são relatos comunitários. Os links específicos constam na tabela. O acesso
direto a [TCRF](https://tcrf.net/Bugs:Pok%C3%A9mon_Yellow) e
[Fandom](https://glitches.fandom.com/wiki/Pokemon_Yellow) retornou bloqueio
de acesso no navegador e HTTP 403 na tentativa direta. Seus detalhes não
foram verificados. A comparação de Cinnabar usa o código Yellow e o controle
positivo observado em PyBoy.
