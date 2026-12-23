# Implementação e verificação

## Escopo

A expansão adiciona 76 golpes aos 165 existentes. A categoria física ou especial segue o tipo no motor de Yellow. A tabela [moves-reviewed.csv](moves-reviewed.csv) registra os atributos e efeitos revisados. As referências externas de atributos são os dados do PokeAPI na revisão `acf7a9d3a061c6865648e8dc6ce970ae664962fc`.

O aprendizado distribui os novos golpes por nível, TM e tutor. Os scripts de animação reutilizam recursos de Yellow. Golpes que interagem com itens segurados seguem as limitações do sistema de itens do motor local.

## Organização

A tabela de golpes precede os efeitos e o aprendizado. A integração reúne esses componentes antes da geração do SAV e da verificação. O SAV de testes usa atribuições especiais de golpes para facilitar a cobertura.

## Verificação

Na raiz, com o toolchain descrito em [install.md](../../engineering/install.md) e o save canônico preservado, execute:

```sh
sha256sum -c build/move-expansion/canonical-save.sha256
make -j4 yellow
mkdir -p build/move-expansion
mv pokeyellow.sym build/move-expansion/pokeyellow-move-expansion.sym
mv pokeyellow.map build/move-expansion/pokeyellow-move-expansion.map
cp pokeyellow.gbc build/move-expansion/pokeyellow-move-expansion.gbc
python3 tools/check_move_expansion.py
python3 tools/check_move_learning.py
python3 tools/move_expansion_save.py
python3 tools/move_expansion_save.py --verify
if [ -e pokeyellow.sav ]; then
  backup=$(mktemp build/saves/pokeyellow.before-rebuild.XXXXXX.sav)
  cp -p pokeyellow.sav "$backup"
fi
cp build/saves/move-expansion-test.sav pokeyellow.sav
cmp build/saves/move-expansion-test.sav pokeyellow.sav
test -s pokeyellow.gbc
```

O gerador usa `build/saves/pokeyellow.sav` como base e grava `build/saves/move-expansion-test.sav` e `build/move-expansion/manifest.json`. A primeira box contém 19 Pokémon com 76 golpes novos. As demais contêm os golpes anteriores. Struggle é testado esgotando os PP disponíveis. O manifesto identifica box, posição, espécie, apelido e golpes. Os Pokémon recebem apelidos únicos no formato MOVETEST01, respeitando o limite de 10 caracteres de Yellow. A equipe inicial continua com suas espécies e golpes e recebe a numeração seguinte.

O teste de rotinas requer PyBoy instalado.

```sh
python3 tools/test_move_expansion_runtime.py build/move-expansion/pokeyellow-move-expansion.gbc build/move-expansion/pokeyellow-move-expansion.sym
```

A inspeção estática verificou 241 golpes, 18 tipos com pelo menos oito golpes, aprendizado e cobertura do SAV. O build `yellow` completou a montagem e a ligação. O PyBoy executou rotinas de nomes, prioridades, animações selecionadas, poderes, clima, aprendizado de TMs e tutores para as 151 espécies, Twister contra Fly e Dig, Spite e Encore com estados controlados. Esses testes não verificam visualmente cada animação ou todos os caminhos de batalha.

## Verificação manual

No SameBoy, copie a ROM e o SAV de testes para arquivos com o mesmo nome-base em uma pasta de teste. Abra a ROM, escolha Continue e retire Pokémon da primeira box pelo PC. Entre em uma batalha selvagem e selecione cada golpe. Confira nome, PP, animação e efeito. Para efeitos de campo, observe os turnos seguintes e trocas de Pokémon. Use as outras boxes para os golpes anteriores. Para Struggle, esgote os PP dos outros golpes e selecione a ação de batalha.

A verificação visual no Emulicious e os testes no SameBoy permanecem pendentes. Para usar o depurador do Emulicious, carregue também o arquivo .sym correspondente e acompanhe a execução dos efeitos no motor de batalha.

## Teste automatizado em batalha

O teste carrega o SAV de expansão em PyBoy e executa cada golpe pelo motor de batalha. O alvo recebe HP e atributos elevados para evitar que um nocaute impeça observar efeitos. O teste preserva o SAV de entrada.

```sh
python3 tools/test_move_expansion_battles.py
python3 tools/test_move_expansion_battles.py --controlled --report build/move-expansion/battle-controlled-results.json
```

O modo controlado força acertos e efeitos secundários para verificar os caminhos de sucesso. Na versão testada, os 76 golpes concluíram a execução, consumiram um PP e solicitaram a animação correspondente. Foram observados dano ou alterações de estado esperadas, incluindo condições específicas para os golpes com efeitos secundários. O modo normal também percorre os 76 golpes e registra as tentativas que erraram.

Os relatórios ficam em `build/move-expansion/`. O teste observa chamadas de animação e estados em memória. A opção `--capture-dir build/move-expansion/frames` habilita áudio e captura quadros renderizados. O [registro por golpe](battle-verification.csv) reúne os resultados da execução controlada sobre a ROM SHA-256 `6bb2ef54921cd41d788a0367c2b1bd32aacb11b92761139e0f06902f36b084d6`. Foram observados os 76 IDs de animação esperados em `PlayAnimation`, comandos de som durante as animações, atividade no buffer de áudio e quadros distintos da área de batalha. As folhas de contato ficam em `build/move-expansion/frames/`.

O teste verifica dano para ataques e alterações de estado para efeitos secundários e golpes de status. Há verificações específicas para recuperação, múltiplos acertos, telas, duração de Outrage e fuga por Dragon Tail. A cura de Draining Kiss é comparada a 75% do dano. O seletor de Dragon Tail também foi exercitado com posições ativas e desmaiadas. Os acertos e efeitos secundários são forçados no modo controlado. A qualidade sonora percebida, cada quadro visual, as probabilidades naturais e todas as combinações de alvos e turnos continuam sujeitos a verificação adicional.

Também passaram as regressões de efetividade de tipos, Counter em batalha e em link simulado, e animação de envio. O teste de rotinas compara os dados compilados dos 76 golpes com a tabela revisada e resolve os learnsets das 151 espécies pelo código do ROM.
