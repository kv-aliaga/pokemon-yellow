# EXP por captura

Após uma captura selvagem comum confirmada, o jogo chama a mesma distribuição
de EXP usada após derrotar um oponente. A chamada ocorre antes de adicionar
o capturado à equipe ou ao PC. A seleção da bola e o nível do capturado são
preservados durante a distribuição. Falhas, batalhas de treinador, Safari e
fluxos especiais não acionam essa chamada.

A opção EXP SHARE controla os grupos conforme a distribuição existente.
O ganho de experiência de atributos mantém a regra dos combatentes.

## Verificação

`tools/test_capture_experience.py ROM SYM SAVE` executa em PyBoy os caminhos
de captura, derrota, bola falha, equipe cheia, PC cheio, nível máximo, ausência
de destinatários e EXP SHARE ligada. O teste usa uma cópia lógica do save
em memória, controla o resultado da bola falha e omite parte da interface e
do áudio. Compara a EXP de captura à de derrota e confere a divisão com
um reserva, a quantidade da bola, a espécie, a colocação na equipe ou PC e os
indicadores de visto e possuído da Pokédex. Nos casos de sucesso e derrota,
aguarda o retorno à exploração e confere a limpeza da batalha. Na falha ou
com o PC cheio, verifica que a batalha continua.
Também verifica a recusa de bolas contra treinadores e o caminho de captura
roteirizada com o tipo de batalha de treinamento de Pikachu aplicado no teste.
Ambos preservam a EXP e o comportamento de consumo correspondente.

Para testar visualmente, copie um save com uma equipe abaixo do nível 100.
Capture um selvagem comum e confira a EXP antes e depois. Repita contra
um oponente equivalente derrotado, com EXP SHARE desligado e ligado.
Teste uma bola que falha, equipe cheia e PC cheio. Confira a Pokédex e a
retomada da exploração. A validação visual em Emulicious e em SameBoy
permanece pendente.

Referência do jogo original consultada no repositório
[pret/pokeyellow](https://github.com/pret/pokeyellow/tree/b452f2ab07185075140061c5084ab866d5e4a794),
especialmente `engine/items/item_effects.asm` e
`engine/battle/experience.asm`.
