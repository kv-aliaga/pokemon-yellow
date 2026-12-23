# Implementação e verificação

## Entregue

- A primeira conclusão da Liga ativa a progressão pós-jogo. Os sete líderes e Blue registram vitórias individuais. Uma conclusão posterior da Liga consulta os oito eventos, libera Kavhsao permanentemente quando completos e reinicia o ciclo. A Elite seleciona os times de rematch após a primeira Liga. Giovanni usa a forma Armored Mewtwo com os atributos Psychic/Steel, sprite frontal próprio e golpes documentados.
- Os times de líderes, Elite, Giovanni em Viridian e as três variantes de Blue usam tabelas explícitas em `data/trainers/story_teams.asm`. O carregador aplica níveis, espécies, golpes e PP. As políticas de itens da IA permanecem as existentes. Os documentos de equipes ainda tratam suas políticas específicas como propostas.
- Kavhsao fica em (8, 6), do lado de fora da entrada da Liga, à esquerda das portas. Os dois pilares indicados foram removidos do layout. A aproximação por (8, 7) e os warps (9, 5) e (10, 5) permanecem livres. A vitória e a entrega da pedra usam eventos distintos. A bolsa cheia permite nova tentativa.
- A Special Stone usa o fluxo de evolução com confirmação. A marca externa do inicial acompanha equipe, caixa e creche, com atualização em trocas de posição e compactação. O registro em SRAM tem assinatura, versão e checksum. Na ausência de registro válido, a migração procura um único candidato por espécie e OT. Ambiguidade deixa o inicial sem marca. A evolução usa os dados do indivíduo existente.
- O compositor usa os recursos de Raichu para o inicial evoluído. Há seleção de sprite de campo, paleta, voz e Surf. A entrada em batalha usa o fluxo normal de Raichu.

## Limitações

A cena narrativa de ruptura da armadura após dano letal permanece pendente na funcionalidade de Mewtwo. A forma de batalha usa o sprite traseiro normal de Mewtwo. O sprite frontal e os atributos específicos foram integrados para Giovanni, preservando Mewtwo normal nos outros encontros.

A migração de saves antigos não distingue indivíduos com espécie e OT iguais. Nessa situação não atribui a marca. As políticas específicas de itens por treinador e a cena de ruptura de Mewtwo permanecem fora desta implementação.

## Inspeção e builds

- Layout, blockset, tileset e eventos inspecionados conforme `docs/engineering/maps.md`. Render em `build/raichu/indigo-plateau.png` e relatório `build/raichu/indigo-map.json`. O teste `python3 tools/test_raichu_map.py` verificou os tiles da aproximação e dos warps contra a lista de colisão de Plateau. Resultado em `build/raichu/map-verification.log`. Isso verifica os dados estáticos, incluindo o acesso ao lado do objeto.
- `make yellow` e `make yellow_debug` concluíram montagem, link e fixação do cabeçalho. Logs em `build/raichu/yellow.log` e `build/raichu/yellow_debug.log`. A ROM principal está em `pokeyellow.gbc` e a debug em `build/raichu/pokeyellow_debug.gbc`, com símbolos e mapas correspondentes no mesmo diretório.
- O save estável selecionado foi `build/saves/pokeyellow.sav`. O arquivo `pokeyellow.sav` foi comparado com a origem após ambos os builds. SHA-256 de ambos: `5520f780bbe8aa3d5aa4436fede5528f229db9fabba8fd936a692c0127b8c278`. A origem permaneceu intacta.

## Testes em emulador programático

PyBoy executou rotinas da ROM normal e debug com seus respectivos símbolos. `tools/test_raichu.py` verificou 26 variantes de equipes compiladas, golpes e PP, cabeçalhos e descompressão de Armored Mewtwo, transferências entre equipe, caixa e creche, troca e remoção de indivíduos, gravação e leitura do registro em SRAM, recuperação ambígua, seleção de voz e Surf, ciclo da Liga, entrega com bolsa cheia e nova tentativa, confirmação, recusa, cancelamento e alvo inválido. O teste da evolução conferiu espécie, OT e DVs. Foram interceptadas partes da interface, áudio e animação para testar os fluxos de rotina.

`tools/test_raichu_graphics.py` verificou 62 headers por build, comparando os gráficos carregados pela rotina com os PNGs. A revisão visual da composição está em `build/raichu/reactions.png`. Resultados dos dois builds em `build/raichu/verification.log`.

