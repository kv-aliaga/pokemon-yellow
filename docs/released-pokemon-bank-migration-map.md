# Card 21 — mapa de migração do banco de Pokémon liberados

## Escopo e evidência

Checkout Pokémon Yellow, revisão 1fba0135 com alterações locais pré-existentes. O comportamento descrito vem da leitura dessas alterações. O banco solicitado é de **ROM**, para código e tabelas constantes. Registros de solturas são dados mutáveis e precisam de armazenamento separado. A capacidade-alvo é 100 registros simultâneos, inclusive indivíduos da mesma espécie.

A documentação anterior está em [card 21](released-pokemon-card-21-verification.md) e [pesquisa](released-pokemon-research.md). O mapa abaixo orienta a implementação e deixa a escolha final dos arquivos ao implementador. Nenhum build ou teste foi executado nesta análise.

## Inventário e contrato

Cada registro contém rota, espécie, nível final e apelido de NAME_LENGTH bytes. A soltura sorteia o nível e a evolução uma vez. Não há identidade individual além do registro e de sua posição. Os campos são suficientes para o comportamento atual, que recria o Pokémon no encontro. Verifique se dados adicionais de um indivíduo passam a ser exigidos antes de mudar o formato. 100 × (3 + NAME_LENGTH) = 1.400 bytes com NAME_LENGTH = 11. A estrutura atual de três registros e metadados ocupa a área reservada de 56 bytes de wMainData. Os seis bytes de trabalho e o índice de batalha devem continuar em WRAM pequena e transitória.

| ID | Área candidata e exemplos | Força | Convenção relevante | Incerteza |
|---|---|---|---|---|
| B01 | main.asm, layout.link, engine/pokemon/released_pokemon.asm; seções ROMX existentes | Padrão repetido | Colocar código e tabelas juntos em seção nomeada, fixar banco pelo linker e usar farcall nas fronteiras | Banco físico livre depende do mapa do build atual |
| B02 | ram/sram.asm, ram/wram.asm; sGameData e bancos de boxes | Regra explícita do layout e padrão observado | Preservar offsets antigos, símbolos e limites por ASSERT | Confirmar ausência de acessos por endereços literais e espaço no link final |
| B03 | engine/menus/save.asm; SaveGameData, LoadMainData, CalcCheckSum | Padrão repetido | Habilitar SRAM, selecionar banco, copiar e desabilitar; manter carry dos caminhos de checksum | Identificar todas as entradas de save/load antes de definir a transação |
| B04 | engine/pokemon/bills_pc.asm; ReleasedRegister | Evidência direta | Registrar após confirmação e antes de remover do box; preservar wWhichPokemon | Verificar falhas de registro e associação antes de qualquer remoção |
| B05 | engine/battle/wild_encounters.asm, ReleasedSelectEncounter | Evidência direta | Integrar caminhada/Surf no fluxo existente, respeitar Repel e limpar marcador em toda batalha | Custo da busca com 100 e distribuição precisam de medição |
| B06 | engine/battle/core.asm, init_battle.asm, add_mon.asm; ReleasedCopyNickname, ReleasedApplyBattleData, ReleasedConsumeRecord | Padrão local | Reaplicar dados após recargas e remover só após armazenamento bem-sucedido | Conferir Transform, equipe/box, falha e caminhos alternativos |
| B07 | tools/test_released_pokemon.py | Evidência direta | Testes de rotinas com PyBoy e estado controlado | Não substituem verificação visual ou de fluxo completo |

## ROM e chamadas

Leia docs/GLOSSARY.md para banco/PC e examine home/bankswitch2.asm e macros de farcall antes de alterar chamadas. A seção Released Pokemon é ROMX sem banco fixo no código. Crie uma seção dedicada para a funcionalidade e escolha banco por layout.link após examinar ocupação e referências. Um banco livre dentro da imagem atual evita expansão. Se for necessário adicionar um banco físico além de $3F, valide o aumento de tamanho da imagem, cabeçalho, suporte MBC5 e resolução de BANK; não altere silenciosamente o tamanho da SRAM. Se escolher banco compartilhado com outras seções, registre a decisão e a folga. O mapa atual pode estar desatualizado.

Entradas de outros bancos precisam de chamadas bancadas; chamadas internas só são diretas quando o banco está selecionado. Confirme preservação de registradores e flags das macros. As leituras de EvosMovesPointerTable usam GetFarByte, incluindo evoluções por troca e cadeias. Revise também tabelas de rotas e referências ao banco de mensagens. O controlador de banco de ROM e o seletor de SRAM são independentes.

## Armazenamento e compatibilidade

O map de referência mostra SRAM banco 1 com prefixo $A000–$A597 reservado (1.432 bytes), dados do jogo a partir de $A598 e checksum principal em $B523. O sufixo $B524–$BFFF oferece 2.780 bytes. São endereços observados no map existente, sujeitos a confirmação no novo link. O prefixo comporta uma cópia de 1.400 bytes e até 32 bytes de metadados. O sufixo comporta uma segunda cópia. O banco 0 contém buffers de sprites e Hall of Fame até $B857 no map consultado. Bancos 2 e 3 contêm boxes e checksums. O cabeçalho atual declara 32 KiB de SRAM.

