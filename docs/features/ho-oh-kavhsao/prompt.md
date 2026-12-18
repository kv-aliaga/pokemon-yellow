# Prompt: integrar Ho-Oh à equipe de Kavhsao

## Objetivo

Implemente Ho-Oh como uma espécie reconhecida pelo Pokémon Yellow deste checkout e coloque-o no lugar de Rapidash na equipe de Kavhsao. Ho-Oh deve ser excepcionalmente forte: seu total de atributos-base no modelo de cinco atributos de Yellow deve ser o maior da ROM, e ele deve receber um conjunto de quatro golpes muito forte que o motor existente consiga executar.

## Evidências obrigatórias

Antes de editar, leia `AGENTS.md`, `docs/project/spec.md`, `docs/quality/lessons.md` e `docs/features/ho-oh-kavhsao/research.md`. Trate o checkout local como fonte de verdade para Yellow. A pesquisa compara Yellow na revisão `126f0b6cffc7d1fdd27f085e46e4c6097ebefe9e` com `pret/pokecrystal` na revisão `96e5274b540c3b7f82be6622c18b6c419ea81f72`; use os arquivos e links fixados no relatório, sem substituir evidência por suposições de outros jogos.

## Limites de escopo já decididos

- Ho-Oh ocupa exatamente o lugar atual de Rapidash: quarto Pokémon, nível 87, preservando ordem e níveis dos outros cinco membros. Altere apenas o slot de Rapidash e os dados de golpes que precisam acompanhá-lo.
- Mantenha os outros cinco Pokémon, seus níveis, ordem e golpes atuais. Não reconstrua o time com base em efetividade contra Starmie; essa efetividade não é critério deste pedido.
- Ho-Oh é a espécie nova da equipe. Não coloque Mewtwo na equipe de Kavhsao; ele fica reservado para a lore posterior.
- Este trabalho não cria encontro selvagem, evento de captura ou rota de obtenção. Integre os dados necessários para a batalha e para as estruturas que o motor consulta; registre separadamente o trabalho futuro de disponibilização ao jogador.
- Mantenha tipos Fire/Flying conforme a fonte Crystal e conforme as constantes existentes em Yellow. Não altere a tabela global de tipos para facilitar esta batalha.
- Não crie um novo golpe nem um novo efeito de batalha. Use quatro golpes que já existam e funcionem neste Yellow.

## Implementação

1. **Preserve o checkout.** Execute `git status --short` antes de qualquer mudança e trate todas as alterações e arquivos não rastreados existentes como propriedade do usuário. Edite somente os arquivos necessários para Ho-Oh e Kavhsao; não reverta nem reorganize mudanças alheias.

2. **Converta os sprites de Crystal.** Baixe `gfx/pokemon/ho_oh/front.png` e `back.png` de `pret/pokecrystal` na revisão fixada acima. O frontal é uma tira de cinco quadros de 56×56; extraia o primeiro quadro para o sprite estático frontal de Yellow. Reduza o traseiro de 48×48 para 32×32 usando vizinho mais próximo e ajuste manualmente pixels que ficarem ilegíveis. Mapeie explicitamente as quatro cores indexadas de Crystal para os quatro tons DMG de Yellow; confira o resultado visualmente e preserve o fundo e o enquadramento esperados pelas imagens locais. Grave os PNGs fonte em `gfx/pokemon/front/` e `gfx/pokemon/back/`, seguindo a convenção de nomes do projeto. Gere prévias ampliadas por vizinho mais próximo para inspeção. Não use as imagens comprimidas `.lz` de Crystal como se fossem arquivos `.pic` de Yellow.

3. **Respeite o banco do sprite.** Escolha um índice interno realmente reservado só depois de verificar todas as referências. `UncompressMonSprite` escolhe o banco pela faixa do índice interno, não pelo ponteiro. Se usar `$1F`, as imagens devem ficar no banco `Pics 2`; se escolher outro índice, coloque ambos os sprites no banco que a rotina calcula ou atualize conscientemente a seleção e valide todos os limites de seção. Confirme que há espaço no banco no link.

4. **Integre a espécie nas tabelas.** Audite e atualize de forma consistente o ID interno, a constante da Pokédex, a tabela `BaseStats`, nomes, conversão índice↔Pokédex, ponteiros de evolução/golpes, grito, entrada e texto da Pokédex, ícone, paleta, ponteiros de sprite e asserts de comprimento. Use a extensão compacta local `DEX_HO_OH = 152` para este trabalho trainer-only e documente que o número nacional oficial é 250; mantenha esses conceitos distintos. Não crie lacunas 152–249 sem demonstrar que todas as telas e tabelas suportam Pokédex esparsa. Como Ho-Oh não evolui, sua entrada de evolução deve terminar corretamente. Reutilize um grito existente de Yellow e registre qual foi escolhido.

