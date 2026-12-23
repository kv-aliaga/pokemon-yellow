# Estojo de TMs

O jogador recebe TM CASE ao iniciar uma partida. Ao carregar um save antigo sem o estojo, o jogo o adiciona à mochila. Nenhuma loja vende o estojo. Ele não pode ser guardado no PC, vendido ou descartado.

As TMs adquiridas aparecem no estojo em ordem de ID, de TM01 a TM67, independentemente da ordem de compra ou recebimento. As entradas sem saldo ficam ocultas. As 50 TMs originais preservam seus IDs e são reutilizáveis. As 17 novas usam contadores de até 99 unidades e perdem uma unidade após ensino concluído. HMs permanecem na mochila.

A compatibilidade está em [tm_compatibility.asm](../../../data/moves/tm_compatibility.asm). Os bits 0–49 correspondem às TMs originais, 50–54 às HMs e 55–71 às novas TMs. A forma Ghost Marowak usa sua própria linha.

Os contadores são mantidos em SRAM e salvos com assinatura e checksum. Ao carregar saves anteriores, as TMs físicas na mochila são transferidas para o estojo. A capacidade adicional da mochila permite inserir o estojo mesmo quando a mochila antiga estava cheia.

Os preços por loja estão em `TMShopPrices`, em [tms.asm](../../../engine/items/tms.asm). Pewter cobra ¥2000, Cerulean ¥3000, Vermilion ¥4000, Celadon ¥5000 e Indigo Plateau ¥6000. Os requisitos e estoques constam na seção 3 da proposta.

## Verificação

Os testes controlados `test_starting_tm_case.py`, `test_bag_storage.py`, `test_tm_purchase.py`, `test_tm_teaching_flow.py` e `test_expanded_tm_save.py` verificam inicialização, migração, ordenação das 67 entradas, compra, ensino e persistência nos ROMs compilados.

## Verificação manual

Inicie uma partida e abra a mochila antes de comprar qualquer coisa. Confira TM CASE e visite uma loja para confirmar que ele não está à venda. Em uma campanha com dinheiro e insígnias suficientes, adquira TMs fora de ordem e confira a ordem numérica no estojo. Ensine uma TM original duas vezes. Para uma nova, cancele a seleção ou a substituição de golpe e confira o saldo. Conclua o ensino e confira o consumo. Salve, reinicie e confira o estojo e os golpes. Em uma cópia de um save antigo com TMs na mochila, confira a migração ao carregar.