Candidato preferido, sujeito à auditoria de uso, é reservar explicitamente no banco 1 um snapshot salvo no prefixo e uma área de trabalho no sufixo. Manter sGameData e seu checksum nos mesmos offsets. Declarar limites e ASSERTs no assembler/linker. A seção reservada antiga precisa ser repartida mantendo tamanho e offsets. Auditar usos de SRAM por símbolos, endereços literais, rotinas de limpeza, troca de boxes, Hall of Fame e descompressão. A área de trabalho e o snapshot devem ter cabeçalho próprio com versão, assinatura e integridade. O checksum principal cobre somente sGameData até sGameDataEnd. Não presume integridade das áreas novas.

Durante a sessão, soltura e captura modificam a área de trabalho. Ao salvar, copiar para o snapshot junto ao fluxo real de SaveGameData; ao continuar, carregar apenas o snapshot validado para a área de trabalho. Reiniciar sem salvar deve recuperar o último save, inclusive equipe e registros coerentes. Um save antigo pode conter lixo nas áreas reservadas. Valide primeiro o checksum principal e depois o formato da extensão. Para saves legados do card 21, importar até três registros da assinatura antiga em wMainData, após validar campos. Para saves anteriores ao card, inicializar vazio. Extensão inválida deve ter recuperação definida e documentada, preservando o save principal válido. Evitar reimportação de registros já removidos. Definir ordem de gravação, invalidação e confirmação para reduzir exposição a gravações interrompidas. O save original não é transacional, portanto não há garantia de recuperação de uma interrupção em qualquer ponto.

Centralizar acesso com seleção explícita de banco, habilitação e fechamento consistentes. EnableSRAM não seleciona banco; DisableSRAM altera A e preserva flags. LoadMainData chama ReleasedValidateSave enquanto SRAM está habilitada. Evitar fechar ou mudar o banco de um chamador que ainda precisa dele. Projetar contratos de entrada/saída ou chamar após fechar o acesso externo. Não manter SRAM aberta durante chamadas a rotinas que a reconfiguram. Avaliar interrupções e estados de seleção. Limpeza geral percorre os quatro bancos. Nunca alocar 1.400 bytes adicionais em WRAM sem demonstrar espaço e ausência de sobreposição.

## Algoritmos e riscos

- ReleasedEnsureRecords usa contador de 8 bits para limpar a área. Usar contagem de 16 bits ou blocos e verificar limites. ReleasedRecordAddress hoje soma 14 repetidamente. Considerar índice de 16 bits ou ponteiro incremental, verificando as fronteiras 0 e 99.
- ReleasedSelectEncounter usa AND 3 para sortear ordinal. Com mais de quatro registros isso deixa indivíduos inalcançáveis. Sortear uniformemente em 0..N-1 por rejeição e contar apenas os registros da rota. Preservar chance de 10% quando há registros e garantir que todos sejam elegíveis. Evitar percorrer 100 registros em encontros descartados quando possível, sem alterar a distribuição.
- wReleasedBattleIndex é índice de base 1, portanto 1..100 cabe em byte. Zero continua indicando encontro comum. Preservar a posição até captura concluída. Não compactar registros durante batalha sem atualizar o índice.
- ReleasedEvolve e o cálculo de nível usam temporários compartilhados. Preservar os contratos de Random, GetFarByte e CopyData. Duplicatas precisam permanecer independentes.
- Checar lotação antes de remover do box. Na posição 101, recusar com mensagem e manter o Pokémon. Reutilizar somente slots livres. Validar rota, espécie, nível e tamanho do apelido sem apagar registros válidos adjacentes.
- Medir custo de varredura e cópias no pior caso. Usar avanço de ponteiro e metadados pequenos se necessário. Confirmar que não há cópia integral a cada passo ou encontro.

## Cobertura requerida

Verificar migração de save anterior ao card, save legado com três registros e save novo com 100. Testar save/load repetido, reinício sem salvar após soltura e captura, novo jogo, assinatura inválida, checksum de extensão inválido e limites 99/100/101. Preservar equipe, boxes, Hall of Fame e sprites. Testar mesma espécie com apelidos diferentes, rotas diferentes, 100 na mesma rota e distribuição alcançando os últimos slots. Manter regras de nível 0–5, teto 100, evolução por nível/troca e pedras, taxa de captura, Master Ball e exceção de taxa mínima.

Cobrir encontros comuns, Surf, pesca, roteiros, Repel ativo/expirando, fuga, derrota, falha de captura, Transform e armazenamento na equipe e no box. Inspecionar mapa de link, limites das seções, tamanho/cabeçalho e chamadas bancadas. Separar testes de rotina, build e observação em emulador. Para interface e gameplay, seguir AGENTS.md e registrar passos reproduzíveis onde faltar Emulicious.
