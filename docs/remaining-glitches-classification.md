# Classificação dos glitches restantes (#20)

Registro de decisão para a ROM internacional de Pokémon Yellow do fork.
O card [#20](https://trello.com/c/9WSHW8cw) pede classificação, sem alterações
na lógica da ROM. A referência upstream é
[pret/pokeyellow em b452f2ab07185075140061c5084ab866d5e4a794](https://github.com/pret/pokeyellow/tree/b452f2ab07185075140061c5084ab866d5e4a794).
As observações abaixo separam o código upstream, o fork e a execução.

## Relatos

| Relato | Fonte e versão | Evidência no código | PyBoy | Recomendação |
| --- | --- | --- | --- | --- |
| Pikachu off-screen / Pikawalk | [Bulbapedia](https://bulbapedia.bulbagarden.net/wiki/List_of_overworld_glitches_in_Generation_I#Pikachu_off-screen_glitches), Yellow. Eventos de Jigglypuff, Bill ou Clefairy; variantes também usam Glitch City e itens de glitch. | `engine/pikachu/pikachu_follow.asm`, `AppendPikachuFollowCommandToBuffer`, escreve sem limite no upstream. O fork em `a2bc781a` limita o índice e reconstrói a fila quando cheia. | **Reproduzido com pausa injetada** no teste de regressão #18. Normal e debug: índice máximo 15, zero escritas adjacentes, recuperação e save/reload válidos. Sem suprimir o retorno, a sessão com Jigglypuff não reproduziu a corrupção. Outras formas de sair da tela permanecem pendentes. | Preservar a proteção e consolidar a corrupção da fila em [#18](https://trello.com/c/cHHhERGH). Não atribuir automaticamente a mesma causa a todas as variantes. |
| Pokédex antes de recebê-la | [Bulbapedia](https://bulbapedia.bulbagarden.net/wiki/List_of_overworld_glitches_in_Generation_I#Pok%C3%A9dex_assumption_glitch), Yellow 1.0–1.3 segundo a fonte. Duas espécies registradas antes de entregar o pacote a Oak. | Pendente de análise. | Pendente. | Pendente. |
| Old Man / costa de Cinnabar | [Old man glitch](https://bulbapedia.bulbagarden.net/wiki/Old_man_glitch), relato conflitante com a listagem de [Fandom](https://glitches.fandom.com/wiki/Pokemon_Yellow). | Pendente de análise. | Pendente. | Pendente. |
| Mew glitch | [Mew glitch](https://bulbapedia.bulbagarden.net/wiki/Mew_glitch). Exploit de encontros de geração I. | Pendente de análise. | Pendente. | Pendente. |
| Glitch City | [Glitch City](https://bulbapedia.bulbagarden.net/wiki/Glitch_City). Exploit de transição de mapas da geração I. | Pendente de análise. | Pendente. | Pendente. |
| Atraso do Pikachu na torre | [Delayed Pikachu follow](https://bulbapedia.bulbagarden.net/wiki/List_of_overworld_glitches_in_Generation_I#Delayed_Pikachu_follow), Yellow. Entrar na zona purificada com Pikachu inicial desmaiado, pressionar B e andar duas vezes. | `scripts/PokemonTower5F.asm` cura ao entrar em (10,8), (11,8), (10,9), (11,9). `HealParty` restaura HP/PP e status. O fork `5482090f` acrescenta corrida com B e seguimento rápido; o upstream não tem esse ramo. | **Não reproduzido** na posição controlada. Em ambas as ROMs o seguidor mudou de posição no frame 12 com B, antes do segundo passo do jogador no frame 16. Sem B, frames 20 e 32. | Preservar a corrida e manter o relato separado da corrupção da fila. A sequência natural ainda pode precisar de investigação. |

## Evidência de execução do Pikachu

PyBoy 2.9, símbolos correspondentes e cópias em memória do save. ROM normal
SHA-256 `5d664c511e74e8303f22b15a3adef30f0a661be7afaf0a5c4a581007014cf8bc`;
debug `f6e4bee8719ed66e8dc376004213b02f9217f4a4b4d677a65b37dc437e8f4eae`;
save original `5520f780bbe8aa3d5aa4436fede5528f229db9fabba8fd936a692c0127b8c278`.
O teste `tools/test_pikawalk.py` usa Jigglypuff em Pewter e injeta uma
pausa no consumidor para alcançar o limite da fila. A versão sem a injeção
não reproduziu a corrupção durante a exploração. O teste de torre posiciona
uma cópia em (10,7), zera o HP do Pikachu inicial, entra na zona purificada,
avança o texto e compara andar com correr. As coordenadas do seguidor incluem
o deslocamento de quatro células do mapa. O save original permanece intacto.

```sh
python tools/test_pikawalk.py
python tools/test_pikawalk.py --rom pokeyellow_debug.gbc --sym pokeyellow_debug.sym
python tools/test_pikachu_tower.py
python tools/test_pikachu_tower.py --rom pokeyellow_debug.gbc --sym pokeyellow_debug.sym
```

## Fontes e decisões pendentes

As páginas de [glitches de geração I](https://bulbapedia.bulbagarden.net/wiki/List_of_glitches_in_Generation_I)
e [overworld](https://bulbapedia.bulbagarden.net/wiki/List_of_overworld_glitches_in_Generation_I)
são relatos comunitários. O acesso direto a [TCRF](https://tcrf.net/Bugs:Pok%C3%A9mon_Yellow)
e [Fandom](https://glitches.fandom.com/wiki/Pokemon_Yellow) retornou bloqueio
de acesso no navegador; os pontos não verificáveis nessas páginas exigem
corroboração no código e em gameplay.
