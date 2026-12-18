# EvoYellow — pesquisa para integração

## Fontes e escopo

- [EvoYellow](https://github.com/longlostsoul/EvoYellow), revisão `fc39e58b79e7805480e5b92bda2ad33e937423ff`, clonada para inspeção em diretório temporário.
- Yellow local, revisão `9044e1c24ccf62574afec8ea954ac57c0aa28ded`. O diretório não rastreado `docs/gbc-data/` foi preservado.
- [LICENSE da EvoYellow](https://github.com/longlostsoul/EvoYellow/blob/fc39e58b79e7805480e5b92bda2ad33e937423ff/LICENSE) contém a Unlicense. A licença declara a dedicação dos direitos dos autores. Não comprova titularidade sobre material da Nintendo ou de terceiros. O [README](https://github.com/longlostsoul/EvoYellow/blob/fc39e58b79e7805480e5b92bda2ad33e937423ff/README.md) atribui a base gráfica à versão Gen 2 Sprites de Dannye. Verificar a procedência de cada asset antes de reutilizá-lo.
- Inspeção estática de código e arquivos gráficos. Nenhuma build ou execução em emulador foi realizada.

Os links externos abaixo apontam para a revisão examinada.

## 1. HUD de batalha

Em [engine/battle/core.asm](https://github.com/longlostsoul/EvoYellow/blob/fc39e58b79e7805480e5b92bda2ad33e937423ff/engine/battle/core.asm#L2101), `DrawPlayerHUDAndHPBar` limpa a região em (9,7), coloca os tiles do HUD, imprime o apelido de `wBattleMonNick` em (10,7), chama `PrintPlayerMonGender` e `PrintEXPBar`. Em seguida copia os dados de batalha, imprime status/nível e chama `DrawHP` em (10,9). A rotina inimiga começa em (0,0), centraliza o nome e desenha sua própria barra de HP.

[PrintEXPBar](https://github.com/longlostsoul/EvoYellow/blob/fc39e58b79e7805480e5b92bda2ad33e937423ff/engine/battle/core.asm#L8869) escreve oito tiles a partir de (17,11), usando o conjunto de tiles de preenchimento. `CalcEXPBarPixelLength` calcula a progressão entre os limiares de experiência do nível atual e do próximo, usando os dados da espécie e a EXP do integrante ativo. O sinalizador `wEXPBarKeepFullFlag` permite retornar a barra cheia. Os tiles do HUD ficam em [draw_hud_pokeball_gfx.asm](https://github.com/longlostsoul/EvoYellow/blob/fc39e58b79e7805480e5b92bda2ad33e937423ff/engine/battle/draw_hud_pokeball_gfx.asm#L124).

**Mapa local HUD** — `engine/battle/core.asm:1930`, `DrawPlayerExpGauge` e `DrawBattleExpGaugeFill` já implementam uma barra própria. O nome local passa por `CenterMonName`. A rotina local preserva áreas de trabalho compartilhadas durante o cálculo. Comparar geometria, nível 100, transformação e atualização após ganho de EXP antes de qualquer alteração. A EvoYellow também imprime símbolos de gênero do Pokémon, que dependem de seus dados e rotinas adicionais.

## 2. Personagem feminina

[engine/oak_speech.asm](https://github.com/longlostsoul/EvoYellow/blob/fc39e58b79e7805480e5b92bda2ad33e937423ff/engine/oak_speech.asm#L68) chama `BoyGirlChoice` e salva o índice em `wPlayerGender`. Em [home/overworld.asm](https://github.com/longlostsoul/EvoYellow/blob/fc39e58b79e7805480e5b92bda2ad33e937423ff/home/overworld.asm#L1811), `LoadWalkingPlayerSpriteGraphics` escolhe `RedSprite` ou `LeafSprite` e segue para a cópia comum de tiles. Os recursos estão em `gfx/sprites/leaf.png` e `leafcycling.png`. O registro `LeafSprite` está em [main.asm](https://github.com/longlostsoul/EvoYellow/blob/fc39e58b79e7805480e5b92bda2ad33e937423ff/main.asm#L197).

A frente usa `LeafPicFront` em `pic/trainer/leaf.png` e `LeafPicBack` usa `pic/trainer/leafb.png`. O carregador de batalha seleciona a imagem de costas em [engine/battle/core.asm](https://github.com/longlostsoul/EvoYellow/blob/fc39e58b79e7805480e5b92bda2ad33e937423ff/engine/battle/core.asm#L6695). A frente é usada na introdução, menu e Hall da Fama, com seleções em `engine/oak_speech.asm`, `engine/menu/start_sub_menus.asm` e `engine/hall_of_fame.asm`. A pesca tem seleção em `engine/overworld/player_animations.asm`.

**Mapa local personagem** — `home/overworld.asm:1720`, `gfx/player.asm`, `engine/battle/core.asm:6902`, introdução e menu são candidatos. A convenção observada é selecionar ponteiro e banco antes de reutilizar o carregador. Auditar bicicleta, surf, pesca, animações especiais, cartões, Hall da Fama e persistência em save. Validar bancos e formato dos gráficos na versão local. A presença de `leafcycling.png` por si só não prova uso em todos os estados.

## 3. Fluxo do Raichu

1. [data/evos_moves.asm](https://github.com/longlostsoul/EvoYellow/blob/fc39e58b79e7805480e5b92bda2ad33e937423ff/data/evos_moves.asm#L1634) define evolução por pedra e também `EV_LEVEL,16` para Pikachu. O comentário menciona felicidade, mas a entrada executável é por nível. A rotina genérica está em `engine/evos_moves.asm`.
2. [ItemUseEvoStone](https://github.com/longlostsoul/EvoYellow/blob/fc39e58b79e7805480e5b92bda2ad33e937423ff/engine/items/items.asm#L997) seleciona o integrante, marca evolução forçada e chama `TryEvolvingMon`. No Yellow local, `engine/items/item_effects.asm:881` recusa a pedra para o parceiro após verificar a evolução. Essa é a barreira direta a revisar.
3. [engine/pikachu_status.asm](https://github.com/longlostsoul/EvoYellow/blob/fc39e58b79e7805480e5b92bda2ad33e937423ff/engine/pikachu_status.asm#L645) aceita Pikachu e Raichu na verificação individual de OT/ID e nome. Outras rotinas nesse arquivo têm verificações de espécie e OT comentadas. `IsaPokemonInOurParty` substitui parte da identificação por uma checagem de HP, e `IsStarterRaichuInOurParty` aceita qualquer Raichu. Não usar essas rotinas como garantia de identidade do parceiro.
4. [engine/pikachu_movement.asm](https://github.com/longlostsoul/EvoYellow/blob/fc39e58b79e7805480e5b92bda2ad33e937423ff/engine/pikachu_movement.asm#L953) seleciona `RaichuSprite` e copia seus tiles para VRAM. O recurso é `gfx/sprites/raichu.png`, registrado em `engine/bank3f.asm` e `data/sprite_sets.asm`. A seleção do primeiro Pokémon e as verificações generalizadas diferem do sistema de parceiro fixo do Yellow local.
5. [engine/pikachu_emotions.asm](https://github.com/longlostsoul/EvoYellow/blob/fc39e58b79e7805480e5b92bda2ad33e937423ff/engine/pikachu_emotions.asm#L350) inclui Raichu em uma verificação de status. Em [data/pikachu_pic_animation.asm](https://github.com/longlostsoul/EvoYellow/blob/fc39e58b79e7805480e5b92bda2ad33e937423ff/data/pikachu_pic_animation.asm#L25), o carregamento de `RaichuSprite` está comentado e os scripts inspecionados continuam usando imagens do Pikachu. **Não foi encontrada seleção completa de gráficos de emoções do Raichu.** O README descreve especificamente gráficos do seguidor.
6. Os sprites de batalha do Raichu já existem no Yellow local em `gfx/pokemon/front/raichu.png` e `gfx/pokemon/back/raichub.png`. Eles não cobrem as poses do parceiro.

## Mapa Sherlock

| Área | Candidatos locais | Evidência e convenção | Incerteza |
|---|---|---|---|
| HUD | `engine/battle/core.asm`, `engine/battle/draw_hud_pokeball_gfx.asm` | Padrão repetido de tiles e coordenadas; implementação local de EXP própria | Resultado visual e compatibilidade dos símbolos de gênero |
| Personagem | `home/overworld.asm`, `gfx/player.asm`, carregadores de batalha e menus | Seleção por flag e ponteiros observada na EvoYellow | Inventário completo de estados e espaço de ROM |
| Evolução | `engine/items/item_effects.asm`, `data/pokemon/evos_moves.asm` | Regra local de recusa e tabela de evolução explícitas | Manter evolução apenas por pedra ou adicionar nível exige decisão |
| Identidade | `engine/pikachu/pikachu_status.asm`, `engine/pikachu/pikachu_follow.asm` | Comparação local de espécie, OT e nome repetida em chamadas | Colisões de identidade, PC, trocas e saves antigos |
| Emoções | `data/pikachu/`, `gfx/pikachu.asm`, `engine/pikachu/` | Scripts locais carregam imagem base e alterações de tiles | Arte adaptada completa ausente na evidência externa; revisar orçamento de bancos |

## Direção sugerida

Preservar o reconhecimento do parceiro local após a evolução, avaliar suas chamadas e manter as regras de vínculo. Selecionar gráficos por espécie do parceiro em vez de substituir globalmente o Pikachu. Adaptar cada pose e seus tiles de animação, além do overworld. Validar em jogo evolução, recusa ou consumo de item, caminhada, direção, emoções, status, PC, salvar/recarregar e batalha. Para personagem feminina, testar escolha inicial, caminhada, estados de transporte, introdução e telas de treinador. Para HUD, testar ganho de EXP, subida de nível e nível 100. Estes testes permanecem pendentes.
