# Goal: NPC Kavhsao como HM Remover

## Objetivo

Adicionar Kavhsao como HM Remover na casa de descanso do Centro da Safari Zone, usando um sprite de overworld novo e exclusivo. O NPC se chama `Kavhsao` no jogo. O sprite existente do pescador e qualquer outro sprite compartilhado permanecem intactos.

## Aparência confirmada

- Homem branco com cabelo preto cacheado.
- Moletom preto e cinza com zíper, capuz abaixado, calça preta.
- Usar o sprite de overworld aprovado em `plan/kavhsao-sprite-reference.png` como guia visual.

## Execução

1. Leia `AGENTS.md`, consulte `docs/project/spec.md` para os limites do projeto e confira `git status --short`. Preserve todas as alterações preexistentes, especialmente as mudanças ainda não commitadas em `data/maps/objects/SafariZoneCenterRestHouse.asm`, `scripts/SafariZoneCenterRestHouse.asm` e `text/SafariZoneCenterRestHouse.asm`.
2. Inspecione o fluxo Yellow atual do Move Deleter e confirme o evento de Kavhsao em `SafariZoneCenterRestHouse`. Renderize o mapa com eventos e confira o objeto e a posição antes de mudar código.
3. Crie um PNG novo e separado para Kavhsao em `gfx/sprites/kavhsao.png`, com as poses e dimensões que o carregador de sprites móveis do jogo espera. Baseie a arte na referência aprovada e ajuste pixels manualmente para uma paleta e grade legíveis no Game Boy. Gere o arquivo `.2bpp` pelo fluxo RGBDS do projeto. Não sobrescreva nenhum asset de sprite existente nem altere definições de sprites compartilhados.
4. Registre Kavhsao com um novo `SPRITE_KAVHSAO`, acrescente sua entrada à tabela de ponteiros e inclua o gráfico na seção ROM apropriada, respeitando `assert_table_length`, layout de bancos e limite de slots de sprites carregados.
5. Altere somente o sprite do evento do HM Remover para `SPRITE_KAVHSAO`, mantendo-o nomeado `Kavhsao`. Atualize o diálogo atual que ainda diz `ERIK` para apresentar o nome correto. Preserve posição, comportamento e textos funcionais sobre esquecer golpes HM. Não adicione uma batalha: este evento usa apenas o sprite de overworld.
6. Execute os targets de ROM normal e debug documentados em `Makefile` a partir da raiz; mantenha ROMs, símbolos/mapas, `pokeyellow.sav` e logs na raiz. Dê nomes descritivos distintos a cópias de comparação ou builds intermediários, sem criar subpastas de build. Se for possível verificar no Emulicious seguindo as instruções do projeto, confirme o visual e a interação. Deixe SameBoy para verificação humana e anote passos reproduzíveis.

## Critérios de conclusão

- Existe um novo asset exclusivo `kavhsao.png` e seu `.2bpp`; os assets existentes compartilhados não foram modificados.
- O evento do HM Remover mostra Kavhsao e o diálogo o chama de `Kavhsao`.
- As alterações anteriores do usuário nos três arquivos do Rest House continuam preservadas.
- Os alvos de ROM normal e debug terminam com montagem, link e `rgbfix` completos; ROMs, símbolos/mapas e logs ficam na raiz do checkout.
- O relatório distingue compilação de verificação visual e gameplay; nenhum resultado não observado é descrito como testado.
