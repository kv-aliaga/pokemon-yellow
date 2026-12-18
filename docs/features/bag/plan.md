# Expansão da Bag de Pokémon Yellow

## Decisão proposta

É viável aumentar a capacidade e organizar a interface. O escopo acordado em
`docs/project/spec.md` coloca a melhoria na V2 e deixa o formato em aberto.
Uma expansão simples da lista pode servir de primeira entrega. Recomendo
prototipar 40 posições e categorias com o mesmo armazenamento, antes de
decidir por uma mudança de formato. Quarenta é uma hipótese de design.

## Base da investigação

Checkout local HEAD `238880a8aeb31f21dc4c714d43efee595142ff1a`, com alterações
locais preexistentes. O código deste checkout é a autoridade para os detalhes
abaixo. Referência externa consultada: [pret/pokeyellow](https://github.com/pret/pokeyellow/tree/b452f2ab07185075140061c5084ab866d5e4a794),
HEAD remoto resolvido por `git ls-remote`; a página de
[WRAM](https://github.com/pret/pokeyellow/blob/b452f2ab07185075140061c5084ab866d5e4a794/ram/wram.asm)
foi consultada via busca. Não foi feita comparação integral entre revisões.

## Onde ficam os dados

- `constants/menu_constants.asm` define `BAG_ITEM_CAPACITY = 20` e
  `PC_ITEM_CAPACITY = 50`.
- `ram/wram.asm` declara `wNumBagItems` seguido de `wBagItems`. Cada posição
  contém ID e quantidade, com terminador $FF após a lista. A reserva da Bag
  é 1 + 2×20 + 1 = 42 bytes incluindo a contagem. A quantidade por posição
  chega a 99. O PC usa `wNumBoxItems` e `wBoxItems` separadamente.
- `ram/sram.asm` reserva `sMainData` com o tamanho de `wMainDataStart` a
  `wMainDataEnd`. `engine/menus/save.asm` copia o bloco inteiro no save e
  recalcula o checksum. A Bag está dentro desse bloco.
- `constants/item_constants.asm` define 83 IDs comuns ($01–$53), incluindo
  oito badges e dois IDs marcados sem uso, mais 5 HMs e 50 TMs ($C4–$FA).
  São 138 IDs nesses grupos, incluindo entradas especiais e sem uso. Os 14
  valores de andares ($54–$61) são usados em menus de elevador, e $00 é
  NO_ITEM. Isso não significa 138 itens obtíveis simultaneamente. Uma
  posição pode conter uma pilha e pilhas repetidas também ocupam posições.
  Para contar itens efetivamente obtíveis, auditar scripts, lojas, prêmios,
  pickups e comandos de teste, definindo antes se TMs e itens internos entram.
- Nomes, preços, flags de itens-chave e efeitos ficam em
  `data/items/{names,prices,key_items,tm_prices}.asm` e
  `engine/items/item_effects.asm`. Um novo banco de ROM pode acomodar código ou
  tabelas constantes se faltar espaço de ROM. Não amplia por si a RAM ou o
  save. Não há banco de dados externo para migrar.

## Alternativas

| Opção | Trabalho | Consequência |
| --- | --- | --- |
| Aumentar lista para 40 | T3, menor mudança | Mais posições, mesma navegação; altera layout do save se a reserva crescer no lugar. |
| Categorias com lista única | T3, interface adicional | Preserva uma fonte de verdade. Filtros precisam mapear índice visível para posição real. |
| Armazenamento novo por bolso ou tabela por ID | T3 de maior risco | Muda contratos de inserção, seleção, PC e save. Considerar quando capacidade/organização justificarem. |

Para apenas organizar, manter a lista e adicionar categorias por tabela de
IDs evita duplicar itens. Definir categorias de cura, captura, itens-chave,
TMs/HMs e outros, com categoria padrão e tratamento dos IDs especiais. Decidir
com o design se posições são globais ou por bolso e se itens-chave podem ser
depositados. Uma lista de 40 não comporta todos os IDs ao mesmo tempo.

## Mapa Sherlock

| IDs | Área e candidatos | Exemplos consultados | Força | Convenção e incerteza |
| --- | --- | --- | --- | --- |
| BAG-01 | `constants/menu_constants.asm`, `ram/wram.asm` | Bag e PC adjacentes | Padrão repetido | Reservas de pares e terminador. Capacidade final em aberto. |
| BAG-02 | `engine/items/inventory.asm`, `home/item.asm` | AddItemToInventory_, RemoveItemFromInventory_ | Padrão repetido | Entradas por HL, retorno carry; preservar contrato e registradores. |
| BAG-03 | `home/list_menu.asm`, `engine/menus/swap_items.asm`, `engine/menus/start_sub_menus.asm`, `engine/battle/core.asm` | DisplayListMenuID, PrintListMenuEntries, DisplayPlayerBag | Padrão repetido | Lista compartilhada, índice de rolagem e seleção. Decidir como traduzir filtros. |
| BAG-04 | `ram/sram.asm`, `engine/menus/save.asm` | SaveMainData, LoadMainData | Padrão observado do formato local | Cópia por tamanho e checksum; política de saves antigos em aberto. |
| BAG-05 | `engine/menus/players_pc.asm`, `engine/events/pokemart.asm`, `engine/battle/wild_encounters.asm`, `home/map_objects.asm` | depósito, venda, GetStrongestRepelInBag, IsItemInBag | Padrão repetido | Acesso direto à lista em alguns caminhos. Revisar todos os consumidores. |
| BAG-06 | `data/items/`, `engine/items/item_effects.asm` | key_items, nomes, uso de item | Padrão repetido | Metadados indexados por ID; classificação exata depende do design. |

Regra explícita de processo em `AGENTS.md` exige preservar alterações locais e
separar inspeção, build e gameplay. O mapa cobre os fluxos principais e deixa
a auditoria completa de referências e possíveis limites adicionais para a
implementação.

## Sequência de implementação

1. Registrar o contrato escolhido. Inventariar referências a
   `wNumBagItems`, `wBagItems`, `wListPointer`, `wWhichPokemon` e às
   constantes de capacidade. Incluir scripts, debug, compras, recompensas,
   consumo, Repel e itens-chave. Medir espaço real de WRAM/ROM/SRAM no mapa
   ligado da versão correspondente.
2. Projetar saves antes de aumentar a reserva. Mudar a constante no meio de
   Main Data desloca dinheiro e todos os campos seguintes no save. O checksum
   antigo cobre um comprimento diferente. Definir versão e identificação
   inequívocas, ler o layout antigo com seu tamanho e checksum originais,
   converter os campos por offsets, inicializar slots extras e validar IDs,
   quantidades e terminador. Escrever o novo checksum só após conversão.
   Preservar SRAM de caixas e o espaço reservado aos snapshots de itens em
   `ram/sram.asm`; auditar seus consumidores. Se não for possível identificar
   com segurança saves antigos, documentar a limitação e manter cópias.
3. Implementar capacidade no armazenamento e centralizar operações de
   adicionar/remover. Verificar lista vazia/cheia, pilhas de 99, excedente e
   falha sem mutação parcial. Conferir `GetQuantityOfItemInBag` e buscas que
   retornam a primeira pilha quando há duplicatas. Revisar inicialização em
   `engine/movie/oak_speech/init_player_data.asm`.
4. Revisar limites de índices. `home/list_menu.asm` e
   `engine/menus/swap_items.asm` dobram índices de 8 bits, e o menu usa
   Cancel como entrada virtual. Para 40 os deslocamentos cabem, mas para
   128 a multiplicação por dois transborda. Usar soma de 16 bits e auditar
   contagens, offsets, carry e limites antes de prometer mais. Conferir
   seleção e troca no começo, meio e fim.
5. Se categorias forem aprovadas, adicionar tabela de categoria por ID e
   interface de troca de categoria em entradas de Bag no mundo e na batalha.
   Manter índice real ao usar, vender, depositar ou trocar. Tratar categorias
   vazias, retorno do cursor, fechamento, itens consumidos e seleção após
   remoção. Não alterar menus genéricos de Pokémon, golpes, andares ou lojas
   sem necessidade. Verificar `wBagSavedMenuItem`, `wListScrollOffset` e
   `wMenuItemToSwap`. Reutilizar o contrato de desenho e fechamento de
   janelas existentes.
6. Se a expansão exigir código em nova seção ROMX, consultar `layout.link`,
   `Makefile` e mapa de link. Usar chamadas com troca de banco onde necessário
   e garantir que tabelas e ponteiros estejam acessíveis no banco correto.
   A lição de Kavhsao em `docs/quality/lessons.md` mostra por que um link
   válido pode selecionar dados do banco errado.

## Verificação planejada

Checagens estáticas de layout, limites, checksum e migração com cópias de
saves antigos e novos, incluindo Bag cheia, pilhas 98/99, PC cheio e
round-trip de campos fora da Bag. Comparar mapa/símbolos da mesma build.
Para builds futuros, seguir `AGENTS.md`, `docs/engineering/install.md` e `Makefile`, selecionar
save estável do cenário, preservar o original e registrar os alvos exatos.
Nenhuma ROM foi compilada nesta investigação.

Em cópias de saves, testar comprar, receber, usar, jogar fora, vender,
depositar e retirar itens; verificar dinheiro, quantidades, itens-chave,
TMs/HMs, Repel e Poké Balls em batalha. Abrir a Bag pelo Start e por batalha,
rolar até o fim, trocar posições, cancelar e voltar. Salvar, reiniciar e
carregar, conferir equipe, Pokédex, flags e caixas. Para categorias testar
bolsos vazios e remoção do último item visível. Em SameBoy a verificação
fica com o usuário. Para Emulicious seguir a exigência de GUI de AGENTS.md
quando essa verificação for solicitada.

## Lições aplicadas e limites

`docs/quality/lessons.md` mostra falhas de índice na navegação da party,
janelas de texto invisíveis e dados acessados no banco errado. Verificar o
valor gravado após comparações, o ciclo de vida da janela e o banco dos
ponteiros. A inspeção estática não comprova comportamento em jogo. A
capacidade desejada, a organização e a compatibilidade com saves anteriores
ainda dependem de decisão de design.

### Espaço e risco de linkedição

O `pokeyellow.map` já presente indica zero bytes vazios no banco WRAM0 e
1.180 bytes vazios no banco SRAM de Save Data. Esses artefatos preexistentes
não foram associados por hash ao código atual. São pistas para planejamento,
com necessidade de relink e conferência dos símbolos. Passar de 20 para 40
posições exige mais 40 bytes na reserva da lista. Avaliar reutilização segura
de buffers temporários ou outro desenho de armazenamento se faltar WRAM.
A folga da SRAM não garante espaço na WRAM nem compatibilidade de saves.
Não reduzir a pilha sem medir seu uso. Em uma solução por segmentos, adaptar
todos os leitores diretos antes de mudar o contrato da lista contígua.
