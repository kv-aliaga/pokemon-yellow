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
python3 tools/move_expansion_save.py --sym build/move-expansion/pokeyellow-move-expansion.sym
python3 tools/move_expansion_save.py --sym build/move-expansion/pokeyellow-move-expansion.sym --verify
```

O gerador usa `build/saves/pokeyellow.sav` como base e grava `build/saves/move-expansion-test.sav` e `build/move-expansion/manifest.json`. A primeira box contém 19 Pokémon com 76 golpes novos. As demais contêm os golpes anteriores. Struggle é testado esgotando os PP disponíveis. O manifesto identifica box, posição, espécie e golpes.

O teste de rotinas requer PyBoy instalado.

```sh
python3 tools/test_move_expansion_runtime.py build/move-expansion/pokeyellow-move-expansion.gbc build/move-expansion/pokeyellow-move-expansion.sym
```

A inspeção estática verificou 241 golpes, 18 tipos com pelo menos oito golpes, aprendizado e cobertura do SAV. O build `yellow` completou a montagem e a ligação. O PyBoy executou rotinas de nomes, prioridades, animações selecionadas, poderes, clima, aprendizado, Spite e Encore com estados controlados. Esses testes não verificam visualmente cada animação ou todos os caminhos de batalha.

## Verificação manual

No SameBoy, copie a ROM e o SAV de testes para arquivos com o mesmo nome-base em uma pasta de teste. Abra a ROM, escolha Continue e retire Pokémon da primeira box pelo PC. Entre em uma batalha selvagem e selecione cada golpe. Confira nome, PP, animação e efeito. Para efeitos de campo, observe os turnos seguintes e trocas de Pokémon. Use as outras boxes para os golpes anteriores. Para Struggle, esgote os PP dos outros golpes e selecione a ação de batalha.

A verificação visual no Emulicious e os testes no SameBoy permanecem pendentes. Para usar o depurador do Emulicious, carregue também o arquivo .sym correspondente e acompanhe a execução dos efeitos no motor de batalha.
