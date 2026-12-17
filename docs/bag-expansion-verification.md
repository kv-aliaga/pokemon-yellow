# Bag com 100 posições

## Layout e contratos

Referência inicial do checkout `238880a8aeb31f21dc4c714d43efee595142ff1a`.
Os endereços abaixo vêm dos símbolos dos dois builds desta alteração.

| Região | Banco SRAM | Endereço CPU | Tamanho |
| --- | --- | --- | --- |
| `sBagWorking` | 0 | `$b858–$b921` | 202 bytes |
| `sBagSaveHeader` | 1 | `$bb64–$bb67` | 4 bytes |
| `sBagSaved` | 1 | `$bb68–$bc31` | 202 bytes |

Cada lista contém contagem, 100 pares de ID e quantidade e terminador `$ff`.
O cabeçalho contém assinatura `BG`, versão 1 e soma de 8 bits da lista.
O cabeçalho é publicado após a cópia. O carregamento valida o cabeçalho,
a soma, a contagem, os pares e o terminador antes de substituir a lista de
trabalho. Uma extensão inválida segue o caminho existente de dados corrompidos.
Quando a extensão está inteiramente apagada, o carregamento tenta recuperar
a lista legada de até 20 posições após validar o checksum principal e o
terminador. IDs inválidos e quantidades fora de 1–99 são descartados.
Uma extensão parcialmente inválida continua sendo rejeitada.

`wNumBagItems` permanece como contagem espelhada e identificador da Bag
para as interfaces compartilhadas. O espaço legado em WRAM preserva os
deslocamentos do save principal. As rotinas de inventário selecionam o banco
da lista durante a operação. A cópia salva só é atualizada ao salvar.
O PC conserva 50 posições em WRAM e seus caminhos originais de acesso.
As reservas foram colocadas após a Hall da Fama e após os registros de
Pokémon liberados, respectivamente. As asserções de montagem verificam
os limites dos bancos.

## Verificação executada

- Inspeção de referências de inventário, menus, compras, PC, batalha,
  Repel, inicialização e caminhos de save. O carregamento inválido usa a
  mensagem existente de dados corrompidos.
- `make yellow yellow_debug` concluiu os dois alvos com RGBDS 1.0.4.
  Os símbolos dos dois builds mostram o mesmo layout acima e
  `wNumBagItems = $d31c`.
- Testes de rotinas executadas na CPU em PyBoy passaram nos dois ROMs.
  Cobrem listas de 0, 1, 20, 99 e 100 posições, inserção sem espaço,
  pilhas e duplicatas, remoção, troca e combinação, PC cheio,
  seleção de Repel além da posição 20, save, reload e checksum inválido.
- Gameplay observado em PyBoy sem janela, com cópias temporárias de
  um save e estados de inventário preparados para teste. Foram observados
  abertura pelo Start, rolagem até Cancel com 100 posições, troca entre
  primeiro e último itens, salvamento e reinício com a lista cheia,
  compra e venda no balcão e uso de Master Ball pelo menu de batalha.
  Esses testes não cobrem todos os caminhos de interface.
- O save atual da raiz permaneceu inalterado, com SHA-256
  `a94c6a1ce21eac3868fcb731507e87e2071f8424403d512daa89189c6aa37db5`.

Para repetir os testes de rotina após instalar PyBoy em um ambiente Python
compatível, execute na raiz

```sh
make yellow yellow_debug
python tools/test_bag_storage.py pokeyellow.gbc pokeyellow.sym
python tools/test_bag_storage.py pokeyellow_debug.gbc pokeyellow_debug.sym
python tools/test_pikachu_tutorial.py pokeyellow.gbc pokeyellow.sym
python tools/test_pikachu_tutorial.py pokeyellow_debug.gbc pokeyellow_debug.sym
```

## Correção do tutorial e recuperação

O tutorial de captura com Pikachu usa uma lista em ROMX no banco da
batalha. A impressão da lista passou a executar em outro banco e lia bytes
desse banco. A leitura agora usa o banco de origem e o restaura ao terminar.
Uma reprodução desde jogo novo alcançou a seleção da Poké Ball e o laboratório
nos dois builds. O teste automatizado verifica esse percurso em PyBoy.

Uma cópia do save atual tinha checksum principal válido, extensão apagada
e dois IDs inválidos `$63` na lista legada de 20 posições. A recuperação
carregou os 18 pares válidos. Em PyBoy, salvar e recarregar a cópia produziu
uma extensão válida com 18 posições. O arquivo original permaneceu intacto.

## Verificação gráfica pendente

A habilidade computer-use e a sessão gráfica de Emulicious não estavam
disponíveis para esta execução. Os testes acima não representam testes em
Emulicious ou hardware. SameBoy fica para verificação humana.

Em Emulicious, carregue o ROM e o símbolo correspondentes com uma cópia do
save de teste. Abra a Bag pelo Start, role até Cancel, troque itens distantes
e descarte uma pilha. Use um item comum e um item-chave. Em um Poké Mart,
compre e venda itens, incluindo uma pilha próxima de 99. No PC pessoal de
um Centro Pokémon, deposite e retire itens e tente depositar com o PC cheio.
Em batalha, abra a Bag e use uma Poké Ball. Fora de batalha, use Repel,
caminhe até expirar e confirme a reutilização com tipos diferentes na Bag.
Salve com 100 posições, reinicie e confira a ordem e as quantidades.
Altere a lista sem salvar e reinicie para conferir o último save.
Em jogo novo, confira a Bag vazia e receba um item de um NPC.
Confira também equipe, Pokédex, caixas, flags e itens do PC após salvar e
continuar. O teste de extensão inválida foi feito na rotina automatizada.
