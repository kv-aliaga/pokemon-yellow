# Notas de código e limites

Inspeção estática do checkout `kv-aliaga/pokemon-yellow`, revisão `15bd1d908ea792408c23673a572af77c7015636a`, derivado de `pret/pokeyellow`. Os links apontam para os arquivos locais. Nenhuma alteração de código ou teste em jogo foi realizado nesta revisão narrativa.

- [scripts/PokemonMansionB1F.asm](../../../scripts/PokemonMansionB1F.asm) dispara a página solta em (16,22) e marca a leitura. [text/PokemonMansionB1F.asm](../../../text/PokemonMansionB1F.asm) contém o diário de Mewtwo e a referência a MISSINGNO. A [origem narrativa](arcs/missingno.md) amplia essa informação.
- [scripts/Route20.asm](../../../scripts/Route20.asm) exige a leitura da página, estado Surf e ausência da captura anterior para iniciar o encontro de MissingNo. no nível 30. [engine/items/item_effects.asm](../../../engine/items/item_effects.asm) registra a captura por evento. A implementação usa identidade própria e não depende do glitch clássico. Ver também [missingno-implementation.md](../../features/missingno/implementation.md).
- [scripts/VermilionDock.asm](../../../scripts/VermilionDock.asm) contém a interação com o caminhão e o encontro com Mew. O bloqueio após a vitória contra Giovanni em Celadon precisa ser implementado para corresponder à [decisão sobre Mew](direction.md#mew-e-a-equipe-rocket).
- [scripts/PokemonTower6F.asm](../../../scripts/PokemonTower6F.asm) inicia o encontro com RESTLESS_SOUL e registra a resolução. [constants/pokemon_constants.asm](../../../constants/pokemon_constants.asm) define RESTLESS_SOUL como MAROWAK. [engine/items/item_effects.asm](../../../engine/items/item_effects.asm) bloqueia a captura desse encontro no sexto andar. A forma capturável GHOST/GROUND exigiria uma identidade e tratamento próprios a definir. O tipo atual de Marowak não é alterado por esta proposta.
- [scripts/CeruleanCaveB1F.asm](../../../scripts/CeruleanCaveB1F.asm) contém o encontro de Mewtwo. A conversa e as condições de reaparecimento estão definidas em [Mewtwo](direction.md#mewtwo) e exigem implementação.
- [scripts/SilphCo11F.asm](../../../scripts/SilphCo11F.asm) contém a entrega da Master Ball no fluxo existente. A subtração por Giovanni requer revisão desse fluxo.
- [data/trainers/parties.asm](../../../data/trainers/parties.asm) contém KavhsaoData com HO_OH. [scripts/SafariZoneCenterRestHouse.asm](../../../scripts/SafariZoneCenterRestHouse.asm) é o gatilho de prova de batalha atual. Isso ainda não comprova a progressão narrativa proposta.
- Os três estados da Mansion, a expansão de Cinnabar, o Silph Sync, o assalto ao SS Anne e os eventos adicionais estão definidos na [direção](direction.md) e nas cenas. Sua implementação precisa ser conferida no código. Alterações futuras de mapa exigem conferir os layouts, eventos e colisões conforme [docs/engineering/maps.md](../../engineering/maps.md).

## Questões pendentes

- Ajustar a encenação da conversa de Mewtwo e a disponibilidade de um novo encontro caso ele não seja capturado.
- Definir equipes de Blue e os detalhes da contagem dos rematches de ginásio e Liga.
- Definir a apresentação visual e o registro de Ghost Marowak como forma capturável permanente.
- Escolher o momento da missão de Imposter Oak e o modo como Ditto sustenta a identidade.
- Refinar os detalhes da Special Stone, da reação de Pikachu e da missão de Oak.
- Resolver a ordem de visita a Cinnabar e a conclusão de Saffron para jogadores que exploram fora da sequência sugerida.
- O [script da doca](../../../scripts/VermilionDock.asm) atual verifica EVENT_BEAT_MEW, posse de Mew e equipe não vazia. O bloqueio após Celadon ainda não aparece nessa rotina. Planejar os estados visuais da Mansion antes de implementar.
