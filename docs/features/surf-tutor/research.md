# Pesquisa do card 28 — Surf tutor

**Escopo atualizado pelo usuário** — somente tutor de Surf, sem alterações na compatibilidade de HMs. O plano vigente está em [surf-tutor-plan.md](plan.md). As referências ao escopo original do card abaixo são históricas.

## Fontes e limites

- [Card 28 no Trello](https://trello.com/c/vMpR4QaT/28-task-let-pikachu-learn-surf-from-move-tutor), consultado pelo conector em 2026-12-17. O texto pede compatibilidade de Pikachu com HM05 Flash, HM02 Fly e HM03 Surf, preservando regras de uso e insígnias. Exclui Cut, Strength, golpes, sprites e animações novos. Não há comentários ou checklists.
- O pedido do usuário especifica um NPC novo na cabana de praia em Fuchsia, ao lado do NPC do minigame, preservando este último e limitando o tutor a Surf. O card descreve também Flash e Fly via HM. O tutor e a compatibilidade de HMs são decisões distintas e devem ser discriminadas no plano.
- Checkout [kv-aliaga/pokemon-yellow](https://github.com/kv-aliaga/pokemon-yellow), revisão `238880a8aeb31f21dc4c714d43efee595142ff1a`. Pesquisa por inspeção de fonte e renderização estática do mapa. Nenhum código do jogo foi alterado, nenhuma ROM compilada e nenhum gameplay observado.

## Mapa e interação

- A entrada da cabana está em [Route19](../../../data/maps/objects/Route19.asm), warp (5,9) para SUMMER_BEACH_HOUSE. A cabana usa [header BEACH_HOUSE](../../../data/maps/headers/SummerBeachHouse.asm), [layout](../../../maps/SummerBeachHouse.blk), [blockset](../../../gfx/blocksets/beach_house.bst) e [tileset](../../../gfx/tilesets/beach_house.png). A dimensão é 7×4 blocos, ou 14×8 células de evento.
- Seguindo [docs/engineering/maps.md](../../engineering/maps.md), `python3 tools/render_map.py SummerBeachHouse --output /tmp/SummerBeachHouse-research.png --grid --events` produziu imagem sem avisos ou eventos não reconhecidos. O NPC do minigame está em (2,3), parado voltado para baixo, com abordagem candidata (2,4). O Pikachu da cabana está em (5,3) com movimento WALK. Os warps são (2,7) e (3,7). O lado esquerdo tem piso de areia e o direito contém mesas e cadeiras. Escolher uma posição livre requer checar colisão e aproximação, inclusive o movimento do Pikachu. [BeachHouse_Coll](../../../data/tilesets/collision_tile_ids.asm) admite tiles $01, $11, $12 e $14. O renderizador não simula o movimento ou a interação.
- [Objetos e IDs](../../../data/maps/objects/SummerBeachHouse.asm) correspondem aos ponteiros em [script](../../../scripts/SummerBeachHouse.asm). Acrescentar o ID e o objeto ao fim preserva a numeração existente. O fluxo `SummerBeachHouseSurfinDudeText` verifica o estado do Pikachu, pergunta e chama `SurfingPikachuMinigame`. Preservar esse fluxo e seus flags.

## Golpes e regras

- [Base de Pikachu](../../../data/pokemon/base_stats/pikachu.asm) já lista FLASH na tabela `tmhm`, mas não FLY ou SURF. [CanLearnTM](../../../engine/items/tms.asm) consulta o learnset da espécie e a tabela [TechnicalMachines](../../../data/moves/tmhm_moves.asm). [Raichu](../../../data/pokemon/base_stats/raichu.asm) também lista FLASH. A compatibilidade adicional deve ser limitada a Pikachu se o card for atendido pela via de HMs.
- [TryStartSurf](../../../engine/menus/start_sub_menus.asm#L349-L380) verifica Soul Badge e `IsSurfingAllowed` antes de iniciar Surf. Os demais usos de campo também têm caminhos próprios nesse arquivo. Evitar atalhos que alterem essas verificações.
- [IsSurfingPikachuInParty](../../../home/map_objects.asm#L73-L109) atualiza o bit de Pikachu com Surf ao examinar movimentos da equipe. O [script da cabana](../../../scripts/SummerBeachHouse.asm#L14-L54) usa esse bit na configuração não VC. [IsSurfingStarterPikachuInParty](../../../engine/pikachu/pikachu_status.asm#L183-L257) exige também dados do treinador original para efeitos específicos do minigame. O novo tutor deve deixar esses mecanismos existentes intactos.
- [LearnMove](../../../engine/pokemon/learn_move.asm) oferece aprendizagem com vaga ou substituição e sinaliza sucesso/abandono. Verificar o contrato de `wMoveNum`, seleção de equipe e registradores antes de reutilizar; proteger a identidade da espécie escolhida após menus. Definir o comportamento do tutor para Surf já conhecido, cancelamento e golpes cheios.

## Texto e verificação

- A [FAQ local](../../quality/lessons.md) documenta a diferença entre terminador literal `@` e `text_end`, além de falhas de janela após restauração de tela. Seguir um fluxo de NPC existente e conferir texto visível durante a interação.
- Em gameplay, entrar pela Route 19, conversar com o novo NPC, testar Pikachu com vaga e com quatro golpes, cancelar e tentar ensinar Surf novamente. Testar outro Pokémon e confirmar que o NPC original ainda oferece o minigame nas condições originais. Para HMs, conferir Flash, Fly, Surf, rejeição de Cut e Strength e requisitos de insígnia/localização. Usar save estável copiado para testes e registrar observações separadamente do build.
