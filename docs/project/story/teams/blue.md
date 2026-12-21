# Blue

[Índice das equipes](README.md)

<a id="pallet"></a>
## Pallet — laboratório

**Estado:** Proposta baseada em Yellow.

**Acesso:** Após receber Pikachu no laboratório.

**Estratégia:** Eevee apresenta a rivalidade com ataques básicos; a abertura permite aprender as regras da batalha.

| Ordem | Pokémon | Nível | Golpes |
|---:|---|---:|---|
| 1 | [Eevee](../../../../data/pokemon/base_stats/eevee.asm) | 5 | [Tackle](../../../../data/pokemon/base_stats/eevee.asm#L13), [Tail Whip](../../../../data/pokemon/base_stats/eevee.asm#L13) |

Conjuntos com menos de quatro golpes preservam as opções escolhidas para a espécie e o nível; os slots restantes ficam vazios.

**Itens do treinador:** Nenhum.

<a id="lavender"></a>
## Lavender — Pokémon Tower

**Estado:** Batalha após a cena de proteção de Cubone.

**Acesso:** Após a cena no primeiro andar, antes do encontro com Ghost Marowak.

**Estratégia:** Fearow pressiona cedo e Eevee encerra. Cubone integra a equipe de Blue após a cena de proteção e não participa desta batalha.

| Ordem | Pokémon | Nível | Golpes |
|---:|---|---:|---|
| 1 | [Fearow](../../../../data/pokemon/base_stats/fearow.asm) | 23 | [Peck](../../../../data/pokemon/base_stats/fearow.asm#L13), [Fury Attack](../../../../data/pokemon/evos_moves.asm#L609), [Fly](../../../../data/pokemon/base_stats/fearow.asm#L17), [Growl](../../../../data/pokemon/base_stats/fearow.asm#L13) |
| 2 | [Shellder](../../../../data/pokemon/base_stats/shellder.asm) | 22 | [Ice Beam](../../../../data/pokemon/base_stats/shellder.asm#L17), [Withdraw](../../../../data/pokemon/base_stats/shellder.asm#L13), [Tackle](../../../../data/pokemon/base_stats/shellder.asm#L13), [Supersonic](../../../../data/pokemon/evos_moves.asm#L460) |
| 3 | [Vulpix](../../../../data/pokemon/base_stats/vulpix.asm) | 22 | [Quick Attack](../../../../data/pokemon/evos_moves.asm#L1090), [Ember](../../../../data/pokemon/base_stats/vulpix.asm#L13), [Tail Whip](../../../../data/pokemon/base_stats/vulpix.asm#L13), [Fire Blast](../../../../data/pokemon/base_stats/vulpix.asm#L17) |
| 4 | [Eevee](../../../../data/pokemon/base_stats/eevee.asm) | 25 | [Tackle](../../../../data/pokemon/base_stats/eevee.asm#L13), [Sand Attack](../../../../data/pokemon/evos_moves.asm#L1288), [Tail Whip](../../../../data/pokemon/base_stats/eevee.asm#L13), [Quick Attack](../../../../data/pokemon/evos_moves.asm#L1290) |

**Itens do treinador:** 1 × Potion abaixo de metade do HP.

<a id="liga"></a>
## Liga — campeão

**Estado:** Composição de referência aprovada com variantes.

**Acesso:** Ao chegar à sala do campeão após a Elite dos Quatro.

**Estratégia:** Equipe variada com cobertura de tipos; Alakazam oferece velocidade e a evolução de Eevee encerra a disputa. A tabela mostra a variante Jolteon.

**Evolução em Yellow:** se o jogador vence Blue no laboratório e na primeira batalha da Rota 22, Eevee vira Jolteon. Se vence no laboratório e perde ou pula a primeira batalha da Rota 22, vira Flareon. Se perde no laboratório, vira Vaporeon. O resultado fica registrado para selecionar as equipes posteriores. Evidência em [laboratório](../../../../scripts/OaksLab.asm#L370), [Rota 22](../../../../scripts/Route22.asm#L147) e [equipes de Yellow](../../../../data/trainers/parties.asm#L706).

| Variante | Substituições na tabela da Liga |
|---|---|
| Jolteon | Equipe da tabela abaixo. |
| Flareon | Posições 4 a 6: Magneton, Cloyster e Flareon. |
| Vaporeon | Posições 4 a 6: Ninetales, Magneton e Vaporeon. |

As três composições seguem [Rival3Data](../../../../data/trainers/parties.asm#L706).

**Golpes das variantes:** Magneton usa Thunderbolt, Thunder Wave, Reflect e Swift. Flareon usa Fire Blast, Body Slam, Quick Attack e Bite. Vaporeon usa Surf, Ice Beam, Quick Attack e Acid Armor. Os demais golpes seguem a tabela.

| Ordem | Pokémon | Nível | Golpes |
|---:|---|---:|---|
| 1 | [Sandslash](../../../../data/pokemon/base_stats/sandslash.asm) | 61 | [Earthquake](../../../../data/pokemon/base_stats/sandslash.asm#L17), [Slash](../../../../data/pokemon/evos_moves.asm#L1234), [Rock Slide](../../../../data/pokemon/base_stats/sandslash.asm#L17), [Sand Attack](../../../../data/pokemon/evos_moves.asm#L1233) |
| 2 | [Alakazam](../../../../data/pokemon/base_stats/alakazam.asm) | 59 | [Psychic](../../../../data/pokemon/evos_moves.asm#L1758), [Recover](../../../../data/pokemon/evos_moves.asm#L1757), [Thunder Wave](../../../../data/pokemon/base_stats/alakazam.asm#L17), [Reflect](../../../../data/pokemon/evos_moves.asm#L1759) |
| 3 | [Exeggutor](../../../../data/pokemon/base_stats/exeggutor.asm) | 61 | [Psychic](../../../../data/pokemon/base_stats/exeggutor.asm#L17), [Mega Drain](../../../../data/pokemon/base_stats/exeggutor.asm#L17), [Hypnosis](../../../../data/pokemon/base_stats/exeggutor.asm#L13), [Reflect](../../../../data/pokemon/base_stats/exeggutor.asm#L17) |
| 4 | [Cloyster](../../../../data/pokemon/base_stats/cloyster.asm) | 61 | [Clamp](../../../../data/pokemon/base_stats/cloyster.asm#L13), [Ice Beam](../../../../data/pokemon/base_stats/cloyster.asm#L17), [Surf](../../../../data/pokemon/base_stats/cloyster.asm#L17), [Withdraw](../../../../data/pokemon/base_stats/cloyster.asm#L13) |
| 5 | [Ninetales](../../../../data/pokemon/base_stats/ninetales.asm) | 63 | [Fire Blast](../../../../data/pokemon/base_stats/ninetales.asm#L17), [Body Slam](../../../../data/pokemon/base_stats/ninetales.asm#L17), [Reflect](../../../../data/pokemon/base_stats/ninetales.asm#L17), [Roar](../../../../data/pokemon/base_stats/ninetales.asm#L13) |
| 6 | [Jolteon](../../../../data/pokemon/base_stats/jolteon.asm) | 65 | [Thunderbolt](../../../../data/pokemon/base_stats/jolteon.asm#L17), [Thunder Wave](../../../../data/pokemon/evos_moves.asm#L1319), [Quick Attack](../../../../data/pokemon/evos_moves.asm#L1316), [Double Kick](../../../../data/pokemon/evos_moves.asm#L1317) |

**Itens do treinador:** 3 × Full Restore abaixo de metade do HP ou com status incapacitante.

<a id="viridian"></a>
## Viridian — rematch

**Estado:** Equipe planejada.

**Acesso:** Logo após a primeira conclusão da Liga. É a primeira batalha contra Blue como líder e conta como rematch da batalha de campeão. Não exige vitórias adicionais em ginásios.

**Estratégia:** Preserva o parceiro e parte do núcleo do campeão, com duas trocas para mostrar a evolução da equipe. Mantém a variante de Eevee registrada na campanha. A tabela parte da referência Jolteon.

| Ordem | Pokémon | Nível | Golpes |
|---:|---|---:|---|
| 1 | [Rhydon](../../../../data/pokemon/base_stats/rhydon.asm) | 70 | Earthquake, Rock Slide, Body Slam, Surf |
| 2 | [Alakazam](../../../../data/pokemon/base_stats/alakazam.asm) | 71 | [Psychic](../../../../data/pokemon/evos_moves.asm#L1758), [Recover](../../../../data/pokemon/evos_moves.asm#L1757), [Thunder Wave](../../../../data/pokemon/base_stats/alakazam.asm#L17), [Reflect](../../../../data/pokemon/evos_moves.asm#L1759) |
| 3 | [Victreebel](../../../../data/pokemon/base_stats/victreebel.asm) | 72 | Razor Leaf, Sleep Powder, Stun Spore, Mega Drain |
| 4 | [Cloyster](../../../../data/pokemon/base_stats/cloyster.asm) | 72 | [Clamp](../../../../data/pokemon/base_stats/cloyster.asm#L13), [Ice Beam](../../../../data/pokemon/base_stats/cloyster.asm#L17), [Surf](../../../../data/pokemon/base_stats/cloyster.asm#L17), [Withdraw](../../../../data/pokemon/base_stats/cloyster.asm#L13) |
| 5 | [Ninetales](../../../../data/pokemon/base_stats/ninetales.asm) | 73 | [Fire Blast](../../../../data/pokemon/base_stats/ninetales.asm#L17), [Body Slam](../../../../data/pokemon/base_stats/ninetales.asm#L17), [Reflect](../../../../data/pokemon/base_stats/ninetales.asm#L17), [Roar](../../../../data/pokemon/base_stats/ninetales.asm#L13) |
| 6 | [Jolteon](../../../../data/pokemon/base_stats/jolteon.asm) | 75 | [Thunderbolt](../../../../data/pokemon/base_stats/jolteon.asm#L17), [Thunder Wave](../../../../data/pokemon/evos_moves.asm#L1319), [Quick Attack](../../../../data/pokemon/evos_moves.asm#L1316), [Double Kick](../../../../data/pokemon/evos_moves.asm#L1317) |


**Itens do treinador:** 2 × Full Restore abaixo de metade do HP ou com status incapacitante.

**Mudança:** substituir Sandslash por Rhydon e Exeggutor por Victreebel, mantendo os níveis das posições 1 e 3. Os golpes das variantes de Eevee e de Magneton seguem a seção da [Liga](#liga). As demais posições seguem a variante da Liga, com os níveis maiores desta tabela.

<a id="treino"></a>
## Treino — convite pós-jogo

**Estado:** Cena opcional de apresentação do rematch.

**Acesso:** Após investigar os registros da Rocket com Blue e enfrentar Blue pela primeira vez como líder, o jogador recebe o convite no Ginásio de Viridian. O convite pode ser recusado. Se aceito depois de uma vitória contra Blue no mesmo ciclo, o combate fica disponível após vencer novamente a Liga.

**Batalha:** O treino usa a equipe e os itens de [Viridian](#viridian). Conta como o rematch do ciclo e compartilha sua disponibilidade. Não oferece uma segunda batalha no mesmo ciclo.
