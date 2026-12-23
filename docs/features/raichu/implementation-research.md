# Special Stone e evolução do inicial

As decisões posteriores estão em [decisions.md](decisions.md). Elas orientam a implementação quando houver alternativas ou dúvidas nesta pesquisa.

## Escopo e conclusão

É viável no disassembly local. A dificuldade é **T4, alta** pela integração do seguidor e das reações com a espécie evoluída. A progressão e a recompensa são T3/T2. O principal risco está na identidade do inicial e na compatibilidade dos gráficos com o compositor de reações.

Esta pesquisa cobre o código Yellow do checkout e os assets do EvoYellow na revisão `fc39e58b79e7805480e5b92bda2ad33e937423ff`. Não houve implementação de mecânicas, build ou teste em jogo.

## Progressão

1. Em [HallOfFame.asm](../../../scripts/HallOfFame.asm#L23), a vitória completa seta `BIT_UNUSED_BEAT_ELITE_4` em `wElite4Flags`. Consultar o bit antes de setá-lo distingue uma vitória posterior da primeira. Registrar um evento persistente antes de `SaveGameData`.
2. As flags de sala são limpas no [Hall da Fama](../../../scripts/HallOfFame.asm#L46) e no [lobby](../../../scripts/IndigoPlateauLobby.asm#L5). Reservar eventos fora desse intervalo em [event_constants.asm](../../../constants/event_constants.asm#L793). O array de eventos já integra os dados salvos em [wram.asm](../../../ram/wram.asm#L2479) e [save.asm](../../../engine/menus/save.asm#L214). Evitar deslocar o layout da SRAM.
3. O [card #26](https://trello.com/c/QxmePDtK/26-v2-add-kavhsao-battle-after-gym-and-elite-four-rematches) exige oito rematches de ginásio e uma vitória posterior na Liga. Para cumprir essa ordem, registrar cada rematch de ginásio uma vez e armar a flag de liberação apenas ao concluir a Liga com os oito registrados. As flags de vitória da campanha não comprovam rematch. Os scripts atuais da Elite e as equipes consultadas ainda não demonstram a seleção de uma equipe de rematch. Essa seleção e o controle por ciclo precisam ser implementados ou confirmados na branch de progressão.
4. O [script de prova](../../../scripts/SafariZoneCenterRestHouse.asm#L42) reseta `EVENT_BEAT_KAVHSAO_POC` em cada conversa. Remover esse gatilho e usar vitória definitiva. O card #26 indica o [lobby](../../../scripts/IndigoPlateauLobby.asm), enquanto o POC está na casa de descanso. Se seguir o card, mover a interação e verificar colisões, warps e slots de objetos do [mapa](../../../data/maps/objects/IndigoPlateauLobby.asm). Reutilizar classe e equipe de Kavhsao em [parties.asm](../../../data/trainers/parties.asm#L760) e [special_moves.asm](../../../data/trainers/special_moves.asm#L160).
   A equipe atual contém Ho-Oh, enquanto a lista do card #26 menciona Rapidash. Confirmar essa divergência antes de alterar a equipe.
5. Em [EndTrainerBattle](../../../home/trainers.asm#L179), a flag do treinador é marcada após uma vitória. O script chamador precisa sair sem recompensa em `LOST_BATTLE`. Separar vitória e entrega. [GiveItem](../../../home/give.asm#L1) retorna carry em sucesso. Marcar entrega somente após sucesso e permitir nova tentativa se a bolsa estiver cheia. O [museu](../../../scripts/Museum1F.asm#L35) oferece um exemplo local.
6. Exibir a explicação de Kavhsao antes da entrega. Texto proposto em inglês, seguindo os textos do jogo. “I found this rare stone on a journey. It seems to react to Pikachu. Perhaps it can help your partner evolve.” Dividir em caixas e linhas compatíveis com o motor.

## Item e evolução

- [item_constants.asm](../../../constants/item_constants.asm#L62) reserva `ITEM_32` como não usado. É um candidato para `SPECIAL_STONE` sem deslocar IDs. Atualizar [names.asm](../../../data/items/names.asm), [key_items.asm](../../../data/items/key_items.asm), [prices.asm](../../../data/items/prices.asm), [use_party.asm](../../../data/items/use_party.asm) e a tabela de uso em [item_effects.asm](../../../engine/items/item_effects.asm#L20). O item deve ser consumível, usável fora de batalha.
- [ItemUseEvoStone](../../../engine/items/item_effects.asm#L849) valida a espécie e recusa o inicial depois de `CheckEvolveWithUsedStone`. [PikachuEvosMoves](../../../data/pokemon/evos_moves.asm#L1345) contém Thunder Stone → Raichu. Uma opção é acrescentar uma entrada de Special Stone e validar explicitamente que ela só aceita o inicial. Preservar a recusa de Thunder Stone para ele e as evoluções normais dos demais.
- Após validar o alvo, mostrar “Pikachu feels ready to evolve! Use the SPECIAL STONE?” com `YesNoChoice`. Se responder não, encerrar sem remover o item. Se sim, chamar `TryEvolvingMon` pelo fluxo existente. O [motor](../../../engine/pokemon/evos_moves.asm#L120) atualiza stats, espécie, golpes e Pokédex. `wForceEvolution` impede cancelar com B durante a animação em [evolution.asm](../../../engine/movie/evolution.asm#L150). O caminho normal de pedra remove o item após a chamada. Se for permitido cancelar durante a animação, ajustar o consumo para sucesso real. `wEvolutionOccurred` é setado antes da animação e sozinho não prova sucesso. Conferir `wEvoCancelled`.
- [IsThisPartyMonStarterPikachu](../../../engine/pikachu/pikachu_status.asm#L75) compara espécie, ID e nome do OT. Após evoluir, a comparação de espécie falha. Extrair a comparação de identidade de OT e usar verificações distintas para o inicial Pikachu e Raichu. A heurística pode confundir outro Raichu de mesmo OT. Para garantir identidade única mesmo após troca de slots, depósito e captura de outros Raichu, definir um marcador persistente por indivíduo e auditar movimentação entre party e boxes. Uma flag global com espécie e OT é uma solução mais simples com essa limitação.

## Seguidor e reações

- [ShouldPikachuSpawn](../../../engine/pikachu/respawn_overworld_pikachu.asm#L1) exige o inicial vivo. A busca em [pikachu_status.asm](../../../engine/pikachu/pikachu_status.asm#L1) e as verificações de status, sono e Surf assumem Pikachu. Adaptar apenas as rotas do inicial evoluído. Preservar as restrições de HP, bicicleta, Surf e flags de visibilidade.
- [LoadPikachuSpriteIntoVRAM](../../../engine/pikachu/pikachu_movement.asm#L953) carrega duas metades de 12 tiles. O PNG `gfx/raichu/raichu_overworld.png` tem 16 × 96 e converte para 384 bytes, como o Pikachu. Incluir o gráfico em banco ROM acessível, selecionar ponteiro e banco nas duas cargas e manter os offsets. O tamanho atual é calculado pela distância até `SandshrewSprite`, portanto usar uma contagem explícita ou uma etiqueta de fim para o novo recurso. Conferir recargas de mapas internos e externos em [map_sprites.asm](../../../engine/overworld/map_sprites.asm).
- [PikaPicAnimGFXHeaders](../../../data/pikachu/pikachu_pic_animation.asm#L340) associa IDs a tamanho, banco e ponteiro. [LoadPikaPicAnimGFXHeader](../../../engine/pikachu/pikachu_pic_animation.asm#L479) lê entradas de quatro bytes. Criar tabela equivalente para Raichu com os mesmos índices e selecionar a tabela na carga. Reutilizar scripts, tilemaps e tempos quando a geometria for compatível. Colocar dados novos em seções ROMX próprias e usar banco por recurso.
- Os 61 PNGs estão em `gfx/raichu/` e têm origem registrada no [mapping](pikachu-raichu-mapping.json). Quatro reutilizam Pikachu. A inspeção de dimensões encontrou `raichu_blink_2.png` com 40 × 16, enquanto o original tem 40 × 8. Corrigir a correspondência antes de integrar. Os arquivos `.pic` são imagens comprimidas e os demais podem ser fragmentos `.2bpp`. Validar dimensões, contagem e ordem de tiles, paleta e sobreposição contra [tilemaps](../../../data/pikachu/pikachu_pic_tilemaps.asm) e [gfx/pikachu.asm](../../../gfx/pikachu.asm). Uma correspondência visual por nome não comprova compatibilidade com o compositor.
- [LoadOverworldPikachuFrontpicPalettes](../../../engine/gfx/palettes.asm#L350) fixa a apresentação em Pikachu. Adaptar a paleta de reação conforme a espécie e revisar SGB/CGB. A paleta de batalha de Raichu já aparece em [palettes.asm](../../../data/pokemon/palettes.asm#L29).
- [MapSpecificPikachuExpression](../../../engine/pikachu/pikachu_emotions.asm#L300) e a tabela de humor em [pikachu_pic_animation.asm](../../../engine/pikachu/pikachu_pic_animation.asm#L1) escolhem reações. Manter os IDs de reação e mudar os gráficos por espécie. Inspecionar também os caminhos de mapa, música/voz e movimento. Em [battle/core.asm](../../../engine/battle/core.asm#L1841), a animação especial de entrada e os sons dependem do teste de inicial. Definir se Raichu usa entrada e voz próprias ou o fluxo normal da espécie. Auditar `engine/pikachu/`, `home/pikachu.asm` e `engine/battle/` para cada teste de identidade.

## Ordem de implementação e verificação

1. Implementar e verificar a progressão da Liga e dos ginásios, com saves da primeira vitória e do rematch.
2. Substituir o POC, verificar derrota, vitória, bolsa cheia, entrega posterior e ausência de duplicação após save/load.
3. Integrar o item e a confirmação. Verificar alvo inválido, recusa, sucesso, quantidade, Pokédex, stats e Thunder Stone no inicial.
4. Resolver identidade e validar os gráficos. Integrar overworld e tabela de reações, incluindo os casos com fragmentos. Conferir também outro Pikachu e outro Raichu do jogador.
5. Construir separadamente `make yellow` e `make yellow_debug` conforme o [Makefile](../../../Makefile#L61), seguindo as regras de seleção e preservação de saves. Verificar em jogo caminhada nas quatro direções, conversa em diferentes humores, sono, status, troca de mapa, depósito/retirada e entrada em batalha. Registrar a evidência de build separadamente da observação em jogo.

## Mapa de candidatos Sherlock

| Requisito | Área candidata | Evidência e força | Incerteza |
| --- | --- | --- | --- |
| Flag da Liga | HallOfFame, eventos, saves | Padrão observado de flags persistentes e reset de salas | Seleção das equipes e ciclos de rematch |
| Kavhsao | Script de mapa, treinador, GiveItem | POC e exemplo do museu | Local final conforme card e progressão dos ginásios |
| Pedra | Tabelas de itens, ItemUseEvoStone | Fluxo repetido das pedras | ID livre e política de cancelamento |
| Inicial | pikachu_status, party e boxes | Identidade atual por espécie e OT | Identificador único entre indivíduos |
| Raichu | VRAM, headers de reação, paletas, batalha | Formatos e tabelas locais inspecionados | Compatibilidade gráfica e comportamento em execução |

As regras de preservação de saves e de outputs de build estão em AGENTS.md. As áreas são candidatas e a escolha final depende da implementação.
