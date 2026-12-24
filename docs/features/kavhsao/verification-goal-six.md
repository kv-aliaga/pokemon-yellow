# Verificação de Kavhsao e Raichu

A revisão da master após a PR #39 confirmou a presença do fluxo de evolução,
da identidade do inicial, da batalha e da entrega da Special Stone.

## Executado

- `make -B yellow yellow_debug` concluiu os dois alvos.
- `tools/test_raichu.py` passou nos dois builds em PyBoy. Verificou as equipes,
  golpes e PP, ciclos da Liga, liberação permanente, entrega única com retry
  de bolsa cheia, ramo de derrota sem recompensa, cancelamento e recusa da
  pedra, evolução e identidade em equipe, caixa, creche e SRAM.
- `tools/test_raichu_graphics.py` conferiu 62 cabeçalhos gráficos em cada build.
- `tools/test_raichu_map.py` conferiu colisão da aproximação e dos dois warps
  de Indigo Plateau.
- `tools/test_kavhsao_battle.py` passou nos dois builds em PyBoy. Uma batalha
  iniciada por teste percorreu os seis oponentes e chegou à vitória do treinador.
  O teste acelera o texto e zera o HP adversário a cada ataque, portanto não
  cobre a conversa inicial nem a sequência completa de desbloqueio e recompensa.
- `tools/test_kavhsao_interaction.py` passou nos dois builds. O teste entrou
  em Indigo Plateau, interagiu com o NPC pela direção e botão A, verificou a
  espera antes do desbloqueio, venceu os seis oponentes, tentou receber com
  a Bag cheia e recebeu uma pedra na tentativa seguinte. A segunda conversa
  não duplicou o item. O teste fornece a flag de desbloqueio e uma Bag cheia,
  e acelera texto e dano. A progressão da Liga foi
  verificada separadamente por `tools/test_raichu.py`.
- Com `KAVHSAO_SCREENSHOTS` apontando para um diretório, o teste de interação
  preserva a impressão de texto e grava quadros do mapa, espera, Bag cheia e
  recompensa. Os quadros de ambos os builds foram inspecionados no PyBoy.
  Nesta sessão estão em `build/goal-six/screens/kav-yellow/` e
  `build/goal-six/screens/kav-debug/`. Os quadros mostram o texto visível
  na tela, sem comprovar áudio ou animação em tempo real.
- `tools/test_kavhsao_progression.py` passou nos dois builds em uma sessão
  PyBoy por build. Partindo de uma Liga inicial já concluída, o teste venceu
  os oito líderes, a Elite Four e o campeão, executou a rotina do Hall da
  Fama, verificou a liberação e recebeu uma Special Stone de Kavhsao.
  O teste usa teleporte entre mapas e acelera texto e dano. Após a cena do
  campeão, entra no Hall da Fama pelo mapa e verifica o desbloqueio durante
  a execução do script. Depois seleciona a pedra na Bag, confirma a evolução
  do inicial pela interface e confere o consumo, OT e DVs. O percurso natural
  e a apresentação visual e sonora permanecem por verificar.
- O teste também comparou os 12 tiles carregados na VRAM com o sprite de
  campo de Raichu. `KAVHSAO_FOLLOWER_SCREENSHOTS` permite gravar quadros
  após a evolução e movimentos direcionais. Os quadros dos dois builds
  foram inspecionados em `build/goal-six/screens/follower-yellow/` e
  `build/goal-six/screens/follower-debug/`. O teste percorreu as quatro
  direções, orientou o jogador para o seguidor adjacente e confirmou a
  entrada na rotina de reação pela interação com A. A orientação é controlada
  pelo teste. A audição das vozes permanece pendente.
- O save canônico de seis Pokémon foi preservado. SHA-256
  `5520f780bbe8aa3d5aa4436fede5528f229db9fabba8fd936a692c0127b8c278`.

## Pendente

Os testes de rotina interceptam partes da interface, áudio e animação. A
sequência completa com os oito rematches, Liga, batalha, entrega e evolução
ainda requer observação em jogo. A skill computer-use para Emulicious não
estava disponível nesta sessão. O épico permanece aberto até essa validação.

O roteiro reproduzível está em [Raichu](../raichu/implementation.md#roteiro-em-jogo).
Use uma cópia do save forte, confira a indisponibilidade antes dos requisitos,
complete os oito rematches e a Liga, vença Kavhsao, teste bolsa cheia e retry,
e confirme a evolução e o seguidor após salvar e recarregar. Confira também
a derrota e uma segunda conversa sem nova recompensa. SameBoy fica para
verificação humana.
