# Card 21 — capacidade, bancos e saves

Pesquisa estática de `pret/pokeyellow` em `1fba01354fdbc7a87f99ed73014988ef7116ebfb` com alterações locais em andamento. O `pokeyellow.map` existente é um artefato de build, cuja correspondência exata com o código em edição não foi verificada nesta pesquisa. Os endereços abaixo usam esse mapa e devem ser conferidos no próximo link autorizado.

## Hardware e ROM

O [manual Nintendo CGB MBC5 de 1998](https://archive.gbdev.io/reinerziegler/cgbmbc5.pdf), pp. 1–4, descreve bancos ROM de 16 KiB, até 512 bancos, e RAM até 16 bancos de 8 KiB. O registrador $2000–$2FFF seleciona os oito bits baixos do banco ROM e $3000–$3FFF o nono bit. $4000–$5FFF seleciona o banco RAM e $0000–$1FFF habilita acesso. O manual recomenda desabilitar RAM quando não utilizada. Referência complementar [Pan Docs MBC5](https://github.com/gbdev/pandocs/blob/728441ad545534989550d3f6c39782af43800b3b/src/MBC5.md), revisão consultada pelo GitHub em 2026-12-16.

O [Makefile](../../../Makefile) usa MBC5+RAM+BATTERY e `-r 03`, 32 KiB de RAM. A ROM existente tem 1.048.576 bytes, 64 bancos. [layout.link](../../../layout.link) lista ROM0 e ROMX até $3F. [BankswitchCommon](../../../home/bankswitch2.asm) escreve somente `rROMB` em $2000 e guarda banco em um byte. Assim, adicionar um banco $40 cabe no mecanismo atual de oito bits se o bit alto permanecer zero. Uma ROM que utilize $40 precisa capacidade física de 2 MiB e cabeçalho/padding adequados. Fixar a seção `Released Pokemon` em ROMX BANK[$40] e alinhar `layout.link` é uma opção. Bancos a partir de $100 exigiriam revisar os mecanismos de troca e armazenamento de banco.

O mapa existente coloca `Released Pokemon` no banco $01, com $02DA bytes. Há espaços livres em outros bancos, por exemplo #19 decimal com $3F5F bytes livres no mapa consultado. Reutilizar um banco existente pode evitar expansão, desde que a seção caiba sem deslocar seções fixas. Se a seção continuar sem banco explícito, o linker pode realocá-la. Verificar `BANK()`, chamadas `farcall` e referências diretas entre bancos. O número do banco ROM não cria SRAM. Os tamanhos e posições finais dependem do link de cada alvo.

## SRAM e 100 registros

[ram/sram.asm](../../../ram/sram.asm) e [layout.link](../../../layout.link) alocam quatro bancos. No mapa existente, banco 0 contém buffers de sprites e Hall da Fama, banco 1 contém dados salvos, bancos 2 e 3 contêm boxes e checksums. Os espaços vazios exibidos são $07A8, $0ADC, $05AD e $05AD bytes respectivamente. O banco 0 é usado como memória de trabalho de imagens por [home/pics.asm](../../../home/pics.asm) e [home/uncompress.asm](../../../home/uncompress.asm). Os bancos de boxes não devem ter seus offsets deslocados.

O registro atual tem rota, espécie, nível e apelido de 11 bytes, portanto 14 bytes segundo [constantes de Pokémon](../../../constants/pokemon_data_constants.asm) e [constantes de texto](../../../constants/text_constants.asm). Cem registros ocupam 1.400 bytes. Em `ram/sram.asm`, o prefixo `ds $598` do banco 1 precede `sGameData` e equivale a 1.432 bytes. No mapa consultado, corresponde a $A000–$A597, com 32 bytes restantes após os registros. O sufixo $B524–$BFFF tem 2.780 bytes livres. É possível estudar um snapshot salvo no prefixo e uma cópia de trabalho no sufixo, com cabeçalhos e checksums independentes, preservando os offsets do save existente.

Gravar diretamente em um único registro SRAM a cada liberação ou captura altera o estado persistente imediatamente. Reiniciar sem salvar pode combinar a equipe antiga com os registros novos. Para preservar a semântica de salvar, inicializar a cópia de trabalho ao iniciar jogo novo ou carregar save, e copiar para o snapshot somente no fluxo de salvamento efetivo. [SaveGameData](../../../engine/menus/save.asm) chama SaveMainData, SaveCurrentBoxData e SavePartyAndDexData. SaveCurrentBoxData também é usado por outros fluxos, portanto não deve ser presumido como confirmação de salvamento. A cópia em andamento precisa ter validade própria e política para interrupção de energia.

O checksum original cobre `sGameData` até `sGameDataEnd`, segundo [save.asm](../../../engine/menus/save.asm), e usa soma complementada de um byte. Prefixo e sufixo ficam fora dessa região. Preservar o checksum original e validar separadamente assinatura, versão e integridade dos registros evita rejeitar saves anteriores. Uma assinatura sozinha não prova validade de dados antigos. Vincular o snapshot à identidade do save ou validar sua associação evita reutilizar registros de um jogo anterior. Se o snapshot não validar, inicializar vazio sem invalidar o save principal. Testar save antigo, jogo novo, salvar/carregar, reiniciar sem salvar, troca de box, Hall da Fama e interrupção durante cópia.

## Restrições de implementação

[ram/wram.asm](../../../ram/wram.asm) tem WRAM0 completamente ocupada no mapa consultado. Os 56 bytes reservados no estado original de Main Data comportam apenas três registros de 14 bytes com metadados. Não deslocar campos antigos para acomodar 100 registros. Usar acesso paginado à SRAM e scratch pequeno, verificando que nenhuma rotina chamada enquanto a RAM estiver aberta troca bancos, desabilita RAM ou utiliza buffers de imagem. Restaurar estado de banco conforme a convenção do projeto.

A implementação em edição de [released_pokemon.asm](../../../engine/pokemon/released_pokemon.asm) usa contadores de 8 bits para limpeza e sorteio com `and 3` para selecionar registros. Aumentar só a constante para 100 não basta. A limpeza deve lidar com 1.400 bytes e o sorteio deve cobrir todos os registros locais sem viés. O custo de percorrer 100 registros a cada passo deve ser medido em emulador. Definir comportamento ao atingir capacidade e remoção apenas após captura efetivamente armazenada.

## Limites

Nenhum arquivo de código foi alterado, nenhum build foi executado e nenhuma persistência foi testada em emulador. A alocação proposta é uma alternativa de projeto sujeita à auditoria dos usos do prefixo/sufixo e aos testes descritos.
