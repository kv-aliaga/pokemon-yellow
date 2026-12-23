# Lições aprendidas: Pokémon Yellow

Este FAQ registra falhas e limites de verificação observados neste checkout de Pokémon Yellow. As entradas sobre Repel começaram no card [#27 — Reuse Repel when its effect expires](https://trello.com/c/Q9hpeucy/27-task-reuse-repel-when-its-effect-expires); as entradas posteriores identificam seus próprios casos. Use [o glossário](../engineering/glossary.md) para os termos de memória, fluxo e artefatos.

## FAQ: por que a caixa mostrou caracteres incorretos?

### Sintoma observado

Depois da expiração do Repel, a caixa inferior deveria perguntar `Use another REPEL?`. A captura do jogador mostrou o aviso e a pergunta misturados, com texto residual e caracteres gráficos no lugar de letras. A primeira tentativa de simplificar o texto não corrigiu o problema. Uma tentativa de limpar a caixa também não identificou a origem.

Foi criada uma instrumentação temporária para copiar a região de tilemap da caixa para o canto superior da tela. No teste conduzido pelo jogador, o espelho e a caixa apresentaram a mesma corrupção. Isso localizou o defeito no conteúdo já escrito no tilemap, antes de a resposta Sim/Não ser escolhida; portanto, o menu não era a origem primária dos caracteres inválidos.

### Causa confirmada no interpretador Yellow

`PlaceString` em `home/text.asm` percorre os bytes da string até encontrar o caractere literal `@`. Esse caractere encerra o conteúdo que está sendo desenhado. Já `text_end`, definido em `macros/scripts/text.asm`, emite o comando externo `TX_END` (`$50`): ele encerra o script interpretado, não substitui o terminador da string consumida por `PlaceString`.

As mensagens locais foram escritas em formato de script com `text`, `line` e `text_end`, mas sem o `@` no final do último segmento. Como consequência, `PlaceString` continuou lendo os bytes seguintes na ROM como se fossem caracteres. O mesmo mecanismo explica tanto a mistura com texto vizinho quanto os símbolos corrompidos. A montagem e a linkedição aceitam esses bytes; uma build bem-sucedida não valida esse contrato semântico.

### Correção e evidência disponível

O terminador literal foi acrescentado ao fim das duas strings locais de Repel: `REPEL?@` e `wore off.@`. A build normal e a build debug foram concluídas após a alteração. A build debug continha um espelho de tilemap temporário para diagnóstico.

O defeito foi observado antes da correção e a implementação do terminador foi compilada depois dela. **Não há observação de gameplay posterior à correção neste registro.** Assim, a causa do defeito anterior está confirmada por código e captura instrumentada, mas o desaparecimento do sintoma na versão corrigida ainda precisa ser confirmado no jogo. Remova a instrumentação de diagnóstico somente depois de preservar as alterações locais e verificar o estado do worktree correspondente.

### Prevenção recomendada

- Ao criar um script `text` próprio, verifique onde `PlaceString` termina a string e inclua `@` no fim do último segmento exibido.
- Trate `@`, `done` e `text_end` como mecanismos diferentes. `done` representa o comando de término/pausa da caixa no interpretador de texto; `text_end` encerra o script externo; `@` encerra a string desenhada por `PlaceString`.
- Acrescente uma checagem automatizada para scripts de texto locais que terminem em `text_end` sem que a string anterior termine em `@`, ou crie um teste de regressão que valide o conteúdo renderizado. A checagem precisa reconhecer os macros e casos válidos do projeto para evitar falsos positivos.
- Não considere compilação ou revisão visual do diff como prova de que o conteúdo de texto termina corretamente. Use um teste que passe pelo interpretador real ou um verificador que conheça a codificação de texto.

## FAQ: onde deve ser aberto o menu de reposição?

### Sintoma observado

O jogador relatou que, após usar Repel pela mochila, o jogo travava quando o efeito terminava. A primeira implementação de reposição colocou a interação em uma parte do fluxo de inicialização/avaliação de encontro. A interação foi então movida para depois do retorno de `InitBattle`, fora da avaliação que decide se aquele passo inicia um encontro. Depois dessa mudança, o jogador informou que o fluxo voltou a funcionar, mas observou que a pergunta podia ficar invisível. O histórico não contém uma captura do travamento original nem instrumentação que prove a causa interna exata.

### O que foi inferido e o que foi observado

O código mostra que a rotina de encontro controla tanto o passo que consome o último contador quanto a supressão do encontro naquele passo. Abrir um menu interativo nesse meio exige preservar o estado de retorno da batalha, o contador e a ordem de apresentação do texto. A escolha de adiar o menu para depois de `InitBattle` foi uma inferência estrutural, feita para não deixar a rotina de encontro suspensa enquanto uma pergunta aguarda entrada.

A remoção do sintoma de travamento foi relatada pelo jogador após a alteração. Isso é evidência de que a mudança melhorou o comportamento observado, mas não identifica por si só qual estado ou chamada causava o travamento. A visibilidade da pergunta também não foi garantida apenas por estar no local correto de execução: rotinas de exibição podem fechar a caixa antes de a pergunta ser apresentada.

### Prevenção recomendada

- Antes de inserir menus em rotinas de encontro, siga o fluxo completo: movimento → avaliação do encontro → inicialização/retorno da batalha → exibição de texto → pergunta → continuação do passo. Confirme onde o fluxo preserva o resultado “sem batalha” do passo de expiração.
- Use um exemplo existente de pergunta Sim/Não que seja acionada a partir de um fluxo semelhante. Registre junto à rotina o contrato de ordem entre `DisplayTextID`, fechamento da caixa, `PrintText` e `YesNoChoice` quando esse contrato for específico daquele ponto de entrada.
- Faça uma verificação de gameplay em velocidade normal para confirmar que a pergunta está visível, recebe entrada e fecha sem bloquear movimento. Um build não cobre estado de janela, espera de botão ou retorno do fluxo de movimento.
- Quando não houver ambiente de jogo acessível, mantenha o resultado de gameplay como pendente e forneça uma reprodução em save copiado. Se for instrumentar a ROM, marque e remova a instrumentação temporária de forma explícita.

## FAQ: por que o jogador precisou confirmar duas vezes?

### Sintoma observado

O jogador relatou precisar pressionar confirmar duas vezes para atravessar o aviso de expiração e a pergunta de reposição. A intenção corrigida foi que uma escolha Sim/Não encerrasse o popup completo, sem uma confirmação adicional para limpar um aviso separado.

### Causa no fluxo de interação

O aviso e a pergunta são etapas distintas. Se a implementação emitir duas caixas com rotinas que aguardam confirmação, cada caixa consome sua própria entrada. Isso pode ser comportamento normal do interpretador e não necessariamente um problema no menu Sim/Não. O fluxo desejado precisa ser comparado com um popup existente que combina informação e escolha sem criar duas pausas independentes.

No diagnóstico da ROM instrumentada, o jogador informou que uma seleção Sim/Não fechou a interface sem uma segunda confirmação. Esse resultado se refere à versão e ao estado exibidos naquela sessão; ele não prova que a versão posterior com os terminadores `@` foi testada integralmente.

### Prevenção recomendada

- Antes de encadear `PrintText`, `done`, `YesNoChoice` ou rotinas de fechamento de janela, determine qual chamada espera entrada e quantas entradas o jogador deverá fornecer.
- Reutilize o padrão de um popup existente que já conclui a interação com uma escolha, em vez de compor mensagens bloqueantes sem testar a sequência.
- Inclua no teste manual a contagem de confirmações: uma escolha deve aceitar Sim/Não e fechar o fluxo conforme esperado; confirme também que o cancelamento/No não consome item e não repete o prompt.

## Limites da verificação registrada

O repositório possui builds de ROM normal e debug no CI, mas esses builds não executam o interpretador de texto nem a interface do jogo. Para este card, a matriz de gameplay e os passos de reprodução permanecem em `docs/encounters/implementation.md`. Nenhum cenário deve ser marcado como aprovado sem observação no jogo. Preserve saves originais; use cópias com inventário controlado.

## FAQ: por que um popup de transição apareceu sem moldura?

### Sintoma observado

Ao ativar ou desativar a bicicleta por SELECT, o texto apareceu no meio da tela sem a caixa. Uma tentativa anterior mostrou uma caixa vazia antes da caixa com a mensagem esperada.

### Causa observada no fluxo da bicicleta

`DisplayTextIDInit` desenha uma caixa padrão para um ID de texto comum antes de chamar o handler. O handler especial de SELECT chama `ItemUseBicycle`; tanto montar quanto desmontar passam por `ItemUseReloadOverworldData`, que recarrega a visão do mapa e redesenha o tilemap. Essa recarga pode apagar a moldura que o dispatch abriu.

`PrintText_NoCreatingTextBox` escreve supondo que a janela existente ainda está desenhada. Depois da recarga, isso deixou o texto sem moldura. Trocar para `PrintText` sem evitar a caixa inicial causou duas etapas de janela: a caixa desenhada pelo dispatch podia ficar vazia, seguida da caixa criada por `PrintText`. A correção específica foi pular a moldura inicial apenas para `TEXT_BICYCLE_TOGGLE` e usar `PrintText` depois da recarga, para que a mensagem desenhe sua própria caixa no tilemap atualizado.

### Prevenção recomendada

- Ao adicionar popup a uma ação que recarrega mapa, sprites ou tilemap, siga o fluxo inteiro desde o chamador: inicialização de `DisplayTextID`, handler, efeitos colaterais da ação, rotina que imprime o texto e rotina que fecha a janela. Não presuma que uma janela aberta antes da ação continuará visível depois dela.
- Use `PrintText_NoCreatingTextBox` somente quando o caminho de execução garantir que a moldura continua ativa naquele ponto. Se a ação redesenha a tela antes da mensagem, desenhe a caixa depois da transição.
- Evite combinar uma caixa criada pelo dispatch com uma segunda chamada que cria sua própria caixa. Verifique se a primeira janela contém texto ou se é uma caixa vazia antes da mensagem final.
- Em gameplay, confirme montagem e desmontagem, texto dentro de uma única caixa, ausência de popup vazio e restauração correta de sprite/música. Teste também a entrada logo após fechar a mensagem e junto a água; houve relato de interação inesperada com Surf, mas sua causa não foi confirmada neste registro.
- Uma build bem-sucedida não verifica o conteúdo do tilemap nem a visibilidade da moldura. Se a sessão de jogo não estiver disponível, deixe esses resultados pendentes e forneça passos de reprodução.

### Evidência e limites

A sequência de chamadas e a correção foram inspecionadas no código; as builds normal e debug passaram após a correção. Não há confirmação visual em gameplay neste registro. Portanto, a correção compilada não deve ser descrita como comportamento visual validado.

## FAQ: por que CUT na árvore travou, ocultou o menu e deixou sprites corrompidos?

### Sintomas e alcance dos logs

Na interação por A com a árvore cortável, a primeira ROM de teste travou. O trace `bnb/lo.txt` terminou em `ROM03:6E4F: Line Breakpoint hit`, depois de ler o tile `$3d` à frente do jogador e antes de exibir a primeira mensagem. Ele confirma a entrada no ramo da árvore, mas não registra o travamento posterior. Após a primeira correção, o jogador relatou que CUT era usado, porém o texto e a seleção Sim/Não não apareciam e os sprites de Pikachu e de outros Pokémon ficavam corrompidos ao caminhar.

Naquela sessão, o `builds/cut-interaction/log.txt` mais recente continha apenas 10 mil instruções finais, já na atualização de sprites do overworld; não continha o ramo de CUT nem uma captura da janela. A pasta `builds/` foi removida em 15 de dezembro de 2026 a pedido do usuário, então esse log não está mais no checkout. A execução do golpe e os defeitos visuais vêm do relato do jogador, não de uma leitura direta desses eventos no trace. Os logs de instruções não trazem um hash integral da ROM. As três ROMs locais desta sequência tinham MD5 distintos: primeira `636a08b55ced35ca8519377384a582f9`, após o ajuste de pilha `1d3879402ddfa063f4257602cc62dd57` e após a inicialização de texto `acea1c0e7237a092bb0193b4eb9911ec`.

### Dois contratos que a entrada direta ignorou

`DisplayTextID` salva o banco ROM na pilha antes do diálogo. `CloseTextDisplay` retira esse valor com `pop af` e o restaura antes de retornar. A nova rotina `CheckCutTreeInteraction`, chamada por `callfar` sem passar por `DisplayTextID`, saltava diretamente para `CloseTextDisplay` sem empilhar o banco. Nesse caminho, o `pop af` consumia parte do endereço de retorno do `Bankswitch`, corrompendo pilha e banco. A correção empilha `[hLoadedROMBank]` imediatamente antes do salto. Essa incompatibilidade é demonstrável pelo fluxo de pilha no código; o trace que termina no breakpoint não mostra a instrução que produziu o travamento.

`DisplayTextIDInit` também é parte do contrato do diálogo: abre a janela, carrega a fonte, marca `BIT_FONT_LOADED` em `wFontLoaded` e salva as direções dos sprites para o fechamento. `PrintText` sozinho desenha a caixa e processa o texto, mas não faz essa preparação. Na versão intermediária, o menu recebia entrada e CUT era executado sem que texto e opções fossem vistos. Ao fechar, `CloseTextDisplay` chamava `InitMapSprites`; em mapas externos, a rotina só força a recarga do conjunto de sprites existente quando `BIT_FONT_LOADED` está marcado. A falta dessa marca é um mecanismo consistente com os tiles de animação corrompidos relatados, mas o trace disponível não mostra a VRAM nem prova sozinho esse mecanismo visual.

A correção chama `DisplayTextIDInit` antes da primeira mensagem com `BIT_NO_AUTO_TEXT_BOX` temporário, pois `PrintText` desenha sua própria caixa. O valor anterior de `wAutoTextBoxDrawingControl` é restaurado. O primeiro texto termina com `prompt`; a pergunta `use CUT?@` contém o `@` literal antes de `text_end`. Portanto, esta falha de visibilidade não era a omissão do terminador `@` descrita na FAQ de Repel, embora a mesma conferência continue obrigatória para novas strings.

### Verificação e prevenção

Com RGBDS 1.0.4, as ROMs normal e debug concluíram montagem, linkedição e `rgbfix` após cada uma das duas correções; `git diff --check` também passou. A ROM original da raiz foi preservada. Em 14 de dezembro de 2026, o jogador confirmou que a versão final funcionou após o relato de texto invisível e sprites corrompidos. Essa confirmação cobre o cenário testado pelo jogador, sem estabelecer os resultados de caminhos não relatados, como escolher Não, não ter um Pokémon com CUT, faltar a Cascade Badge ou interagir com a árvore do tileset de ginásio.

- Ao chamar `PrintText` fora de `DisplayTextID`, identifique explicitamente quem abre a janela, carrega a fonte, salva o estado de sprites e fecha o diálogo. Se `PrintText` desenhará a caixa, evite uma caixa inicial vazia durante `DisplayTextIDInit`.
- Antes de reutilizar `CloseTextDisplay`, rastreie o `push af` do banco que corresponde ao `pop af` da rotina. Revise os retornos de `callfar` e a pilha em todos os ramos, inclusive cancelamento e ausência de Pokémon com o golpe.
- Depois de uma ação que carrega fonte e anima sprites, verifique no jogo o texto, a seleção e vários passos de Pikachu e dos demais sprites. Trace de CPU e build verde não mostram se a caixa ou os tiles estão corretos.

## FAQ: como verificar uma mudança na velocidade da bicicleta?

### Sintoma e mudança observados

O jogador relatou que a bicicleta era mais lenta que correr segurando B. O avanço de animação da bicicleta foi aumentado de três para quatro chamadas por quadro. Esse número foi escolhido como ajuste de implementação; não veio de uma medição da velocidade percebida ou de um valor de referência documentado.

### Prevenção recomendada

- Primeiro confirme que a mudança de velocidade está no escopo vigente; no card #44 original, mudar a velocidade da bicicleta estava explicitamente fora do escopo, e a solicitação posterior do jogador alterou essa direção.
- Antes de escolher um número de avanços por quadro, identifique como a rotina afeta deslocamento em tiles, limites de `wWalkCounter`, conexões de mapa e movimento especial. Mais chamadas de animação não devem ser tratadas automaticamente como uma velocidade final comprovada.
- Compare bicicleta e corrida com B em um trecho plano e controlado, usando a mesma distância e condições. Verifique também colisões, bordas, NPCs e transições de mapa para detectar efeitos colaterais.
- Registre o que foi medido e observado. Builds normal e debug confirmam montagem/linkedição, não velocidade jogável; sem execução em jogo, mantenha a comparação como pendente.

### Evidência e limites

A alteração para quatro avanços compilou nas builds normal e debug. Não foi feita medição comparativa em gameplay nesta sessão; portanto, não há evidência de que a bicicleta tenha alcançado ou superado a velocidade de corrida com B.

## FAQ: por que as opções curtas deixaram letras de INSTANT na tela?

### Sintoma e causa confirmada

Ao alternar de `INSTANT` para uma opção mais curta, o jogador viu `SLOWANT`, `MID ANT` e `FASTANT`. `PlaceString` para de escrever quando encontra `@`, mas não apaga os tiles seguintes que já estavam na tela. As strings anteriores ocupavam menos caracteres que `INSTANT`, então o sufixo antigo permaneceu no tilemap. A build não detecta esse tipo de resíduo visual.

### Inferências de layout

A caixa de Options tem 20 colunas e a coluna de valor do Text Speed começa em x=12; assim, há sete células úteis (x=12–18) para o maior rótulo, antes da borda em x=19. Como não havia um contrato documentado para largura/limpeza desse campo nem uma decisão de layout para `INSTANT`, o valor foi movido para x=12 e o cabeçalho da linha foi encurtado para `SPEED:`. A primeira implementação criou `INSTANT@`, mas deixou `FAST`, `MID` e `SLOW` terminando logo após o texto visível. O erro foi a ausência de preenchimento/limpeza, não a codificação da opção.

### Correção e prevenção

As quatro strings agora ocupam sete células: `FAST   @`, `MID    @`, `SLOW   @` e `INSTANT@`. Para futuros rótulos dinâmicos com `PlaceString`, defina a largura do campo e preencha o restante com espaços ou limpe explicitamente todo o campo antes de desenhar. Verifique as transições do rótulo mais longo para cada rótulo curto e de volta; testar apenas a exibição isolada de cada string não revela tiles residuais.

### Outro erro de fluxo encontrado na revisão: retorno Instant com registradores empilhados

A primeira versão do retorno imediato para Instant ficou depois de `push hl`, `push de` e `push bc`. Esse caminho teria retornado sem restaurar a pilha, corrompendo o retorno ao chamador. A revisão de Spec encontrou o problema antes da conclusão; ele foi corrigido movendo os `push` para depois do guard e mantendo-os fora do loop de espera. Não há relato de execução dessa versão defeituosa no jogo.

Ao adicionar retorno antecipado a `PrintLetterDelay` ou rotina semelhante, confirme a posição de cada `push` em relação a todos os retornos. Retorne antes de empilhar ou restaure os mesmos registradores em cada saída. Builds não verificam o balanceamento da pilha em caminhos que não executaram; a revisão deve conferir os caminhos de saída e um teste no debugger pode comparar SP/call stack ao imprimir várias letras com Instant.

### Limite observado no build debug

O primeiro link de `pokeyellow_debug.gbc` excedeu a seção fixa `Home` em 3 bytes (depois, em 1 byte ao simplificar o guard). A causa foi o espaço ROM0 apertado, que só ficou claro ao compilar o alvo debug. A checagem dos dois alvos deve ocorrer durante a implementação, não apenas ao final; em Pokémon Yellow, um build normal bem-sucedido não garante que o debug ROM ainda cabe. A sequência de teste e correção terminou com builds normal e debug bem-sucedidos.

### Evidência e limites

O relato do jogador e a implementação de `PlaceString` confirmam a causa dos sufixos. A correção com strings de largura fixa compilou nas duas ROMs, mas não foi observada em gameplay nesta sessão. Reabra Options, alterne repetidamente `INSTANT` ↔ `FAST`, `MID` e `SLOW`, e confira também as voltas esquerda/direita para validar visualmente o tilemap.

## FAQ: por que Instant digitava texto de batalha com EXP Share ligado?

### Sintoma e causa confirmada

Com `INSTANT` selecionado e EXP Share ligado, textos de batalha apareciam um caractere por vez. `PrintLetterDelay` lia `wOptions` com `and $f` para decidir a espera. A velocidade usa apenas `TEXT_DELAY_MASK` (`%000111`), mas `BIT_EXP_SHARE` ocupa o bit 3. Assim, Instant mais EXP Share produzia `$08`; a rotina interpretava esse bit alheio à velocidade como uma espera de oito quadros por caractere.

### Correção e prevenção

`PrintLetterDelay` agora aplica `TEXT_DELAY_MASK` ao valor de `wOptions`. A rotina comum é chamada por `PlaceString` e pela impressão de números, então a correção vale para os textos animados em batalha e fora dela. Ao acrescentar opções a `wOptions`, mantenha cada leitura de velocidade limitada ao `TEXT_DELAY_MASK`; não use a máscara de nibble `$f`, que inclui o bit do EXP Share.

### Evidência e limites

O contrato de máscara foi verificado antes e depois: com Instant e EXP Share, `$f` resultava em 8, enquanto `TEXT_DELAY_MASK` resulta em 0. As builds release e debug foram concluídas depois da correção. Não houve observação posterior em gameplay nesta sessão; compilação e checagem estática não comprovam a apresentação visual.

## FAQ: por que a batalha iniciada pela aproximação de um treinador executou dados do tilemap? (#54)

### Sintoma e sinal anterior à correção

No vídeo `/home/davialiaga/Videos/Screencasts/Screencast_20261213_224933.webm` do card [#54 — Fix crash when an approaching trainer starts a battle](https://trello.com/c/xnKuGlcm/54-bug-fix-crash-when-an-approaching-trainer-starts-a-battle), um Youngster caminha até o jogador sem que ele pressione A, envia Nidoran♂ e o jogador envia Pidgeot. O BGB para no opcode indefinido `$FC` em PC=`$E450`. Na ROM histórica, `pokeyellow.gbc` tem MD5 `4f610ffab3ca0e437811e25ae1ca1abf`, igual ao MD5 registrado em `bnb/pokeyellow.sna`.

`$E450` fica em Echo RAM e espelha `$C450`, dentro de `wTileMap` (`$C3A0–$C507` naquele build). O banco ROM selecionado `$1E` não transforma esse PC em um endereço de ROM. O SP final `$E47F` também cai no espelho do tilemap; o trace mostra execução de dados antes de `ld sp,hl`, portanto esse SP final não identifica a falha inicial. O state registra o ponto de parada, não a sequência que levou a ele.

O trace do Emulicious em `/home/davialiaga/log.txt` registra, nesta ordem, `NPC_MOVEMENT_UP` (`$40`), a cópia do script para `wNPCMovementDirections`, a chamada de `PlayMoveAnimation` para `POOF_ANIM`, a leitura de `wAnimationType` em ROM1E:`$4DF6` e `jp hl` em ROM1E:`$4E07`, seguida de execução em ECHO:`$E43E`. Um probe dos bytes da ROM histórica reproduziu o cálculo do ponteiro: `($40 - 1) * 2 = $7E`; a leitura fora da tabela em ROM1E:`$4E86` contém `3E E4`, isto é, `$E43E`.

### Mecanismo sustentado e limite

`NEXTU` em `ram/wram.asm` põe `wNPCMovementDirections` e `wAnimationType` no mesmo endereço `$CC5B` neste layout. O state contém `$40` ali. No código anterior à correção, `SendOutMon` chamava `POOF_ANIM` para Pokémon que não são o Pikachu inicial sem definir `wAnimationType`. Depois da animação individual, `MoveAnimation` chamava `PlayApplyingAttackAnimation`. Essa rotina retornava somente para zero; para qualquer outro valor, indexava uma tabela com seis entradas e saltava indiretamente.

A primeira decisão incorreta no despacho era tratar `$40` como índice válido depois do teste de zero. A ausência de inicialização no envio permitia que o valor reutilizado chegasse a essa decisão. O trace não registra todas as escritas intermediárias em `$CC5B`, portanto não prova sozinho qual foi a última rotina a escrever `$40`. O salto indireto, os bytes da ROM, a sobreposição de WRAM e a falta de limite superior sustentam o mecanismo do travamento.

### Correção, prevenção e verificação pendente

Na implementação do card #54, em 14 de dezembro de 2026, `SendOutMon` passou a zerar `wAnimationType` imediatamente antes de `POOF_ANIM`; `PlayApplyingAttackAnimation` passou a retornar para valores acima de 6 antes de indexar. Os valores 1–6 continuam apontando para as seis rotinas existentes. Ao reutilizar uma área `NEXTU`, inicialize o campo para o novo uso no ponto de entrada; antes de `jp hl` por tabela, valide tanto o limite inferior quanto o superior.

Um probe estático dos bytes do despacho e do envio deu vermelho no build anterior à mudança e verde nas ROMs normal e debug corrigidas. Com RGBDS 1.0.4, montagem, link e `rgbfix` concluíram para os alvos `pokeyellow.gbc` e `pokeyellow_debug.gbc` em um diretório temporário. **Não houve teste de gameplay da ROM corrigida** neste registro. Em 14 de dezembro de 2026, permaneciam pendentes a abordagem sem A até o menu de comandos, treinador abordado com A, batalha selvagem, envio do Pikachu inicial e apresentação dos efeitos válidos; o card seguia aberto.

A verificação posterior em PyBoy cobriu a aproximação automática com Pidgeot
contra Nidoran♂, a interação com A, a batalha selvagem com o Pikachu inicial
e os seis efeitos de animação. Os builds normal e debug passaram. Consulte
[os resultados e limites da reprodução](trainer-crash.md).

## FAQ: como relacionar ROM, símbolos, trace e save sem misturar builds? (#54)

A ROM histórica do BGB e o state compartilham o MD5 `4f610ffab3ca0e437811e25ae1ca1abf`. Um build limpo do HEAD `7df1029a98163f61e1fd0df1125a389e4bd955db` **antes da correção** produziu outro MD5, `20389e680f8746730a5ca22dda8bb8e0`. O trace textual do Emulicious não registra um MD5 integral da ROM. Por isso, os `.sym` e `.map` antigos e os nomes simbólicos do trace não foram tratados como prova de identidade integral entre a ROM histórica e o HEAD; os bytes das instruções críticas foram conferidos diretamente na ROM de MD5 conhecido. Os `.sym` e `.map` novos foram gerados no mesmo build que as ROMs corrigidas.

O `.sna` foi salvo **depois** do travamento e não reproduz a abordagem. Um `pokeyellow.sav` local, inspecionado sem emulador, tinha checksum válido, Pidgeot na frente, localização salva no Vermilion Mart e, segundo o layout de eventos deste checkout, o Youngster de Route 11 com Nidoran♂ ainda não vencido. Esse save é um candidato para gameplay, não uma reprodução observada do vídeo. Use uma cópia para testes e mantenha a ROM e o save originais intactos.

Para entregar uma ROM de teste neste projeto, execute o target apropriado a partir da raiz. O Makefile grava ROM, `.sym` e `.map` ali; use `pokeyellow.sav` como save estável correspondente e grave logs também na raiz. Se precisar preservar uma versão anterior antes de recompilar, copie seus arquivos para nomes descritivos na raiz. Não use subpastas `builds/`: esse diretório foi removido a pedido do usuário em 15 de dezembro de 2026. Esses formatos são ignorados pelo Git; as alterações de fonte permanecem visíveis em `git status --short`. Registre separadamente inspeção estática, sinal de falha capturado, montagem, link, pós-processamento e comportamento observado no jogo. Um build verde ou um state pós-travamento não satisfaz um critério de gameplay.

## FAQ: por que pressionar ↓ nos stats abria um índice inválido?

### Sintoma e evidência

Na navegação circular dos stats da party, o jogador relatou travamento ao pressionar ↓ no primeiro Pokémon. Depois, informou que ↑ funcionava. O trace de instruções enviado antes repetia a espera de entrada em `StatusScreenWaitForInput`, mas não continha valores de registradores nem demonstrava que essa espera era a causa do travamento. O relato de que ↑ funcionava isolou a diferença no ramo que calcula o próximo índice.

### Causa confirmada

Em `StartMenu_Pokemon.checkStatusScreenNavigation`, o ramo de ↓ calculava `wWhichPokemon + 1` em `B`, carregava `wPartyCount` em `A` e comparava os dois valores para decidir se devia circular. No caminho sem wrap, gravava `A` em `wWhichPokemon` sem restaurar o candidato de `B`. Com seis Pokémon, ↓ no índice 0 gravava 6, embora os índices válidos fossem 0 a 5; a tela seguinte tentava carregar um membro fora da party. O ramo de wrap no último Pokémon já gravava 0 corretamente.

### Correção e prevenção

O ramo sem wrap agora move o candidato de `B` de volta para `A` antes de gravar `wWhichPokemon`; o ramo de wrap grava 0. Ao atualizar um índice após comparar com um limite, verifique também qual registrador contém o valor que será armazenado em cada saída da comparação. Para navegação circular da party, confira os casos de ↓ no primeiro e no último, ↑ no primeiro e no último, e party com um único Pokémon. Uma build não detecta índice de party fora dos limites; uma checagem automatizada da lógica de avanço e wrap seria um bom teste de regressão.

### Evidência e limites

O jogador confirmou que ↑ funcionava antes da correção do índice de ↓. Depois da correção, `make pokeyellow.gbc` concluiu montagem, linkedição e `rgbfix`; naquela sessão, a ROM e o save estável foram guardados em `builds/party-status-navigation/`, diretório removido em 15 de dezembro de 2026 a pedido do usuário. A navegação de ↓ na ROM final ainda não foi confirmada em gameplay. O trace antigo localizou uma espera de entrada, não a falha de índice; use o sintoma direcional para comparar os ramos e trate um loop de espera como pista, não como causa comprovada.

## FAQ: por que a caixa de batalha de Kavhsao ficava branca antes de responder?

### Sintoma observado

O jogador relatou que, ao iniciar a batalha com Kavhsao, aparecia uma caixa branca e nenhum comando respondia por alguns segundos. Depois da correção de banco descrita abaixo, o jogador informou que a batalha passou a iniciar normalmente. O sintoma inicial veio do relato do jogador; não foi capturado por trace ou vídeo nesta sessão.

### Fluxo e causa inferida

Em `engine/battle/common_text.asm`, `PrintBeginningBattleText` chama `.playSFX` antes de imprimir `TrainerWantsToFightText`. `.playSFX` toca `SFX_TRAINER_APPEARED` e chama `WaitForSoundToFinish`; em `home/delay.asm`, essa rotina aguarda os IDs de som dos canais 5, 6 e 8 zerarem. Depois da espera, o fluxo ainda aplica `DelayFrames` por 20 frames. Portanto, um problema na reprodução/encerramento desse efeito pode atrasar o texto de abertura e manter o jogador sem entrada durante a transição.

O primeiro arranjo colocou a música de Kavhsao no banco AUDIO_4 (`$20`), embora `SFX_TRAINER_APPEARED` e as músicas nativas de batalha estejam em AUDIO_2 (`$08`). `PlayBattleMusic` seleciona o banco da música por `BANK(Music_KavhsaoBattle)`, e o banco selecionado também determina qual cópia do motor e quais tabelas de cabeçalho são usadas para os sons seguintes. A análise do mapa antigo mostrou o ID de `SFX_TRAINER_APPEARED` apontando para fora da tabela de cabeçalhos SFX do banco 4. Esse endereço inválido não foi observado diretamente em execução; é a explicação estática mais consistente para o chiado, a espera e o áudio incorreto relatados.

### Correção aplicada e evidência

A música foi movida para o banco 2, junto dos efeitos de batalha, usando o slot de `SFX_BATTLE_16`, que não tinha outros usos no código. Como o ID desse slot continua abaixo de `MAX_SFX_ID_2`, `Audio2_PlaySound` agora reconhece `MUSIC_KAVHSAO_BATTLE` antes do despacho normal de SFX e o envia pelo caminho de música. O cabeçalho e os três canais da faixa ficam no banco 2. `Music_YellowUnusedSong` e seus dados originais foram restaurados no banco 4.

`make yellow` concluiu montagem, linkedição e `rgbfix`. O `.sym` do build registrou `Music_KavhsaoBattle` em `08:4204`, `SFX_Trainer_Appeared` em `08:42C1` e os dados de canal da música também no banco `$08`. O jogador testou a ROM entregue e confirmou que funcionou. Esse teste confirma o comportamento relatado após a correção; a causa interna específica continua baseada na análise do fluxo e do mapa, não numa captura de registradores ou do ponteiro inválido durante a falha.

### Prevenção recomendada

- Ao escolher o banco de uma música de batalha, siga também os efeitos reproduzidos enquanto ela está ativa. Em particular, trace `PrintBeginningBattleText` → `SFX_TRAINER_APPEARED` → `WaitForSoundToFinish` e verifique em que banco a rotina de áudio procura cada cabeçalho.
- Não trate um atraso de texto como prova de que a introdução musical é longa. Separe a espera síncrona de SFX e os `DelayFrames` fixos do fluxo de música, que normalmente toca em paralelo.
- Se uma música reutilizar um slot da tabela de SFX, confira o roteamento de ID no motor de áudio. IDs abaixo de `MAX_SFX_ID_2` entram no caminho de SFX por padrão; adicione um caso explícito de música antes dessa classificação e mantenha o cabeçalho indexado no slot correspondente.
- Depois de mover áudio entre bancos, confira o `.sym`/`.map` gerado para garantir que música, motor/tabela e efeitos necessários estão no banco esperado. A compilação sozinha não detecta uma combinação válida de endereços que seleciona a tabela de áudio errada em execução.
- Em gameplay, inicie a batalha contra Kavhsao com o save estável do POC e confirme que o texto de abertura aparece e que os comandos respondem sem espera anormal. Registre o resultado observado separado da hipótese estática; neste caso, o jogador confirmou o teste após a correção.

## FAQ: o que foi necessário descobrir ao integrar Ho-Oh?

O pedido definiu o slot, nível, tipos, atributos e golpes. As decisões abaixo vieram da inspeção do checkout e da ROM ligada. O relatório da sessão está em [ho-oh-kavhsao-implementation](../features/ho-oh-kavhsao/implementation.md).

### 1. Por que um sprite válido pode apontar para dados errados?

`UncompressMonSprite` calcula o banco pelo índice interno. O ponteiro de 16 bits sozinho não carrega o banco. O índice reservado `$1F` cairia em `Pics 2`. Como os bancos originais estavam quase cheios, a implementação colocou os dois sprites na seção `Ho-Oh Pics` e acrescentou uma seleção explícita por `HO_OH`. O link posicionou a seção no banco `$10`.

Ao integrar sprites, siga `GetMonHeader` → ponteiro → `UncompressMonSprite` e confira banco e endereço no `.sym`/`.map` final. O `ASSERT` existente garante que frente e traseira compartilham o banco. A seleção da rotina também precisa apontar para ele.

### 2. Por que trocar os golpes exigiu conferir PP e IA?

`ReadTrainer` cria os Pokémon e seus PP antes de aplicar os overrides de `SpecialTrainerMoves`. Foi necessário inicializar os PP de Ho-Oh após os overrides. A rotina foi limitada à classe Kavhsao e à espécie Ho-Oh. A seleção normal de golpes também não garante uso de Recover abaixo de metade do HP. Foi acrescentada uma condição específica após as modificações de escolha, preservando o caminho das outras classes.

O motor documenta PP ilimitado para adversários em batalhas comuns em `engine/battle/effects.asm`. A inicialização dos PP e a consulta ao campo pela nova lógica não demonstram consumo normal de PP nesse modo.

Ao adicionar um set, acompanhe a criação do Pokémon, a escrita dos golpes, a inicialização de PP e a seleção da IA. Confira o estado do Pokémon ativo depois da cópia da equipe. O comportamento dessa seleção ainda exige observação em jogo.

### 3. O número da Pokédex é o índice interno?

Neste checkout, o ID interno de Ho-Oh é `$1F`, o índice local usado nas tabelas é 152 e o número nacional oficial é 250. O índice local foi mantido compacto para preservar o modelo das tabelas. Os arrays de vistos e obtidos ocupam 19 bytes tanto com 151 quanto com 152 entradas. A comparação dos símbolos antes e depois confirmou que os endereços desses arrays permaneceram iguais.

Ao reutilizar um ID reservado, siga as conversões e confira tabelas indexadas por ID e por Pokédex separadamente. Compare os endereços de WRAM/SRAM e os limites de flags. Uma espécie de treinador não estabelece por si só um caminho seguro de captura ou armazenamento pelo jogador.

A integração também precisou de uma entrada textual, ícone de menu, paleta e grito. Foi reutilizado o grito de Moltres com parâmetros de pitch e duração ajustados. Essas escolhas vieram das tabelas existentes e devem ser revistas se a espécie se tornar capturável.

### 4. Como representar os atributos e os gráficos de Crystal?

Yellow armazena um único Special. A decisão solicitada de 255 produz total 671, comparado aos 590 de Mewtwo nos dados locais. O cálculo de atributos limita o resultado a 999. O cálculo de dano escala atributos grandes e limita dano neutro. A rotina de dano documenta uma limitação preexistente com Reflect/Light Screen quando a defesa relevante chega a 512.

O frontal de Crystal contém cinco quadros de 56×56. Foi usado o primeiro. A traseira de 48×48 precisou ser reduzida a 32×32. Nesta sessão, a correção de contorno foi orientada pela cobertura dos pixels de origem. O método foi uma decisão de conversão e merece revisão visual quando o sprite mudar. Confira os quatro tons, dimensões e enquadramento ampliado sem suavização.

### Verificação e lacuna de automação

`make yellow` validou montagem e link. A inspeção dos bytes da ROM confirmou o total dos atributos, a espécie do quarto slot e os quatro golpes. A comparação com a ROM anterior confirmou os outros cinco slots e seus overrides. O save permaneceu intacto. Nenhum comportamento em batalha foi observado nesta sessão.

O CI existente executa a compilação em `.github/workflows/main.yml`. Ele não verifica a correspondência semântica entre o banco selecionado e os ponteiros, nem a relação entre golpes e PP. Uma checagem específica dos símbolos e dados da ROM poderia detectar regressões nesses pontos. Para validar em jogo, use uma cópia de `pokeyellow.sav`, avance até Ho-Oh e confira nome, nível, sprite e escolha de golpes. Os passos adicionais e a limitação de acesso ao sprite traseiro estão no relatório da integração.

## FAQ: por que um NPC de Celadon apareceu como Red?

### 1. Por que trocar o sprite no evento não bastou?

O NPC de troca foi movido para `(19, 23)` e passou de `SPRITE_GENTLEMAN` para `SPRITE_HIKER`. Nenhum dos dois IDs estava em `SPRITESET_CELADON`. O evento e os gráficos do Hiker eram válidos, mas o mapa externo carregava uma lista fixa de sprites.

Em `engine/overworld/map_sprites.asm`, `GetSpriteImageBaseOffset` procura o ID em `wSpriteSet`. Quando não encontra, retorna `$1`, o slot do jogador. Por isso o NPC aparecia como Red. O mesmo sintoma pode ocorrer com qualquer ID ausente do conjunto ativo.

### 2. Como corrigir e verificar?

Em `data/maps/sprite_sets.asm`, substituímos `SPRITE_MIDDLE_AGED_MAN` por `SPRITE_HIKER` no conjunto de Celadon. Antes de reutilizar um slot, confira todos os mapas e partes de mapas que usam o conjunto, incluindo divisões em `SplitMapSpriteSets`. O conjunto de Celadon também atende partes das rotas 7 e 16.

Ao adicionar um NPC externo, confira o ID no evento, a entrada em `data/sprites/sprites.asm` e a presença no conjunto efetivamente selecionado para o mapa. Confira também o limite de 11 entradas do conjunto e preserve os slots de sprites fixos necessários. Para mapas internos, o fluxo usa `LoadSpriteSetFromMapHeader`.

Os builds `yellow` e `yellow_debug` passaram após a alteração. Para verificar em jogo, abra a ROM nova, entre em Celadon e confira o NPC em `(19, 23)`. Saia e entre novamente para conferir a recarga. A aparência após a correção ainda não foi confirmada em gameplay.

Uma checagem estática de IDs dos eventos contra os conjuntos externos ativos pode detectar esse erro antes do build. A compilação atual, sozinha, não valida essa correspondência.

## FAQ: por que o tutor não mostra o golpe oferecido?

O jogador relatou que o nome continuava invisível após a primeira correção do buffer. A execução do interpretador em PyBoy mostrou o nome no tilemap da primeira mensagem. A chamada seguinte a `PrintText` desenhava uma nova caixa imediatamente, pois a introdução terminava apenas com `text_end`.

A introdução agora termina com `text_waitbutton` antes de `text_end`. O jogador pode ler o nome antes da pergunta de pagamento. A linha do nome começa na primeira coluna útil para acomodar nomes longos.

O teste `tools/test_tutor_text_render.py` executa o interpretador real e confere os tiles do nome na entrada de `TextCommand_WAIT_BUTTON` para os 48 tutores. Passou nos ROMs normal e debug. O teste intercepta a espera e a atualização gráfica, portanto a confirmação visual no emulador permanece pendente.

Ao encadear chamadas de `PrintText`, confira onde o jogador poderá ler cada mensagem. `text_end` devolve o controle ao chamador sem garantir uma pausa. Uma chamada seguinte pode redesenhar a caixa antes que a mensagem anterior seja legível.

## FAQ: por que os sprites somem ao sair da TM CASE?

A TM CASE seguia o caminho genérico de `UseItem` em `ItemMenuLoop`. Ao abrir a equipe, `ItemUseTMHM` desabilita a atualização dos sprites com `wUpdateSpritesEnabled = $FF`. O caminho genérico voltava à mochila sem restaurar o estado gráfico. A TM CASE agora usa o caminho de itens que abrem a equipe, que recarrega os padrões de sprites e restaura o estado anterior.

O teste `tools/test_tm_case_sprite_restore.py` usa PyBoy com o save estável, adiciona TM01 apenas à SRAM emulada e navega pela interface até cancelar a seleção da equipe e sair dos menus. No ROM anterior ao ajuste, commit `43307241`, os sprites visíveis passaram de 12 para 0 e o sinalizador ficou em `$FF`. Nos ROMs normal e debug corrigidos, permaneceram 12 e o sinalizador voltou a `$01`. As capturas estão em `build/tm-case-sprites/pyboy/`. O save canônico permaneceu intacto.

Para repetir na raiz com PyBoy instalado:

```sh
python3 tools/test_tm_case_sprite_restore.py pokeyellow.gbc build/tm-case-sprites/pokeyellow-integrated.sym build/saves/pokeyellow.sav
```
