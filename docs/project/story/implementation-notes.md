# Notas de código e limites

Inspeção estática do checkout `kv-aliaga/pokemon-yellow`, revisão `15bd1d908ea792408c23673a572af77c7015636a`, derivado de `pret/pokeyellow`. Os links apontam para os arquivos locais. Nenhuma alteração de código ou teste em jogo foi realizado nesta revisão narrativa.

- [scripts/PokemonMansionB1F.asm](../../../scripts/PokemonMansionB1F.asm) dispara a página solta em (16,22) e marca a leitura. [text/PokemonMansionB1F.asm](../../../text/PokemonMansionB1F.asm) contém o diário de Mewtwo e a referência a MISSINGNO. A [origem narrativa](arcs/missingno.md) amplia essa informação.
- [scripts/Route20.asm](../../../scripts/Route20.asm) exige a leitura da página, estado Surf e ausência da captura anterior para iniciar o encontro de MissingNo. no nível 30. [engine/items/item_effects.asm](../../../engine/items/item_effects.asm) registra a captura por evento. A implementação usa identidade própria e não depende do glitch clássico. Ver também [missingno-implementation.md](../../features/missingno/implementation.md).
- [scripts/VermilionDock.asm](../../../scripts/VermilionDock.asm) contém a interação com o caminhão e o encontro com Mew. O bloqueio após a vitória contra Giovanni em Celadon precisa ser implementado para corresponder à [decisão sobre Mew](direction.md#mew-e-a-equipe-rocket).
- [scripts/PokemonTower6F.asm](../../../scripts/PokemonTower6F.asm) inicia o encontro com RESTLESS_SOUL e registra a resolução. [constants/pokemon_constants.asm](../../../constants/pokemon_constants.asm) define RESTLESS_SOUL como MAROWAK. [engine/items/item_effects.asm](../../../engine/items/item_effects.asm) bloqueia a captura desse encontro no sexto andar. A forma capturável GHOST/GROUND exige identidade própria. O plano de dados e registro está em [Ghost Marowak](characters/ghost-marowak.md). O encontro de Blue está em [PokemonTower2F.asm](../../../scripts/PokemonTower2F.asm) no código atual. A hack precisa transferi-lo ao primeiro andar, adicionar a cena de proteção e retirar Blue e Cubone antes do encontro com Marowak. O script deve permitir a captura da forma e registrar a resolução sem reação de Cubone.
- [scripts/CeruleanCaveB1F.asm](../../../scripts/CeruleanCaveB1F.asm) contém o encontro de Mewtwo. A conversa e as condições de reaparecimento estão definidas em [Mewtwo](direction.md#mewtwo) e exigem implementação.
- [scripts/SilphCo11F.asm](../../../scripts/SilphCo11F.asm) contém a entrega da Master Ball no fluxo existente. A subtração por Giovanni requer revisão desse fluxo.
- [data/trainers/parties.asm](../../../data/trainers/parties.asm) contém KavhsaoData com HO_OH. [scripts/SafariZoneCenterRestHouse.asm](../../../scripts/SafariZoneCenterRestHouse.asm) é o gatilho de prova de batalha atual. Isso ainda não comprova a progressão narrativa proposta.
- Os três estados da Mansion, a expansão de Cinnabar, o Silph Sync, o assalto ao SS Anne e os eventos adicionais estão definidos na [direção](direction.md) e nas cenas. Sua implementação precisa ser conferida no código. Alterações futuras de mapa exigem conferir os layouts, eventos e colisões conforme [docs/engineering/maps.md](../../engineering/maps.md).

## Ruptura de Armored Mewtwo

A equipe planejada usa a forma no nível 58. O dano do golpe é resolvido normalmente. Quando o HP de Armored Mewtwo chega a zero, por golpe ou dano residual, a cena de ruptura e fuga ocorre uma única vez. Status não impede a ruptura. A captura segue a restrição de batalha contra treinador.

Na implementação, integrar a cena ao encerramento da vitória de treinador, preservando a experiência e a limpeza dos efeitos pelas rotinas existentes quando compatíveis. Conferir também golpes de múltiplos acertos, dano residual e desmaio simultâneo para evitar recompensa ou encerramento duplicado. A forma e a integração ainda exigem implementação e teste em jogo.

## Questões pendentes

- Ajustar a encenação da conversa de Mewtwo e a disponibilidade de um novo encontro caso ele não seja capturado.
- Implementar a seleção das variantes de Blue, sua entrada como líder após a primeira Liga e o controle individual de rematches por ciclo. O convite de treino usa a mesma disponibilidade do ginásio.
- Implementar a forma de Ghost Marowak e definir seus sprites próprios durante a implementação.
- Detalhar a implementação dos eventos de Imposter Oak e da comunicação por cartas.
- Refinar os detalhes da Special Stone, da reação de Pikachu e da missão de Oak.
- Resolver a ordem de visita a Cinnabar e a conclusão de Saffron para jogadores que exploram fora da sequência sugerida.
- O [script da doca](../../../scripts/VermilionDock.asm) atual verifica EVENT_BEAT_MEW, posse de Mew e equipe não vazia. O bloqueio após Celadon ainda não aparece nessa rotina. Os encontros do estado 3 estão planejados em [encontros da Mansion](world/mansion-encounters.md). A seleção por estado e os mapas visuais ainda exigem implementação.
