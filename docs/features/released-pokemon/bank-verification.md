# Card 21 — banco ROM e 100 registros

## Resultado

A seção `Released Pokemon` foi fixada no banco ROM $40 em `layout.link`. Os pontos de integração continuam nos módulos de PC, encontros, batalha, captura e save. Os targets normal e debug geram ROMs de 2 MiB, com MBC5, cabeçalho de ROM $06 e SRAM de 32 KiB ($03).

Os 100 registros de 14 bytes ocupam 1.400 bytes por cópia. O banco SRAM 1 guarda o snapshot em $A000 (cabeçalho de 10 bytes seguido dos registros) e a cópia de trabalho em $B524. Os dados originais permanecem em $A598–$B523, incluindo o checksum. A disposição foi confirmada nos mapas dos dois links. Os bancos de sprites, Hall da Fama e boxes mantêm seus endereços.

O save principal guarda a versão e uma geração de 16 bits. O snapshot guarda assinatura, versão, geração, ID do jogador e soma de 16 bits dos registros. A cópia de trabalho é restaurada no carregamento. Solturas e capturas alteram apenas essa cópia até salvar. Saves antigos sem assinatura iniciam vazios. Saves do card 21 com assinatura de versão 1 importam os três registros antigos após validar seus campos. Um snapshot inválido é descartado e o save principal válido permanece carregável. O próximo save publica uma extensão nova.

A gravação invalida a assinatura do snapshot antes da cópia e a publica ao final. A geração e o ID reduzem a possibilidade de associar um snapshot antigo ao save errado. O formato principal continua usando seu checksum original e não oferece transação atômica. Uma interrupção pode invalidar o save principal ou perder os registros da extensão; somas e IDs também podem colidir.

## Verificações executadas

- `make -j4 yellow yellow_debug` concluiu montagem, link e pós-processamento para ambos. [Log](../../../build/release/pokeyellow-release-100-build.log).
- Antes da expansão, o banco $40 passou a suíte anterior com três registros. [Log de paridade](../../../build/release/pokeyellow-release-rom-bank-parity.log).
- PyBoy 2.9 executou as rotinas das duas ROMs. [Normal](../../../build/release/pokeyellow-release-100-routine-tests.log) e [debug](../../../build/release/pokeyellow-release-100-debug-routine-tests.log).
- Os testes cobrem os 100 ordinais com sorteios controlados, rejeição de sorteios fora da faixa, rotas esparsas, 101ª tentativa, reutilização de slot, migração legada, snapshot inválido, geração divergente e rollback sem salvar. Também cobrem cancelamento no PC com entradas simuladas, proteção do Pikachu, evolução, apelidos, taxa de captura, Master Ball, Transform, equipe/box, Repel, Surf, pesca e limpeza do marcador em batalha roteirizada.
- A descompressão do sprite do Pikachu e transferências de box e Hall da Fama foram executadas e os registros de trabalho comparados. O save real de 32 KiB foi carregado em memória com seis integrantes. Seu arquivo permaneceu com SHA-256 `26ad87c0f6a22c7bb808e2c4c6c35a374a6bba51628891e4245e656773242c08`.

Para repetir os testes, use Python com PyBoy 2.9 e os símbolos correspondentes aos builds.

```sh
python3 tools/test_released_pokemon.py
YELLOW_VARIANT=debug python3 tools/test_released_pokemon.py
```

A seleção do último entre 100 registros consumiu 23.460 ciclos de CPU na medição de rotina. `SaveGameData` consumiu 869.820 ciclos. Os testes substituem RNG e algumas operações de interface, e desabilitam interrupções durante chamadas isoladas. Esses valores são estimativas de custo nesse cenário.

## Gameplay pendente

A skill computer-use não está disponível neste ambiente. Não houve observação de gameplay no Emulicious nem teste em SameBoy. A suíte de rotinas não demonstra a navegação completa dos menus, a renderização, a taxa estatística real ou o comportamento em hardware.

Em uma cópia do save, carregue a ROM normal e vá ao Centro de Fuchsia. Deposite um Pokémon que não seja o Pikachu inicial. No PC, escolha Release, cancele e confirme que ele permanece no box. Repita confirmando a soltura. Salve, reinicie e caminhe na Route 15 até encontrar o indivíduo. Confira apelido e nível ao capturar. Repita com equipe cheia e espaço no box. Faça uma soltura e reinicie sem salvar para conferir que o Pokémon retorna ao estado do último save. Teste também fuga, captura falha, Surf, Repel, pesca, troca de box e Hall da Fama. Para conferir a lotação de 100 pela interface, use solturas sucessivas e confirme que a 101ª é recusada sem retirar o Pokémon do box.

O SameBoy fica para verificação humana conforme AGENTS.md.
