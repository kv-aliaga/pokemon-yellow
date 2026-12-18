# Verificação da transição de batalha (#17)

## Causa e correção

Em `GetBattleTransitionID_CompareLevels`, a versão anterior avançava por
estruturas de 44 bytes até encontrar HP diferente de zero, sem consultar
`wPartyCount`. Na abertura, Oak captura Pikachu quando a equipe ainda está
vazia. Com os bytes intermediários zerados, a busca chegava a
`wRivalName + 6` e interpretava o conteúdo como HP e nível. O teste de rotina
com memória controlada registrou 12 leituras antes de parar.

A rotina agora verifica a contagem antes de ler HP e limita a busca à
quantidade de membros, com teto de seis. Sem membro consciente, limpa o bit
de inimigo mais forte e define a direção interna da espiral para 1. Na
abertura, isso seleciona `BattleTransition_DoubleCircle`. A rotina mantém
BC, usado como índice da tabela, e conserva a comparação de níveis para
membros conscientes.

## Evidências

- Base: `4971703e`. ROM normal anterior SHA-256
  `5d664c511e74e8303f22b15a3adef30f0a661be7afaf0a5c4a581007014cf8bc`.
- Normal corrigida SHA-256
  `dfcf2534ba6ed803416f74540588a545b5789c2a0341d80613fbceb203bf47ab`.
- Debug corrigida SHA-256
  `46f9b41863ae3be381482d82c59ddfc0dbeeac83fc2863aa9b416fc15002fd01`.
- Save estável `pokeyellow.sav` SHA-256
  `5520f780bbe8aa3d5aa4436fede5528f229db9fabba8fd936a692c0127b8c278`.
  Checksum SRAM válido, seis Pokémon. O arquivo permaneceu inalterado.

Na raiz, `make -B pokeyellow.gbc DEBUG=1` e
`make -B pokeyellow_debug.gbc DEBUG=1` concluíram montagem, link e
`rgbfix`. Logs `pokeyellow-card17-{normal,debug}-build.log`.

### Testes de rotina

`tools/test_battle_transition.py` usa PyBoy com memória controlada e
registra HL em cada leitura de HP. Na base, o teste de equipe vazia falhou.
Nas ROMs corrigidas, verificou zero leituras para equipe vazia, independência
do nome, segundo membro consciente, limite da comparação de níveis, equipe
inteira desmaiada e contagem inválida limitada a seis. Também verificou
preservação de B. Logs `pokeyellow-card17-{normal,debug}-routine.log` e
`pokeyellow-card17-routine-red.log`.

### Gameplay

`tools/test_opening_transition.py` inicia uma partida nova pela interface,
seleciona BLUE, GARY e JOHN ou digita nomes personalizados de 1, 3 e 5
caracteres, percorre a casa e Pallet e observa a captura de Oak. Confere o
nome gravado, a equipe vazia, a animação, a ausência de leituras de HP e o
início da batalha. Na ROM anterior, o nome personalizado de três letras
selecionou `BattleTransition_Circle` e falhou. Nas ROMs corrigidas, todas
as escolhas testadas selecionaram `BattleTransition_DoubleCircle`.
A seleção independe de qualquer nome porque o caminho de equipe vazia
retorna antes da leitura de HP.

`tools/test_transition_battle_flow.py` usa cópias em memória do save para
entrar em um encontro na Route 1 e enfrentar um treinador na Route 3.
Atingiu o menu de batalha com `DoubleCircle` e `Spiral`, respectivamente,
em ambas as ROMs. Logs `pokeyellow-card17-{normal,debug}-flow.log`,
`pokeyellow-card17-{normal,debug}-opening.log` e
`pokeyellow-card17-opening-red.log`.

Para repetir com PyBoy 2.9, execute na raiz

```sh
python tools/test_battle_transition.py
python tools/test_transition_battle_flow.py
python tools/test_opening_transition.py
python tools/test_battle_transition.py --rom pokeyellow_debug.gbc --sym pokeyellow_debug.sym
python tools/test_transition_battle_flow.py --rom pokeyellow_debug.gbc --sym pokeyellow_debug.sym
python tools/test_opening_transition.py --rom pokeyellow_debug.gbc --sym pokeyellow_debug.sym
```

A abertura foi observada por entradas automatizadas e hooks do emulador.
Os testes de rotina usam estados sintéticos. Os testes de batalha usam
posições preparadas em cópias do save. Não houve teste em hardware ou SameBoy.
