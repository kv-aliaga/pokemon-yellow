# Verificação da entrada de Options (#16)

## Causa e correção

Ao selecionar Options pelo menu Start com A e uma direção no mesmo frame,
`HandleMenuInput` deixa a combinação em `hJoy5`. Antes da primeira
iteração de `DisplayOptionMenu_`, `InitOptionsMenu` chama os handlers
de cada linha por meio de `GetOptionPointer`. Esses handlers consultam
`hJoy5` e alteram as opções durante o desenho.

A entrada agora chama `JoypadLowSensitivity` para consumir a seleção e
zera `hJoy5` antes de desenhar. A rotina também consome uma direção
recém-pressionada na entrada. O loop seguinte mantém a leitura normal.

## Evidências

PyBoy 2.9, ROM normal anterior SHA-256
`dfcf2534ba6ed803416f74540588a545b5789c2a0341d80613fbceb203bf47ab`.
Na cópia do save, o menu Start foi aberto e Options selecionado com A+direção.
O teste falhou nas duas direções. Antes da inicialização, `wOptions` era
`08` e `wPrinterSettings` era `40`. No primeiro loop, esquerda produziu
`F5/20` e direita `D1/60`. Os valores estão em hexadecimal.

| Entrada | Antes | Depois |
| --- | --- | --- |
| Esquerda | ![Antes, esquerda](../images/options16-before-left.png) | ![Depois, esquerda](../images/options16-after-left.png) |
| Direita | ![Antes, direita](../images/options16-before-right.png) | ![Depois, direita](../images/options16-after-right.png) |

As imagens foram capturadas pelo PyBoy após abrir o menu. O teste também
lê os tiles de tela e verifica o texto de velocidade contra o valor em memória.

As ROMs corrigidas passaram os testes de entrada física, abertura com direção
recém-pressionada injetada em `hJoyInput`, direção mantida por mais de
120 frames, navegação esquerda/direita e saída/reabertura. O teste de
entrada injetada exercita uma condição de fronteira adicional e não substitui
a seleção pelo menu real.

Na entrada normal pelo Start, `hJoy7=0`: segurar a direção causou uma
mudança. No modo controlado `hJoy7=1`, a repetição gerou 16 mudanças no
intervalo testado, tanto na base limpa quanto na correção. A saída e reabertura
preservaram os valores. Nenhuma alteração foi gravada no save original.

## Builds e reprodução

Na raiz, `make -B pokeyellow.gbc DEBUG=1` e
`make -B pokeyellow_debug.gbc DEBUG=1` concluíram montagem, link e
`rgbfix`. SHA-256 normal
`c1ced1c7ba70c6424d30e991cb4238fbb1e384908049ae187d5001e04dd7c27e`.
SHA-256 debug
`5871295825085b0b2561dd26a477dcbf836f10d05b6b6452b89e035b2f65e8e3`.
Logs `pokeyellow-card16-{normal,debug}-build.log`. As oito execuções
PyBoy finais passaram. Logs `pokeyellow-card16-{normal,debug}-{physical,entry,held,repeat}.log`
e `pokeyellow-card16-red.log`, `pokeyellow-card16-red-right.log` para a falha
na base. Save estável com checksum válido, seis Pokémon,
SHA-256 `5520f780bbe8aa3d5aa4436fede5528f229db9fabba8fd936a692c0127b8c278`.

```sh
python tools/test_options_direction.py
python tools/test_options_direction.py --clean --inject-entry
python tools/test_options_direction.py --hold-opening
python tools/test_options_direction.py --clean --repeat-mode
python tools/test_options_direction.py --rom pokeyellow_debug.gbc --sym pokeyellow_debug.sym
```

O teste usa cópia em memória de `pokeyellow.sav`. `--screenshots DIRETORIO`
salva imagens. `--repeat-mode` ativa `hJoy7` no ponto de entrada para
verificar a repetição desse modo. `--inject-entry` simula uma direção
recém-amostrada no limite de entrada. A navegação normal usa entradas do
emulador pelo menu Start. Hardware e SameBoy não foram testados.