A sessão não contou com a habilidade computer-use ou observação de uma sessão gráfica do Emulicious. Os testes de rotina não cobrem uma partida completa, apresentação de menus, áudio audível ou a renderização em tempo real. SameBoy fica para validação humana.

## Roteiro em jogo

1. Com o save selecionado, visite Indigo Plateau. Na entrada, aproxime-se de Kavhsao pela esquerda das portas. Confira os espaços dos dois pilares removidos, a colisão do NPC, o acesso aos dois warps e a conversa de espera.
2. Conclua a Liga pela primeira vez. Enfrente os sete líderes e Blue em Viridian. Confira que cada um fica indisponível depois da vitória. Conclua a Liga com um ciclo parcial e confira que os líderes voltam e Kavhsao continua indisponível.
3. Vença os oito líderes no mesmo ciclo e conclua a Liga. Volte a Indigo Plateau. Salve e recarregue para conferir a liberação permanente. Em uma tentativa, perca para Kavhsao e converse novamente. Em outra, vença com a bolsa cheia. Abra espaço, converse, receba uma pedra e confira que conversas posteriores não duplicam a entrega.
4. Use a pedra em outro Pikachu, em outro Raichu e no inicial. Recuse e cancele a confirmação. Confira a quantidade da pedra após cada tentativa. Aceite no inicial e confira evolução, golpes, Pokédex, stats e preservação de OT e DVs. Teste também a Thunder Stone.
5. Deposite e retire o inicial, troque a caixa ativa, use a creche e reordene a equipe. Salve, recarregue e confira a identidade. Compare com outro Pikachu ou Raichu do mesmo treinador. Ao soltar ou enviar o inicial por link, confira que nenhum recebido ganha a marca.
6. Caminhe nas quatro direções, converse com o seguidor, varie humor e status, durma, mude de mapa e use Surf com o inicial consciente e depois desmaiado. Confira as reações específicas de mapa e a entrada e retirada em batalha. Observe cores, alinhamento, voz e ausência de travamentos.

Use os símbolos correspondentes ao build ao investigar no Emulicious. Registre resultados visuais e de jogabilidade que ainda não foram observados.

## Correções de texto e evolução

- A explicação de Kavhsao usa linhas contínuas e espera antes da entrega. A entrega toca o efeito de item. O pedido de evolução usa o apelido do inicial.
- A animação usa a voz gravada do Pikachu inicial. O carregamento dos sprites do mapa seleciona Raichu para o seguidor após a evolução.
- A mãe reconhece a vitória contra Kavhsao e a evolução do inicial. Quando os dois eventos estão pendentes, a conversa reúne as duas mensagens.
- Os dois alvos foram recompilados. `tools/test_raichu_text_fix.py` verificou o apelido de dez caracteres no tilemap, a seleção de sprite e banco, os comandos de som e as três variantes da conversa. A interface e os sons foram interceptados no teste. Resultados em `build/raichu/text-fix-ui-verification.log`.
- O par `build/raichu/raichu-kavhsao-text-fix.gbc` e `build/raichu/raichu-kavhsao-text-fix.sav` está pronto para teste. O save foi carregado pelas rotinas da ROM. A validação auditiva e visual em tempo real continua pendente.
- O save anterior da raiz foi preservado em `build/saves/pokeyellow.before-raichu-text-fix-56e598ff63b0.sav`.

## Cura e ícone da equipe

- A mãe exibe uma caixa de confirmação da cura após sua última fala. A cura ocorre depois de fechar essa caixa.
- A mensagem de recebimento da Special Stone usa a espera final do diálogo, sem uma espera adicional explícita.
- Raichu usa uma entrada própria no ícone da equipe, com os quadros do sprite de campo.
- `make yellow` e `make yellow_debug` concluíram. Os testes de rotinas passaram em ambos os builds, incluindo a distinção dos ícones. Evidência em `build/raichu/party-text-verification.log`.
- O par atualizado para teste está em `build/raichu/raichu-kavhsao-party-fix.gbc` e `build/raichu/raichu-kavhsao-party-fix.sav`. O carregamento do save passou. A contagem de apertos e a aparência em tempo real ainda precisam de confirmação no emulador.
