# Investigação de memória para a Bag

## Conclusão

A opinião é válida como incentivo para escolher um cartucho maior ou aproveitar
memória já disponível. O jogo executa no espaço de endereçamento do Game Boy.
Alocar bytes no assembly sem mudar o hardware ou o layout pode deslocar dados
e corromper a pilha. Como não há jogadores ativos, podemos escolher um formato
novo de save e descartar compatibilidade antiga. Essa decisão elimina a
migração proposta no plano anterior.

## Evidência do checkout

HEAD `238880a8aeb31f21dc4c714d43efee595142ff1a`, com alterações locais.
Inspeção de `pokeyellow.gbc` e `pokeyellow.map` preexistentes. Não foi
estabelecida identidade por hash entre esses artefatos e o código atual.

| Recurso | Evidência do artefato | Consequência |
| --- | --- | --- |
| WRAM | `pokeyellow.map` mostra $C000–$DFFF ocupado, TOTAL EMPTY $0000 | A Bag não tem espaço livre declarado para crescer no layout atual. |
| Pilha | `layout.link` fixa Stack em $DF15, reserva $EB bytes; `home/init.asm` inicializa SP em wStack | A reserva é usada pela pilha. Seu uso máximo exige medição antes de reduzir. |
| SRAM banco 0 | $07A8 bytes vazios após Sprite Buffers | Candidato a área de trabalho, sujeito a auditar acessos diretos e rotinas de sprites. |
| SRAM banco 1 | $049C bytes vazios após Save Data | Candidato a armazenamento salvo, com checksum e inicialização próprios se ficar fora de sGameData. |
| SRAM bancos 2 e 3 | $05AD bytes vazios em cada banco após caixas | Candidatos adicionais, com seleção de banco e cuidados com checksums de caixas. |
| ROM | arquivo de 2 MiB, cabeçalho $06 de tamanho; vários bancos com espaço vazio no mapa | Código e tabelas podem ser distribuídos em ROMX. ROM é somente leitura durante o jogo. |

O cabeçalho observado tem CGB $80, tipo $1B (MBC5+RAM+BATTERY) e RAM $03
(32 KiB). `Makefile` configura MBC5+RAM+BATTERY e -r 03. Os valores vazios
são espaço declarado pelo linker, sujeitos a auditoria de uso indireto.
A SRAM de snapshots de Pokémon e os buffers existentes são reservados e
continuam necessários. O mapa mostra espaço nos bancos 2 e 3 depois dos
checksums das caixas, não dentro dos dados dessas caixas.

## Limites físicos

A WRAM de um Game Boy clássico é 8 KiB. Em modo CGB há 32 KiB, com banco
fixo em $C000–$CFFF e bancos 1–7 selecionáveis em $D000–$DFFF pelo SVBK.
O projeto usa WRAM0 para o espaço atual. Usar bancos CGB adicionais exige
seleção e restauração do banco, inclusive em interrupções. A pilha atual está
em $Dxxx e mudaria de memória se o banco fosse trocado. Preservar compatibilidade
com DMG exigiria uma alternativa. O cabeçalho $80 indica suporte CGB e DMG.

O MBC5 permite até 8 MiB de ROM e 128 KiB de RAM externa conforme o chip e a
placa. A configuração atual declara 32 KiB de SRAM, em quatro bancos de 8 KiB.
Aumentar apenas o cabeçalho não cria RAM no cartucho físico. Emuladores e
cartuchos precisam suportar a configuração escolhida. A janela de SRAM é
$A000–$BFFF, compartilhada pelo banco selecionado. Código que chama rotinas
que trocam banco pode invalidar um ponteiro nessa janela.

Referências de hardware consultadas

- [Manual Nintendo MBC5](https://archive.gbdev.io/reinerziegler/cgbmbc5.pdf)
- [Pan Docs, registradores CGB](https://gbdev.io/pandocs/CGB_Registers.html)
- [Pan Docs, cabeçalho](https://gbdev.io/pandocs/The_Cartridge_Header.html)

## Alternativas propostas

1. **Menor mudança com custo de oportunidade.** Reduzir a capacidade do PC
   de 50 para 30 libera 40 bytes na WRAM para elevar a Bag de 20 para 40,
   preservando o formato contíguo de pares. Isso muda a capacidade do PC e
   requer novo save. Avaliar se a redução é aceitável. Verificar ainda o
   mapa de link e os efeitos de deslocamento de endereços.
2. **Preservar o PC e ampliar a Bag.** Explorar SRAM livre, inicialmente
   banco 1, para uma cópia salva e banco 0 para o estado de trabalho.
   Uma Bag de 100 posições usa 202 bytes incluindo contagem e terminador.
   Definir símbolos e limites com ASSERT em ram/sram.asm e layout.link.
   Introduzir rotinas de leitura e escrita que habilitem SRAM, selecionem
   e restaurem banco e estado de acesso. Reservar áreas separadas para
   trabalho e save evita que alterações sobrevivam automaticamente ao reset.
   Copiar no salvar/carregar e proteger os dados com checksum.
   Isso exige adaptar os leitores que hoje recebem ponteiros WRAM.
3. **WRAM adicional em CGB.** Possível se o projeto aceitar CGB obrigatório
   ou mantiver um caminho alternativo para DMG. Reavaliar pilha, interrupções
   e contratos de ponteiros antes de usar SVBK. É uma mudança maior de motor.
4. **Mais SRAM no cartucho.** Útil se os espaços atuais forem insuficientes.
   Requer novo tamanho no Makefile e validar hardware e emuladores.
   Aumentar ROM sozinho não resolve a Bag mutável.

Recomendo começar pela opção 2 se preservar o PC e ampliar bastante a Bag
forem prioridades. Para uma expansão modesta, comparar o custo da opção 1.
Nenhuma opção foi implementada ou validada em execução.

## Trabalho de implementação

- Em `engine/items/inventory.asm`, separar operações de lista e seleção
  de banco. Preservar os contratos de carry e testar pilhas de 99.
- Em `home/list_menu.asm` e `engine/menus/swap_items.asm`, revisar acesso
  por ponteiro, rolagem e troca. O deslocamento de pares é calculado em 8 bits
  em vários pontos. Com 128 posições, revisar também índices e Cancel.
- Auditar todos os acessos a wNumBagItems e wBagItems, incluindo
  `engine/menus/players_pc.asm`, `engine/menus/pc.asm`,
  `engine/events/pokemart.asm`, `engine/battle/core.asm`,
  `engine/battle/wild_encounters.asm` e scripts.
- Inicializar o estado de trabalho em jogo novo. Atualizar save/load e
  checksum em `engine/menus/save.asm`. Como saves antigos podem ser
  descartados, definir uma identificação do formato novo e rejeitar ou
  reiniciar saves incompatíveis com aviso. Não implementar conversão.
- Medir bancos no novo mapa de link e testar navegação, compras, descarte,
  depósito, retirada, batalha, Repel, salvamento e reinício com lista cheia.
  Usar save de teste novo e preservar arquivos existentes conforme AGENTS.md.

As lições de `docs/licoes-aprendidas.md` reforçam conferir índices após
comparações e restaurar bancos corretamente. Nenhum build ou teste de jogo
foi realizado nesta investigação.
