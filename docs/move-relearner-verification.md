# Card 42 — Move Relearner: implementação e verificação

## Fontes e estado

- Card [42 no Trello](https://trello.com/c/7PajXsTZ/42-task-add-a-move-reminder-in-the-move-deleters-house) relido em 2026-12-16. O pedido posterior do usuário fixa o cientista da Safari Zone Center Rest House, ¥1000 por aprendizagem, lista explícita de golpes atuais mais Cancel, HM visível mas impossível de substituir, e uso direto de vaga vazia com cobrança após o sucesso.
- Checkout Yellow `1fba01354fdbc7a87f99ed73014988ef7116ebfb` mais alterações locais. `git status --short` foi executado antes da implementação; alterações anteriores em Sara, `.gitignore`, `main.asm`, `ram/wram.asm` e o mapa foram preservadas.
- O ponto de entrada é `SafariZoneCenterRestHouseScientistText`; Sara conserva seu text ID e serviço. Os objetos, warps e posições do mapa não foram alterados.

## Inspeção estática

- `RelearnerBuildCandidates` percorre o learnset no próprio banco `Battle Engine 6`, até o terminador, filtra nível, golpes já conhecidos e IDs repetidos, e coloca no máximo 16 IDs em scratch de 29 bytes dentro da união `wBuffer` de 30 bytes. A varredura atual de `data/pokemon/evos_moves.asm` achou 190 learnsets e máximo de 9 pares (Pikachu e Vaporeon). O par de Primeape de nível 45 vem depois de um par de nível 46; a rotina não para no primeiro par acima do nível atual.
- O primeiro menu mostra até cinco linhas de cada vez, desloca a página em uma linha nas bordas, e alcança Cancel na posição `count`. O segundo menu mostra as quatro vagas mais Cancel. HMs permanecem visíveis; `IsMoveHM` impede a troca e apresenta mensagem antes de redesenhar o menu. Ambos usam a tela da equipe capturada em buffer 1; o overworld está em buffer 2.
- O caminho de ensino confirma o membro da equipe, espécie, nível, candidato, vaga e saldo antes de escrever. Ele grava ID e PP base da tabela `Moves` na vaga escolhida e só então subtrai BCD `00 10 00` uma vez. Outras vagas e seus PPs não são deslocados. Uma vaga vazia pula a lista de substituição.
- As strings desenhadas por `PlaceString` terminam em `@`; feedbacks usam `text_waitbutton`. O menu usa `BIT_DOUBLE_SPACED_MENU` para ter uma linha de tile por escolha e limpa o bit ao sair.
- O mapa foi renderizado por `python3 tools/render_map.py SafariZoneCenterRestHouse --output /tmp/SafariZoneCenterRestHouse-card42-implemented.png --grid --events`, sem avisos. A cadeia é `maps/SafariZoneCenterRestHouse.blk` → `gfx/blocksets/gate.bst` → `gfx/tilesets/gate.png`. O cientista inicia em (1,4), anda verticalmente, e os warps ficam em (2,7) e (3,7). O piso visível fornece rota de aproximação; interação e colisão em movimento não foram observadas em jogo.
- `git diff --check` passou após as alterações. A revisão de fonte identificou e corrigiu um índice de vaga que era sobrescrito por `AddNTimes` durante a primeira implementação.

## Save e builds

- `pokeyellow.sav` na raiz tem 32 KiB, checksum principal válido, mapa salvo `$DD` (Safari Zone Center Rest House), seis Pokémon e dinheiro BCD `94 58 99`. SHA-256 antes e após os builds: `39eef974f07996c6225b9698dfd472bc60a2b134b7355583d3949b91a7972eaf`. Ele não foi editado.
- Cópias na raiz para teste manual: `pokeyellow-move-relearner-0999.sav`, `pokeyellow-move-relearner-1000.sav`, `pokeyellow-move-relearner-3000.sav` e `pokeyellow-move-relearner-empty-slot.sav`. Todas derivam desse save e têm checksum principal recalculado e validado. A última deixa vazia apenas a quarta vaga de Pikachu, com PP zero; as demais mudam apenas o dinheiro. Os arquivos são ignorados pelo `.gitignore` atual.
- RGBDS 1.0.4 (`rgbasm`, `rgblink`, `rgbfix`, `rgbgfx`) está disponível. O comando `make yellow yellow_debug` completou montagem, linkedição e `rgbfix` para `pokeyellow.gbc` e `pokeyellow_debug.gbc`, com `.sym` e `.map` correspondentes na raiz. Log: `pokeyellow-move-relearner-build.log`, também ignorado. O log não apresenta warnings nem errors.

## Gameplay ainda pendente

Não houve execução em Emulicious: a skill `/computer-use` exigida por `AGENTS.md` não está disponível nesta sessão. SameBoy fica para o humano. Build e inspeção estática não provam a visibilidade de caixas, paginação jogável, transação nem restauração de tela.

Para testar sem alterar o save original, copie `pokeyellow.gbc` e **uma cópia** do save de teste para uma pasta isolada, renomeando o save copiado para `pokeyellow.sav`. Entre na Safari Zone Center Rest House, aproxime-se do cientista que anda no lado esquerdo, vire-se para ele e pressione A:

1. Escolha Não; depois reabra, escolha Sim e pressione B na equipe. Confirme oferta visível, retorno ao mapa, sprites e movimento normais, sem cobrança.
2. Escolha Starmie (primeira vaga). Deve aparecer aviso visível de ausência de golpes elegíveis e retorno à equipe, sem cobrança. Starmie não tem pares de aprendizagem por nível em sua tabela atual.
3. Escolha Pikachu (sexta vaga). Ele conhece THUNDERBOLT e THUNDER WAVE, então a lista por nível deve ter sete candidatos e Cancel, acessíveis com a rolagem: TAIL WHIP, QUICK ATTACK, DOUBLE TEAM, SLAM, AGILITY, THUNDER e LIGHT SCREEN. Confira o nome do Pokémon, bordas, cursor, texto inteiro e Cancel na última página. B também cancela.
4. Escolha um candidato. Com quatro vagas ocupadas, a segunda lista deve mostrar THUNDERBOLT, SURF, THUNDER WAVE, BODY SLAM e Cancel. Escolher SURF deve recusar visivelmente e voltar à mesma lista sem cobrar. Teste B e Cancel com A; nenhum deve alterar golpes, PP ou dinheiro.
5. No save `0999`, escolha TAIL WHIP e substitua BODY SLAM. O saldo insuficiente deve aparecer antes de qualquer alteração. No `1000`, repita: a quarta vaga deve virar TAIL WHIP com PP base 30 e o saldo deve virar zero; as outras três vagas e PPs ficam iguais.
6. No `empty-slot`, escolha TAIL WHIP. Não deve abrir a segunda lista; a quarta vaga recebe TAIL WHIP com PP 30, e ¥3000 vira ¥2000. No `3000`, aprenda dois golpes distintos em sequência e confira saldo ¥1000 e ausência do primeiro golpe na lista de candidatos seguinte.
7. Use uma equipe com MEW nível 100 para conferir TRANSFORM, MEGA PUNCH, METRONOME e PSYCHIC conforme os golpes que ele já conhece; MEGA PUNCH desaparece se for conhecido. Use Primeape nível 45 para confirmar que SCREECH aparece mesmo depois do par de THRASH nível 46 nos dados. Teste um Pokémon evoluído para confirmar que golpes exclusivos da pré-evolução não entram.
8. Saia da casa, reentre, salve e recarregue uma cópia de teste. Confira golpes, PP, dinheiro e o serviço de Sara. Registre observações de cada ramo separadamente; até então, todos esses resultados permanecem pendentes.