5. **Atributos deliberadamente máximos.** A fonte Crystal tem HP/Atk/Def/Speed/Sp. Atk/Sp. Def = `106/130/90/90/110/154`. Yellow armazena um único Special em um byte. Use `106/130/90/90/255` como conversão deliberadamente fortalecida: 255 é o máximo representável para Special e o total Yellow fica em 671. Confirme por leitura/cálculo que isso excede o maior total dos demais Pokémon no checkout (a pesquisa mediu Mewtwo em 590) e inspecione as fórmulas de atributos e dano para overflow ou saturação. Essa distribuição não é uma cópia literal dos seis atributos de Crystal; preserve essa justificativa em comentário/documentação junto aos dados.

6. **Golpes de Ho-Oh.** Use, nesta ordem, `FIRE_BLAST`, `THUNDERBOLT`, `EARTHQUAKE`, `RECOVER`. Todos existem no motor Yellow; o conjunto é uma composição de chefe, não uma alegação de legalidade de aprendizagem em Crystal. Configure os quatro golpes explicitamente para o quarto Pokémon de Kavhsao em `data/trainers/special_moves.asm`, mantendo todos os índices coerentes com a equipe. Inspecione como a IA atual (`LanceAI` e as escolhas `1, 2, 3`) seleciona golpes e verifica recuperação; se Recover não for escolhido de forma funcional, acrescente apenas a lógica específica necessária para Kavhsao, sem alterar o comportamento de outras classes.

7. **Troque apenas Rapidash na equipe.** Em `KavhsaoData`, substitua o quarto integrante por Ho-Oh mantendo o nível 87 e os outros cinco pares nível/espécie intactos. Atualize os overrides de golpes desse slot e remova os quatro overrides antigos de Rapidash. Não altere o mapa, gatilho de batalha, música, diálogo ou os outros membros da equipe.

8. **Cheque referências derivadas.** Procure limites fixos `151`, tabelas que usam `NUM_POKEMON`, arrays `wPokedexSeen`/`wPokedexOwned`, avaliações de Pokédex, depuração, SRAM/checksum e qualquer rotina que trate índices MissingNo como casos especiais. Expanda os dados necessários para que ver Ho-Oh na batalha não leia fora das tabelas nem corrompa flags/save. Não invente aquisição para o jogador nesta tarefa.

## Verificação e conclusão

- Confirme por inspeção que os PNGs finais têm 56×56 frontal estático e 32×32 traseiro, quatro tons DMG válidos, e que o preview mantém Ho-Oh reconhecível. Confira que os `.pic` são gerados pelo fluxo local `PNG → .2bpp → tools/pkmncompress → .pic`.
- Confirme que cada tabela fecha seus `assert_table_length`, os ponteiros de sprites apontam para o banco correto, o total de Ho-Oh é o maior e o quarto slot de Kavhsao tem os quatro golpes definidos.
- Se for compilar, faça isso da raiz conforme `AGENTS.md` e `Makefile`, usando o `pokeyellow.sav` conhecido como estável e sem alterá-lo. Se ele não existir ou não for adequado, pare antes da compilação. Mantenha ROM, `.sym`, `.map` e log na raiz; não crie `builds/`.
- Separe no relatório final inspeção estática, sucesso de assemble/link e comportamento observado em jogo. Não descreva um teste não executado como aprovado. Forneça passos de jogo para conferir a entrada na batalha, sprite frontal/traseiro, nome, atributos e quatro golpes. Preserve o teste SameBoy para o usuário conforme `AGENTS.md`.

## Critérios de aceite

1. Ho-Oh substitui somente Rapidash no quarto slot de Kavhsao, no nível 87; os outros cinco membros e níveis não mudam.
2. Mewtwo não aparece na equipe de Kavhsao.
3. O total de atributos-base de Ho-Oh no modelo Yellow é o maior da ROM, sem overflow nas fórmulas verificadas.
4. Os sprites Crystal convertidos são carregados no banco correto, com orientação, tamanho e tons compatíveis com Yellow.
5. O motor reconhece nome, tipos, atributos e golpes; `FIRE_BLAST`, `THUNDERBOLT`, `EARTHQUAKE` e `RECOVER` correspondem ao Ho-Oh na batalha.
6. As alterações ficam limitadas à integração de Ho-Oh e à troca de Rapidash, sem regressões nos dados dos outros cinco membros.
