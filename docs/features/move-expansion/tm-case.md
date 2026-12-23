# Estojo de TMs

Os tickets #91–#94 mantêm os itens físicos TM01–TM50 e HM01–HM05. Os 17 novos números são entradas virtuais do balcão e do estojo. A primeira compra adiciona o estojo à mochila, inclusive em saves antigos. Se a mochila estiver cheia, a compra não altera o dinheiro nem os contadores. O estojo exibe apenas entradas com saldo e consome uma unidade depois de ensinar com sucesso.

A tabela de compatibilidade em [tm_compatibility.asm](../../../data/moves/tm_compatibility.asm) usa nove bytes por registro. Os bits 0–49 correspondem às TMs originais, 50–54 às HMs e 55–71 às novas TMs. A linha adicional de Ghost Marowak é selecionada pelo identificador de forma quando disponível. O índice de movimentos em [tmhm_moves.asm](../../../data/moves/tmhm_moves.asm) preserva as identidades originais dos itens.

O espaço legado da mochila em `wMainData` fornece os 17 contadores de trabalho. O save mantém uma cópia independente com assinatura TM e checksum de soma de oito bits, em `sExpandedTMHeader` e `sExpandedTMCounts`. O carregamento zera os contadores se a extensão estiver ausente ou inválida. O limite é 99 por entrada. No build isolado os símbolos SRAM foram 01:bc32 e 01:bc35, respectivamente. A cópia principal mantém o tamanho original.

Os balcões cobram os valores definidos em `TMShopPrices`, em [item_price.asm](../../../home/item_price.asm). Pewter cobra ¥2000, Cerulean ¥3000, Vermilion ¥4000, Celadon ¥5000 e Indigo Plateau ¥6000. Os três primeiros exigem, respectivamente, Boulder Badge, Cascade Badge e Cascade Badge com HM Cut. Indigo exige as oito insígnias. A distribuição por balcão segue a seção 3 da proposta.

## Evidências

- `python3 tools/check_tm_distribution.py` conferiu as 154 linhas, as 50 identidades originais e as 17 novas contra a proposta.
- `make` concluiu montagem e link dos alvos `pokeyellow.gbc` e `pokeyellow_debug.gbc` na árvore isolada, com cópia do save estável. O SHA-256 da cópia e do save selecionado foi `5520f780bbe8aa3d5aa4436fede5528f229db9fabba8fd936a692c0127b8c278`.
- Não houve observação em jogo nesta etapa. Verificação manual pendente.

## Verificação manual

Em uma cópia do save, visite o balcão de Pewter antes e depois de Boulder Badge. Com dinheiro suficiente, compre TM51 e abra TM CASE na mochila. Selecione uma espécie incompatível, cancele e confirme que o saldo permanece. Ensine a uma espécie compatível com quatro golpes, cancele a substituição e repita aceitando. Confira PP e redução de uma unidade. Salve, reinicie e confira o saldo e o golpe. Repita em Cerulean, Vermilion, Celadon e Indigo após os respectivos requisitos. Confira uma TM original e uma HM reutilizável. Com dinheiro insuficiente, mochila cheia ou saldo 99, confirme que a compra não altera o saldo ou o dinheiro.
