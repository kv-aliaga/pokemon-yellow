# Pesquisa sobre a expansão da Bolsa

## Base e limites

Inspeção do checkout Yellow, revisão `238880a8aeb31f21dc4c714d43efee595142ff1a` (origin kv-aliaga/pokemon-yellow). As alterações locais existentes foram preservadas. Nenhuma ROM foi compilada e nenhum comportamento foi observado em emulador. As referências abaixo são arquivos deste checkout.

## Onde estão os dados

- `constants/menu_constants.asm:1-2` fixa 20 posições na Bolsa e 50 no PC. Uma posição armazena ID e quantidade. `ram/wram.asm:1973-1975` reserva um byte de contagem e 41 bytes para pares e terminador, total de 42 bytes. O PC usa `wNumBoxItems` e `wBoxItems` em `ram/wram.asm:2188-2190`, total de 102 bytes.
- A lista termina em `$ff`. `engine/items/inventory.asm` implementa inserção e remoção, distingue Bolsa e PC pelo endereço e limita pilhas a 99. A mesma rotina pode criar outra pilha quando o total chega a 100. Portanto, 20 posições não significam 20 espécies de itens distintas garantidas. Auditar pilhas duplicadas e buscas que retornam apenas a primeira, como `engine/items/get_bag_item_quantity.asm`, antes de alterar essa regra.
- `ram/wram.asm` coloca a Bolsa dentro de `wMainDataStart` e `wMainDataEnd`. `ram/sram.asm` dimensiona `sMainData` pelo tamanho da região; `engine/menus/save.asm` copia a região e calcula checksum. A SRAM contém ainda dados de snapshots próprios desta hack e caixas de Pokémon. Aumentar a região altera offsets e tamanho do save, inclusive offsets de campos posteriores. O ASSERT da SRAM em `ram/sram.asm` limita o fim do banco de save. Não pressupor compatibilidade com saves antigos.
- `engine/movie/oak_speech/init_player_data.asm` inicializa listas vazias. `engine/menus/start_sub_menus.asm` aponta o menu para `wNumBagItems`; `home/list_menu.asm` lê a contagem, percorre pares, mostra quatro entradas e gerencia rolagem e troca. O menu de batalha e o PC compartilham mecanismos. `engine/menus/players_pc.asm`, `engine/menus/pc.asm`, `engine/events/pokemart.asm`, `home/give.asm` e `engine/battle/wild_encounters.asm` são candidatos para regressão.

## Quantos itens existem

`constants/item_constants.asm` define `NUM_ITEMS = 83` IDs de $01 a $53. Esse número inclui oito IDs de insígnias e dois IDs marcados não usados ($2c e $32). Há ainda 5 HMs e 50 TMs ($c4 a $fa), definidos por macros. São 138 IDs nesse conjunto se incluídos insígnias e espaços não usados, ou 128 excluindo esses dez. Isso é uma contagem estrutural, não uma contagem de itens obtíveis em gameplay. Alguns IDs, como Pokédex e Safari Ball, têm usos especiais. O $32 tem nome PP UP na tabela apesar do comentário unused na constante. `data/items/names.asm` contém nomes e `data/items/key_items.asm` flags. Os 14 IDs de andares ($54–$61) são auxiliares e ficam fora da contagem de itens. `$00` e `$ff` são sentinelas. A lista de obtíveis exige inventário de scripts, lojas, itens ocultos e regras especiais.

## Viabilidade e riscos

O escopo `agents/PROJECT_SPEC.md` §4.4 e §5 coloca organização da Bolsa em V2, com solução em aberto e classificação T3 conforme o impacto. Uma mudança de capacidade pode começar pela constante e pelo layout, mas requer verificar espaço real de WRAM/SRAM, limites de contadores e aritmética de índices, menu e compatibilidade de saves. Consultar símbolos/mapa de link para medir espaço; não assumir espaço livre. Um sistema de categorias pode filtrar índices mantendo uma única lista persistente. Bolsas independentes exigem regras de capacidade, armazenamento e migração próprios. Para itens novos, IDs e tabelas têm limites independentes da capacidade de posições.

As lições em `docs/licoes-aprendidas.md` enfatizam testar a interface em execução, preservar saves e separar build de gameplay. A mudança deve conferir navegação, cancelamento, troca de posições, uso, descarte, compra, depósito e retirada, com listas vazias e nos limites. Em caso de migração, validar checksum e versão do save antes de interpretar offsets novos e prever falha segura. O desenho exato depende da escolha de capacidade, categorias e política de compatibilidade.
