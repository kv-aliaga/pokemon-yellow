# Abas da Bag

A Bag mostra as abas ALL, BALLS, MEDICINE, KEY ITEMS e OTHER. Use esquerda
e direita para alternar. A lista ALL mantém a ordem original. TMs e HMs
continuam no estojo próprio e conservam seu fluxo de uso.

As abas são visualizações do inventário de trabalho. Uma tabela temporária
em SRAM associa cada posição visível à posição real. Selecionar e trocar
itens usa essa associação. A capacidade, o formato salvo e os efeitos dos
itens permanecem iguais. Ao abrir a lista, a aba inicial é ALL.

## Verificação

- `tools/test_bag_tabs.py` verifica classificação, índices, terminador e
  troca de itens nos dois builds.
- `tools/test_bag_tabs_ui.py` abre a Bag pelo menu Start em PyBoy com uma
  cópia do save, alterna as cinco abas e seleciona um item filtrado. As
  imagens podem ser gravadas com a variável `BAG_TAB_SCREENSHOTS`.
- Para verificar em Emulicious, abra Start → Item, alterne as abas, use
  uma Poké Ball em batalha, use um medicamento e troque dois itens com
  SELECT. Confira também abas vazias, salvar/recarregar, venda e depósito
  no PC. SameBoy fica para teste humano.
