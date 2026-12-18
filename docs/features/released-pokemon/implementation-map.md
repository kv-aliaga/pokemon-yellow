# Card 21 — Mapa de implementação

> A decisão posterior restringe a soltura ao PC. Consulte [a implementação e a verificação](verification-initial.md) para o comportamento atual. As propostas abaixo registram a pesquisa inicial.

Contrato em [Trello](https://trello.com/c/iRImgJa1), consultado em 16/12/2026. Pesquisa complementar em [released-pokemon-research.md](research.md). Base inspecionada: checkout Yellow derivado de `pret/pokeyellow`, remoto `kv-aliaga/pokemon-yellow`, revisão `1fba01354fdbc7a87f99ed73014988ef7116ebfb`, com alterações locais preexistentes. Cobertura estática de menus, remoção, save, encontros, evolução e captura.

## Mapa Sherlock

| IDs | Área e candidatos | Exemplos consultados | Força | Convenções relevantes | Incertezas |
|---|---|---|---|---|---|
| R1 — liberar da equipe | [start_sub_menus.asm](../../../engine/menus/start_sub_menus.asm), [text_box.asm](../../../engine/menus/text_box.asm), [remove_mon.asm](../../../engine/pokemon/remove_mon.asm) | `StartMenu_Pokemon`, `PokemonMenuEntries`, `_RemovePokemon`, [`BillsPCRelease`](../../../engine/pokemon/bills_pc.asm) | Padrão repetido | Menu de Pokémon tem STATS/SWITCH/CANCEL e movimentos de campo; PC confirma antes de remover. Preservar índices e cancelamento. | Interface da nova ação, restrições do Pikachu e último integrante precisam de decisão. |
| R2 — local e persistência | [pokecenter.asm](../../../engine/events/pokecenter.asm), [set_blackout_map.asm](../../../engine/events/set_blackout_map.asm), [wram.asm](../../../ram/wram.asm), [save.asm](../../../engine/menus/save.asm), [sram.asm](../../../ram/sram.asm) | `SetLastBlackoutMap`, `wMainDataStart` até `wMainDataEnd`, `LoadMainData` | Regra explícita de save do código e padrão observado | Dados dentro da região salva acompanham cópia e checksum; usar tabela explícita de Centro para rota. | `wLastBlackoutMap` muda ao curar e guarda `wLastMap`, não identifica necessariamente o Centro atual. Definir rotas para cidades com várias saídas e locais sem rota direta. |
| R3 — indivíduo selvagem | [wild_encounters.asm](../../../engine/battle/wild_encounters.asm), [init_battle.asm](../../../engine/battle/init_battle.asm), [core.asm](../../../engine/battle/core.asm) | `TryDoWildEncounter`, `DetermineWildOpponent`, `LoadEnemyMonData` | Padrão observado | Seleção produz espécie/nível; inicialização pode recarregar dados e substitui nome pelo da espécie. Separar marcador transitório de encontro do registro salvo. | Frequência e métodos elegíveis ainda não definidos. |
| R4 — apelido e captura | [item_effects.asm](../../../engine/items/item_effects.asm), [add_mon.asm](../../../engine/pokemon/add_mon.asm) | `ItemUseBall`, `_AddPartyMon`, `SendNewMonToBox` | Padrão observado | Os dois destinos chamam `AskName`; `wEnemyMonNick` sozinho não assegura apelido no Pokémon recebido. | Definir se preservar também DVs, OT e golpes é desejado. O card exige identidade e apelido, sem detalhar esses campos. |
| R5 — evolução | [evos_moves.asm](../../../engine/pokemon/evos_moves.asm), [dados](../../../data/pokemon/evos_moves.asm) | `EvolutionAfterBattle`, entradas `EVOLVE_LEVEL`, `EVOLVE_TRADE`, `EVOLVE_ITEM` | Padrão observado | Interpretar formatos de entrada existentes; rotina de evolução normal usa equipe, flags e UI. | Processamento silencioso de cadeias e sorteio de troca precisam de lógica própria. |
| R6 — captura mais difícil | [item_effects.asm](../../../engine/items/item_effects.asm), [core.asm](../../../engine/battle/core.asm) | `wEnemyMonActualCatchRate`, `ItemUseBall`, `LoadEnemyMonData` | Padrão observado | Captura compara taxa efetiva ao sorteio; carregar dados do inimigo pode restaurar a taxa. Aplicar ajuste apenas ao encontro marcado. | Master Ball, taxas mínimas e recargas durante captura exigem tratamento e testes. |
| R7 — preservar encontro fora do habitat | [wild_encounters.asm](../../../engine/battle/wild_encounters.asm), [grass_water.asm](../../../data/wild/grass_water.asm) | Seleção de slots por mapa e terreno | Inferência provisória | Registro independente das tabelas permite espécie arbitrária na rota escolhida. | Interação com Surf, pesca e eventos roteirizados permanece aberta. |

## Proposta de execução

1. Acrescentar RELEASE ao menu da equipe fora de batalha, com confirmação e validação de equipe/Pikachu. Reutilizar a compactação depois de copiar apelido, espécie e nível. Não registrar cancelamento ou falha. O card exige equipe; integrar também a soltura do PC é uma extensão a decidir.
2. Associar o mapa do Centro atual a uma rota por tabela explícita. O menu pode ser aberto fora de Centros, então definir a política para esses casos antes de habilitar a ação. Não presumir que o último Centro usado seja o local da soltura. Conferir os mapas, conexões e acessos conforme [docs/engineering/maps.md](../../engineering/maps.md).
3. Manter registros por indivíduo em área persistente, com rota, espécie resultante, nível e apelido. Definir capacidade, comportamento ao encher e migração de saves antigos após conferir espaço real de WRAM/SRAM. Um único registro sobrescrito silenciosamente perderia indivíduos. Sortear e gravar o resultado na soltura para evitar novas tentativas ao trocar de mapa ou recarregar.
4. Sortear 0–5 e limitar a 100. Aplicar evoluções por nível cujo limiar esteja no intervalo aberto no nível inicial e fechado no final. Repetir para cadeias elegíveis, ignorar itens e propor 25% para uma evolução por troca elegível. Esses 25% são sugestão de refinamento. Definir se o sorteio de troca ocorre por etapa.
5. Após a seleção normal de um encontro elegível, sortear a substituição por um registro da rota. Propor inicialmente 10% por encontro iniciado, sorteando uniformemente entre registros da rota. Preservar taxa de passos, Repel e prioridade de eventos. Marcar a origem antes de inicializar a batalha. A taxa de 10% é proposta, sujeita a balanceamento.
6. Reaplicar apelido depois da inicialização e transferi-lo para o destino de captura com equipe ou box sem pedir novo nome. Remover somente o registro capturado e somente após armazenamento bem-sucedido. Derrota, fuga, bola falha e box cheio mantêm o registro. Investigar identidade durante Transform e recargas de dados.
7. Propor metade da taxa de captura efetiva, arredondada para baixo. Para taxas muito baixas, tratar a igualdade de taxa explicitamente para satisfazer dificuldade maior; a comparação do código admite igualdade e a Master Ball tem sucesso garantido. Definir a exceção da Master Ball no refinamento. Preservar taxas das espécies comuns.

## Verificação proposta

- Soltar com apelido, cancelar, tentar com último Pokémon e com Pikachu acompanhante. Verificar equipe, box e registros após salvar e reiniciar.
- Soltar em dois Centros e testar rotas distintas, múltiplos indivíduos da mesma espécie e apelidos distintos. Testar registro cheio e saves antigos.
- Controlar sorteios 0 e 5, níveis 97 e 100, evolução em 7 a partir de 5, cadeias, pedra e troca. Conferir resultados e frequência em amostra controlada.
- Recapturar com equipe livre e cheia, falhar, fugir e derrotar. Comparar apelido no Pokémon armazenado, inclusive após salvar. Conferir captura comum, Transform, Repel, pesca e Master Ball.
- Em jogo, visitar um Centro com rota definida, liberar pela equipe, caminhar em grama na rota indicada até encontrar o indivíduo e capturá-lo. Repetir após recarregar o save.

## Limites

Nenhum código foi alterado para este card. Nenhuma compilação ou sessão de jogo foi executada. Frequência, capacidade, política fora de Centros e exceções de captura são propostas ou decisões abertas.
