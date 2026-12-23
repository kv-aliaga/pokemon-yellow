# Proposta de distribuição de golpes

## 1. Critérios de distribuição

Proposta para revisão humana. Os golpes, tipos e compatibilidades de partida vêm deste checkout de Pokémon Yellow. Os acréscimos, os níveis novos e os pontos de venda abaixo são decisões propostas. Nenhuma alteração de ROM ou implementação é pressuposta.

- Fontes locais `data/moves/moves.asm`, `data/pokemon/base_stats.asm`, `data/pokemon/base_stats/*.asm`, `data/pokemon/evos_moves.asm`, `data/moves/tmhm_moves.asm`, `constants/item_constants.asm` e `data/moves/tutor_moves.asm`. Base de aquisição em [locations](../../encounters/locations.json), [implementação V1](../../encounters/implementation.md) e [lendários](../../encounters/legendaries.md). Revisão Git local `785da16fd7315e241748f51bf3f901fa25328af9`.
- Prioridade a nível para golpes novos. Preservar os golpes existentes e complementar com cobertura de tipo, anatomia e papel. O tipo físico ou especial segue o motor local. Compatibilidade de TM e nível pode coexistir.
- Uma linhagem reúne todas as evoluções a partir da mesma raiz. A cobertura conta a união das raízes nos três métodos. As setas indicam ordem de família. Nas famílias ramificadas, as evoluções partem do antecessor indicado nas tabelas de evolução do código.
- O índice local contém 151 espécies originais, Ho-Oh (#152 local, #250 nacional) e MissingNo. (#153 local). Ghost Marowak está registrado junto de #105 como variante proposta Ghost / Ground, com os três métodos de aprendizagem. O código atual reutiliza a identidade de Marowak no encontro da torre. A proposta exige distinguir a variante, sem pressupor um 154º registro de Pokédex.
- Os níveis 1 incluem os golpes iniciais do cabeçalho. Golpes anteriores ao nível de evolução, preservados da tabela original, ficam disponíveis como lembrança após evoluir pelo serviço de reaprendizagem. A proposta não garante disparo retroativo no momento da evolução.
- Captura indica a primeira fonte identificada na campanha ou a evolução. O catálogo V1 e os scripts de encontro têm escopos distintos. Acesso e níveis sem confirmação ficam assinalados. A ordem das rotas admite desvios.

## 2. Tutores e localização

Cada um dos 48 golpes de tutor recebe um NPC próprio em um mapa distinto. Nenhum mapa recebe dois tutores. Os NPCs externos ficam em áreas abertas das rotas ou cavernas. A posição e a abordagem de cada NPC exigem revisão do mapa e da colisão antes da implementação. Os serviços existentes permanecem disponíveis. Propõe-se cobrar ¥1000 por aprendizagem, sujeito a revisão. O cientista da Safari conserva o serviço de reaprendizagem. A separação dos golpes de tutor desse serviço exige revisão da lógica de candidatos.

| ID | Golpe | Tipo | Localização proposta | Condição de acesso | Justificativa |
|---|---|---|---|---|---|
| TUT01 | Mega Punch (`MEGA_PUNCH`) | Normal | Pewter City, Pewter Speech House | Chegar a Pewter pela Viridian Forest | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT02 | Pay Day (`PAY_DAY`) | Normal | Celadon City, Celadon Diner | Chegar a Celadon por Route 8 ou Saffron | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT03 | Razor Wind (`RAZOR_WIND`) | Normal | Route 8, área externa | Chegar a Lavender e seguir a oeste ou liberar Saffron | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT04 | Mega Kick (`MEGA_KICK`) | Normal | Saffron City, Fighting Dojo | Liberar os guardas de Saffron com uma bebida | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT05 | Horn Drill (`HORN_DRILL`) | Normal | Mt. Moon B2F | Entrar em Mt. Moon por Route 3 | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT06 | Take Down (`TAKE_DOWN`) | Normal | Route 4, área externa | Sair de Mt. Moon para oeste | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT07 | Water Gun (`WATER_GUN`) | Water | Cerulean City, Cerulean Badge House | Chegar a Cerulean após Mt. Moon | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT08 | Blizzard (`BLIZZARD`) | Ice | Seafoam Islands 1F | Surf após Soul Badge | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT09 | Bubble Beam (`BUBBLEBEAM`) | Water | Route 24, área externa | Passar pela Nugget Bridge | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT10 | Counter (`COUNTER`) | Fighting | Pewter City, Pewter Gym | Chegar a Pewter pela Viridian Forest | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT11 | Seismic Toss (`SEISMIC_TOSS`) | Fighting | Route 11, área externa | Chegar a Vermilion por Route 6 | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT12 | Dragon Rage (`DRAGON_RAGE`) | Dragon | Route 10, área externa | Cut para sair de Cerulean por Route 9 | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT13 | Thunderbolt (`THUNDERBOLT`) | Electric | Vermilion City, Pokécenter | Chegar a Vermilion por Route 6 | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT14 | Thunder (`THUNDER`) | Electric | Power Plant | Surf após Soul Badge | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT15 | Fissure (`FISSURE`) | Ground | Route 2, entrada de Diglett’s Cave | Acesso por Pewter ou Viridian com Cut | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT16 | Dig (`DIG`) | Ground | Vermilion City, Old Rod House | Chegar a Vermilion por Route 6 | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT17 | Rage (`RAGE`) | Normal | Viridian City, School House | Chegar a Viridian no início da campanha | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT18 | Toxic Spikes (`TOXIC_SPIKES`) | Poison | Fuchsia City, Good Rod House | Passar por Snorlax com Poké Flute ou usar Surf | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT19 | Quiver Dance (`QUIVER_DANCE`) | Bug | Viridian Forest, área externa | Entrar pela Route 2 | Insetos alados, treinamento de dança |
| TUT20 | Bug Bite (`BUG_BITE`) | Bug | Route 25, área externa | Passar pela Nugget Bridge e Route 24 | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT21 | Ominous Wind (`OMINOUS_WIND`) | Ghost | Lavender Town, Pokémon Tower 1F | Chegar a Lavender por Rock Tunnel | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT22 | Flash Cannon (`FLASH_CANNON`) | Steel | Saffron City, Silph Co. 5F | Liberar Saffron e entrar na Silph Co. | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT23 | Meteor Mash (`METEOR_MASH`) | Steel | Cinnabar Island, Lab | Surf após Soul Badge | Corpos metálicos com membros de impacto |
| TUT24 | Extrasensory (`EXTRASENSORY`) | Psychic | Saffron City, Mr. Psychic’s House | Liberar os guardas de Saffron | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT25 | Zen Headbutt (`ZEN_HEADBUTT`) | Psychic | Saffron City, Pidgey House | Liberar os guardas de Saffron | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT26 | Calm Mind (`CALM_MIND`) | Psychic | Saffron City, Saffron Gym | Liberar Saffron e a entrada do ginásio | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT27 | Ice Shard (`ICE_SHARD`) | Ice | Route 20, margem de Cinnabar | Surf após Soul Badge | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT28 | Hail (`HAIL`) | Ice | Cinnabar Island, Pokécenter | Surf após Soul Badge | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT29 | Dragon Claw (`DRAGON_CLAW`) | Dragon | Victory Road 1F | Oito insígnias para entrar na Victory Road | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT30 | Dragon Dance (`DRAGON_DANCE`) | Dragon | Route 23, área externa | Surf e insígnias exigidas nos portões da Liga | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT31 | Dragon Breath (`DRAGON_BREATH`) | Dragon | Mt. Moon, Pokécenter | Chegar pela Route 3 | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT32 | Twister (`TWISTER`) | Dragon | Route 10, Rock Tunnel Pokécenter | Cut para sair de Cerulean por Route 9 | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT33 | Outrage (`OUTRAGE`) | Dragon | Indigo Plateau, lobby | Oito insígnias e atravessar Victory Road | Dragons, agressividade tardia |
| TUT34 | Dragon Tail (`DRAGON_TAIL`) | Dragon | Route 22, área externa | Acesso por Viridian City | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT35 | Crunch (`CRUNCH`) | Dark | Route 7, área externa | Chegar a Celadon por Route 8 ou Saffron | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT36 | Dark Pulse (`DARK_PULSE`) | Dark | Lavender Town, Cubone House | Chegar a Lavender por Rock Tunnel | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT37 | Nasty Plot (`NASTY_PLOT`) | Dark | Lavender Town, Pokécenter | Chegar a Lavender por Rock Tunnel | Usuários psíquicos ou sombrios, preparação tática |
| TUT38 | Feint Attack (`FEINT_ATTACK`) | Dark | Route 16, área externa | Sair de Celadon pela Route 16 | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT39 | Night Slash (`NIGHT_SLASH`) | Dark | Route 17, Cycling Road | Poké Flute para passar Snorlax na Route 16 | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT40 | Sucker Punch (`SUCKER_PUNCH`) | Dark | Route 18, área externa | Chegar pela Cycling Road com Bicycle | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT41 | Fake Tears (`FAKE_TEARS`) | Dark | Celadon City, Chief House | Chegar a Celadon por Route 8 ou Saffron | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT42 | Play Rough (`PLAY_ROUGH`) | Fairy | Fuchsia City, Bill’s Grandpa’s House | Passar por Snorlax com Poké Flute ou usar Surf | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT43 | Dazzling Gleam (`DAZZLING_GLEAM`) | Fairy | Celadon City, Department Store Roof | Chegar a Celadon por Route 8 ou Saffron | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT44 | Charm (`CHARM`) | Fairy | Celadon City, Mansion Roof House | Chegar a Celadon por Route 8 ou Saffron | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT45 | Fairy Wind (`FAIRY_WIND`) | Fairy | Route 14, área externa | Chegar pela região de Fuchsia | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT46 | Draining Kiss (`DRAINING_KISS`) | Fairy | Route 13, área externa | Passar por Snorlax na Route 12 ou vir de Fuchsia | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |
| TUT47 | Moonblast (`MOONBLAST`) | Fairy | Cerulean City, Melanie’s House | Chegar a Cerulean e acessar a casa junto ao rio | Fadas lunares, técnica especial |
| TUT48 | Baby Doll Eyes (`BABY_DOLL_EYES`) | Fairy | Route 15, área externa | Chegar pela região de Fuchsia | Compatibilidade existente em MoveTutorCompatibility; preservar a lista por espécie |

### Critérios de colocação

Os locais percorrem Kanto desde Viridian e Pewter até a Liga. Golpes elementais ficam próximos de áreas temáticas quando possível. Técnicas avançadas recebem acesso tardio. Em casas e prédios compartilhados com personagens existentes, propõe-se adicionar um NPC e preservar os eventos atuais. A disponibilidade de espaço para cada NPC depende de inspeção do mapa.

Os IDs TUT são a referência única de localização dos tutores. Os locais e os NPCs de ensino são propostas, com as condições de acesso indicadas. A compatibilidade de nível permanece disponível independentemente do serviço. A capacidade da lista de candidatos deve ser verificada antes de implementar as ofertas.

## 3. TMs e localização

As 50 TMs originais mantêm seus números e golpes. As 17 técnicas que o checkout colocou em slots antigos passam a TM51–TM67. A lista proposta totaliza 67 TMs distintas. A venda abaixo é proposta como estoque adicional aos eventos originais. Cada balcão precisaria de menu e preços a definir.

| TM | Golpe | Tipo | Localização proposta | Condição de acesso | Antes de Sabrina? |
|---|---|---|---|---|---|
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal | Pewter City, Poké Mart | após Boulder Badge | Sim |
| TM02 | Razor Wind (`RAZOR_WIND`) | Normal | Pewter City, Poké Mart | após Boulder Badge | Sim |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal | Pewter City, Poké Mart | após Boulder Badge | Sim |
| TM04 | Whirlwind (`WHIRLWIND`) | Normal | Pewter City, Poké Mart | após Boulder Badge | Sim |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal | Pewter City, Poké Mart | após Boulder Badge | Sim |
| TM06 | Toxic (`TOXIC`) | Poison | Pewter City, Poké Mart | após Boulder Badge | Sim |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal | Pewter City, Poké Mart | após Boulder Badge | Sim |
| TM08 | Body Slam (`BODY_SLAM`) | Normal | Pewter City, Poké Mart | após Boulder Badge | Sim |
| TM09 | Take Down (`TAKE_DOWN`) | Normal | Cerulean City, Poké Mart | após Cascade Badge | Sim |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal | Cerulean City, Poké Mart | após Cascade Badge | Sim |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water | Cerulean City, Poké Mart | após Cascade Badge | Sim |
| TM12 | Water Gun (`WATER_GUN`) | Water | Cerulean City, Poké Mart | após Cascade Badge | Sim |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice | Cerulean City, Poké Mart | após Cascade Badge | Sim |
| TM14 | Blizzard (`BLIZZARD`) | Ice | Cerulean City, Poké Mart | após Cascade Badge | Sim |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal | Cerulean City, Poké Mart | após Cascade Badge | Sim |
| TM16 | Pay Day (`PAY_DAY`) | Normal | Cerulean City, Poké Mart | após Cascade Badge | Sim |
| TM17 | Submission (`SUBMISSION`) | Fighting | Vermilion City, Poké Mart | após obter Cut e poder usá-lo fora de batalha | Sim |
| TM18 | Counter (`COUNTER`) | Fighting | Vermilion City, Poké Mart | após obter Cut e poder usá-lo fora de batalha | Sim |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting | Vermilion City, Poké Mart | após obter Cut e poder usá-lo fora de batalha | Sim |
| TM20 | Rage (`RAGE`) | Normal | Vermilion City, Poké Mart | após obter Cut e poder usá-lo fora de batalha | Sim |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass | Vermilion City, Poké Mart | após obter Cut e poder usá-lo fora de batalha | Sim |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass | Vermilion City, Poké Mart | após obter Cut e poder usá-lo fora de batalha | Sim |
| TM23 | Dragon Rage (`DRAGON_RAGE`) | Dragon | Vermilion City, Poké Mart | após obter Cut e poder usá-lo fora de batalha | Sim |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric | Vermilion City, Poké Mart | após obter Cut e poder usá-lo fora de batalha | Sim |
| TM25 | Thunder (`THUNDER`) | Electric | Celadon City, Department Store | acesso por Rock Tunnel ou passagem liberada de Saffron | Sim |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground | Celadon City, Department Store | acesso por Rock Tunnel ou passagem liberada de Saffron | Sim |
| TM27 | Fissure (`FISSURE`) | Ground | Celadon City, Department Store | acesso por Rock Tunnel ou passagem liberada de Saffron | Sim |
| TM28 | Dig (`DIG`) | Ground | Celadon City, Department Store | acesso por Rock Tunnel ou passagem liberada de Saffron | Sim |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic | Celadon City, Department Store | acesso por Rock Tunnel ou passagem liberada de Saffron | Sim |
| TM30 | Teleport (`TELEPORT`) | Psychic | Celadon City, Department Store | acesso por Rock Tunnel ou passagem liberada de Saffron | Sim |
| TM31 | Mimic (`MIMIC`) | Normal | Celadon City, Department Store | acesso por Rock Tunnel ou passagem liberada de Saffron | Sim |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal | Celadon City, Department Store | acesso por Rock Tunnel ou passagem liberada de Saffron | Sim |
| TM33 | Reflect (`REFLECT`) | Psychic | Indigo Plateau, balcão proposto | oito insígnias e acesso à Liga | Não |
| TM34 | Bide (`BIDE`) | Normal | Indigo Plateau, balcão proposto | oito insígnias e acesso à Liga | Não |
| TM35 | Metronome (`METRONOME`) | Normal | Indigo Plateau, balcão proposto | oito insígnias e acesso à Liga | Não |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal | Indigo Plateau, balcão proposto | oito insígnias e acesso à Liga | Não |
| TM37 | Egg Bomb (`EGG_BOMB`) | Normal | Indigo Plateau, balcão proposto | oito insígnias e acesso à Liga | Não |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire | Indigo Plateau, balcão proposto | oito insígnias e acesso à Liga | Não |
| TM39 | Swift (`SWIFT`) | Normal | Indigo Plateau, balcão proposto | oito insígnias e acesso à Liga | Não |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal | Indigo Plateau, balcão proposto | oito insígnias e acesso à Liga | Não |
| TM41 | Soft-Boiled (`SOFTBOILED`) | Normal | Indigo Plateau, balcão proposto | oito insígnias e acesso à Liga | Não |
| TM42 | Dream Eater (`DREAM_EATER`) | Psychic | Indigo Plateau, balcão proposto | oito insígnias e acesso à Liga | Não |
| TM43 | Sky Attack (`SKY_ATTACK`) | Flying | Indigo Plateau, balcão proposto | oito insígnias e acesso à Liga | Não |
| TM44 | Rest (`REST`) | Psychic | Indigo Plateau, balcão proposto | oito insígnias e acesso à Liga | Não |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric | Indigo Plateau, balcão proposto | oito insígnias e acesso à Liga | Não |
| TM46 | Psywave (`PSYWAVE`) | Psychic | Indigo Plateau, balcão proposto | oito insígnias e acesso à Liga | Não |
| TM47 | Explosion (`EXPLOSION`) | Normal | Indigo Plateau, balcão proposto | oito insígnias e acesso à Liga | Não |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock | Indigo Plateau, balcão proposto | oito insígnias e acesso à Liga | Não |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal | Indigo Plateau, balcão proposto | oito insígnias e acesso à Liga | Não |
| TM50 | Substitute (`SUBSTITUTE`) | Normal | Indigo Plateau, balcão proposto | oito insígnias e acesso à Liga | Não |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal | Pewter City, Poké Mart | após Boulder Badge | Sim |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying | Pewter City, Poké Mart | após Boulder Badge | Sim |
| TM53 | Brick Break (`BRICK_BREAK`) | Fighting | Pewter City, Poké Mart | após Boulder Badge | Sim |
| TM54 | Rock Tomb (`ROCK_TOMB`) | Rock | Pewter City, Poké Mart | após Boulder Badge | Sim |
| TM55 | Bulldoze (`BULLDOZE`) | Ground | Cerulean City, Poké Mart | após Cascade Badge | Sim |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water | Cerulean City, Poké Mart | após Cascade Badge | Sim |
| TM57 | Scald (`SCALD`) | Water | Cerulean City, Poké Mart | após Cascade Badge | Sim |
| TM58 | Icy Wind (`ICY_WIND`) | Ice | Cerulean City, Poké Mart | após Cascade Badge | Sim |
| TM59 | Iron Head (`IRON_HEAD`) | Steel | Vermilion City, Poké Mart | após obter Cut e poder usá-lo fora de batalha | Sim |
| TM60 | Shadow Claw (`SHADOW_CLAW`) | Ghost | Vermilion City, Poké Mart | após obter Cut e poder usá-lo fora de batalha | Sim |
| TM61 | X Scissor (`X_SCISSOR`) | Bug | Vermilion City, Poké Mart | após obter Cut e poder usá-lo fora de batalha | Sim |
| TM62 | Facade (`FACADE`) | Normal | Vermilion City, Poké Mart | após obter Cut e poder usá-lo fora de batalha | Sim |
| TM63 | Dragon Pulse (`DRAGON_PULSE`) | Dragon | Celadon City, Department Store | acesso por Rock Tunnel ou passagem liberada de Saffron | Sim |
| TM64 | Discharge (`DISCHARGE`) | Electric | Celadon City, Department Store | acesso por Rock Tunnel ou passagem liberada de Saffron | Sim |
| TM65 | Heat Wave (`HEAT_WAVE`) | Fire | Celadon City, Department Store | acesso por Rock Tunnel ou passagem liberada de Saffron | Sim |
| TM66 | Rock Blast (`ROCK_BLAST`) | Rock | Celadon City, Department Store | acesso por Rock Tunnel ou passagem liberada de Saffron | Sim |
| TM67 | Earth Power (`EARTH_POWER`) | Ground | Celadon City, Department Store | acesso por Rock Tunnel ou passagem liberada de Saffron | Sim |

### Justificativa das novas TMs

- TM51 Crush Claw — Ataque de garras de vários animais terrestres e voadores.
- TM52 Air Cutter — Projéteis de ar para aves e outros usuários de asas.
- TM53 Brick Break — Golpe de impacto para lutadores e espécies com membros aptos.
- TM54 Rock Tomb — Controle de velocidade para usuários de pedra e terra.
- TM55 Bulldoze — Ataque terrestre para espécies capazes de golpear o solo.
- TM56 Aqua Tail — Golpe de cauda para usuários aquáticos com cauda ou corpo flexível.
- TM57 Scald — Água aquecida para espécies aquáticas.
- TM58 Icy Wind — Controle de velocidade para usuários de gelo.
- TM59 Iron Head — Impacto da cabeça para espécies robustas.
- TM60 Shadow Claw — Corte para usuários de garras e afinidade espectral.
- TM61 X Scissor — Corte com lâminas ou pinças.
- TM62 Facade — Ataque normal de aplicação ampla.
- TM63 Dragon Pulse — Projeção de energia para usuários dracônicos.
- TM64 Discharge — Descarga para espécies elétricas.
- TM65 Heat Wave — Onda de calor para espécies de fogo.
- TM66 Rock Blast — Projéteis para usuários de rocha.
- TM67 Earth Power — Energia terrestre para espécies de afinidade Ground.

A compatibilidade das 50 TMs originais foi recuperada dos dados de espécies na revisão local anterior a 5d5c0c51. As 17 novas preservam as famílias habilitadas no checkout e recebem candidatos de anatomia e tipo. Cortes exigem membros ou lâminas, golpes de dragão exigem afinidade dracônica e técnicas elementais seguem o tipo. A matriz por espécie abaixo define as escolhas concretas.

**Progressão proposta** — 49/67 = 73,1%. Pewter exige Boulder; Cerulean exige Cascade para o estoque; Vermilion exige Cut utilizável, que depende de Cascade e do S.S. Anne. Celadon pode ser alcançada antes de Sabrina pela Route 9, Rock Tunnel, Lavender e Route 8, com Cut para a saída de Cerulean. Flash é opcional para atravessar o túnel. A alternativa pelo corredor de Saffron depende de liberar os guardas. As outras 18 TMs são propostas para venda em Indigo Plateau após as oito insígnias. A primeira batalha contra Sabrina continua possível sem comprar essas TMs. O percentual depende dos novos balcões e seus bloqueios, ainda não implementados.

**Limites técnicos** — O checkout define 50 TMs físicas nos IDs $C9–$FA e cinco HMs em $C4–$C8. A lista atual remapeia 17 dessas TMs. A proposta restaura a tabela original e atribui números lógicos 51–67 às novas. A sequência física terminaria em $10B, fora do byte de item. Não basta aumentar NUM_TMS, pois isso altera a interpretação dos IDs e os limites da bolsa.
**Representação proposta** — Manter os 50 itens e as cinco HMs atuais. Adicionar uma interface de estojo para TM51–TM67, com 17 contadores de um byte em área persistente própria. O estojo deve oferecer compra, seleção de Pokémon, consumo após ensino e exibição de quantidade. A representação exige espaço no save, checksum e migração de saves antigos com contadores zerados. A capacidade por contador e a posição da área persistente precisam de revisão. Preservar as TMs antigas na bolsa e as HMs reutilizáveis.
**Compatibilidade** — Manter os 55 bits atuais de TM/HM e acrescentar uma tabela separada de 17 bits por espécie para TM51–TM67. O total lógico é 72 flags, equivalentes a nove bytes se reunidos. A tabela separada preserva o tamanho atual dos cabeçalhos. Revisar seleção de golpe, verificação de compatibilidade, preços, lojas, interface e leitura dos dados de espécie. O checkout ainda não implementa esse estojo.

## 4. Learnsets dos 153 Pokémon

O ID TUT de cada golpe aponta para a localização e a condição de acesso definidas na seção 2. Os endereços dos tutores são mantidos apenas naquela tabela.

#### #001 — Bulbasaur

**Tipagem** — Grass / Poison  
**Linhagem** — Bulbasaur → Ivysaur → Venusaur  
**Primeira captura possível** — Cerulean City, nível 10, presente após amizade com Pikachu.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Growl (`GROWL`) | Normal |
| 7 | Leech Seed (`LEECH_SEED`) | Grass |
| 13 | Vine Whip (`VINE_WHIP`) | Grass |
| 20 | Poisonpowder (`POISONPOWDER`) | Poison |
| 27 | Razor Leaf (`RAZOR_LEAF`) | Grass |
| 34 | Growth (`GROWTH`) | Normal |
| 41 | Sleep Powder (`SLEEP_POWDER`) | Grass |
| 48 | Solar Beam (`SOLARBEAM`) | Grass |
| 52 | Sludge Bomb (`SLUDGE_BOMB`) | Poison |
| 56 | Leaf Blade (`LEAF_BLADE`) | Grass |
| 60 | Energy Ball (`ENERGY_BALL`) | Grass |
| 64 | Petal Dance (`PETAL_DANCE`) | Grass |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Energy Ball, Leaf Blade, Petal Dance, Sludge Bomb; TM/HM: Rage, Take Down.

#### #002 — Ivysaur

**Tipagem** — Grass / Poison  
**Linhagem** — Bulbasaur → Ivysaur → Venusaur  
**Primeira captura possível** — evoluir Bulbasaur (LEVEL, 16, IVYSAUR); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Growl (`GROWL`) | Normal |
| 1 | Leech Seed (`LEECH_SEED`) | Grass |
| 13 | Vine Whip (`VINE_WHIP`) | Grass |
| 22 | Poisonpowder (`POISONPOWDER`) | Poison |
| 26 | Leaf Blade (`LEAF_BLADE`) | Grass |
| 30 | Razor Leaf (`RAZOR_LEAF`) | Grass |
| 34 | Sludge Bomb (`SLUDGE_BOMB`) | Poison |
| 38 | Growth (`GROWTH`) | Normal |
| 42 | Energy Ball (`ENERGY_BALL`) | Grass |
| 46 | Sleep Powder (`SLEEP_POWDER`) | Grass |
| 54 | Solar Beam (`SOLARBEAM`) | Grass |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Energy Ball, Leaf Blade, Sludge Bomb; TM/HM: Rage, Take Down.

#### #003 — Venusaur

**Tipagem** — Grass / Poison  
**Linhagem** — Bulbasaur → Ivysaur → Venusaur  
**Primeira captura possível** — evoluir Ivysaur (LEVEL, 32, VENUSAUR); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Growl (`GROWL`) | Normal |
| 1 | Leech Seed (`LEECH_SEED`) | Grass |
| 1 | Vine Whip (`VINE_WHIP`) | Grass |
| 22 | Poisonpowder (`POISONPOWDER`) | Poison |
| 28 | Leaf Blade (`LEAF_BLADE`) | Grass |
| 30 | Razor Leaf (`RAZOR_LEAF`) | Grass |
| 34 | Sludge Bomb (`SLUDGE_BOMB`) | Poison |
| 38 | Energy Ball (`ENERGY_BALL`) | Grass |
| 43 | Growth (`GROWTH`) | Normal |
| 55 | Sleep Powder (`SLEEP_POWDER`) | Grass |
| 65 | Solar Beam (`SOLARBEAM`) | Grass |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Energy Ball, Sludge Bomb; TM/HM: Rage, Take Down.

#### #004 — Charmander

**Tipagem** — Fire  
**Linhagem** — Charmander → Charmeleon → Charizard  
**Primeira captura possível** — Route 24, nível 10, presente após conversar com a NPC.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Scratch (`SCRATCH`) | Normal |
| 1 | Growl (`GROWL`) | Normal |
| 9 | Ember (`EMBER`) | Fire |
| 15 | Leer (`LEER`) | Normal |
| 22 | Rage (`RAGE`) | Normal |
| 26 | Fire Fang (`FIRE_FANG`) | Fire |
| 30 | Slash (`SLASH`) | Normal |
| 34 | Fire Punch (`FIRE_PUNCH`) | Fire |
| 38 | Flamethrower (`FLAMETHROWER`) | Fire |
| 42 | Roar (`ROAR`) | Normal |
| 46 | Fire Spin (`FIRE_SPIN`) | Fire |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM23 | Dragon Rage (`DRAGON_RAGE`) | Dragon |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM65 | Heat Wave (`HEAT_WAVE`) | Fire |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Dragon Rage (`DRAGON_RAGE`) | Dragon | TUT12 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Fire Fang, Fire Punch, Roar; TM/HM: Counter, Dig, Dragon Rage, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down.

#### #005 — Charmeleon

**Tipagem** — Fire  
**Linhagem** — Charmander → Charmeleon → Charizard  
**Primeira captura possível** — evoluir Charmander (LEVEL, 16, CHARMELEON); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Scratch (`SCRATCH`) | Normal |
| 1 | Growl (`GROWL`) | Normal |
| 1 | Ember (`EMBER`) | Fire |
| 15 | Leer (`LEER`) | Normal |
| 24 | Rage (`RAGE`) | Normal |
| 29 | Fire Fang (`FIRE_FANG`) | Fire |
| 33 | Slash (`SLASH`) | Normal |
| 42 | Flamethrower (`FLAMETHROWER`) | Fire |
| 56 | Fire Spin (`FIRE_SPIN`) | Fire |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM23 | Dragon Rage (`DRAGON_RAGE`) | Dragon |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM65 | Heat Wave (`HEAT_WAVE`) | Fire |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Dragon Rage (`DRAGON_RAGE`) | Dragon | TUT12 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Fire Fang; TM/HM: Counter, Dig, Dragon Rage, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down.

#### #006 — Charizard

**Tipagem** — Fire / Flying  
**Linhagem** — Charmander → Charmeleon → Charizard  
**Primeira captura possível** — evoluir Charmeleon (LEVEL, 36, CHARIZARD); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Scratch (`SCRATCH`) | Normal |
| 1 | Growl (`GROWL`) | Normal |
| 1 | Ember (`EMBER`) | Fire |
| 1 | Leer (`LEER`) | Normal |
| 24 | Rage (`RAGE`) | Normal |
| 36 | Slash (`SLASH`) | Normal |
| 40 | Dragon Dance (`DRAGON_DANCE`) | Dragon |
| 46 | Flamethrower (`FLAMETHROWER`) | Fire |
| 50 | Dragon Claw (`DRAGON_CLAW`) | Dragon |
| 55 | Fire Spin (`FIRE_SPIN`) | Fire |
| 59 | Fire Fang (`FIRE_FANG`) | Fire |
| 63 | Dragon Pulse (`DRAGON_PULSE`) | Dragon |
| 67 | Dragon Breath (`DRAGON_BREATH`) | Dragon |
| 71 | Twister (`TWISTER`) | Dragon |
| 75 | Outrage (`OUTRAGE`) | Dragon |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| HM02 | Fly (`FLY`) | Flying |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM23 | Dragon Rage (`DRAGON_RAGE`) | Dragon |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM62 | Facade (`FACADE`) | Normal |
| TM63 | Dragon Pulse (`DRAGON_PULSE`) | Dragon |
| TM65 | Heat Wave (`HEAT_WAVE`) | Fire |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Dragon Rage (`DRAGON_RAGE`) | Dragon | TUT12 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Outrage (`OUTRAGE`) | Dragon | TUT33 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Dragon Breath, Dragon Claw, Dragon Dance, Dragon Pulse, Fire Fang, Outrage, Twister; TM/HM: Counter, Dig, Dragon Pulse, Dragon Rage, Fissure, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down; tutor: Outrage.

#### #007 — Squirtle

**Tipagem** — Water  
**Linhagem** — Squirtle → Wartortle → Blastoise  
**Primeira captura possível** — Vermilion City, nível 10, presente de Officer Jenny.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Tail Whip (`TAIL_WHIP`) | Normal |
| 8 | Bubble (`BUBBLE`) | Water |
| 15 | Water Gun (`WATER_GUN`) | Water |
| 22 | Bite (`BITE`) | Dark |
| 28 | Withdraw (`WITHDRAW`) | Water |
| 35 | Skull Bash (`SKULL_BASH`) | Normal |
| 42 | Hydro Pump (`HYDRO_PUMP`) | Water |
| 46 | Aqua Tail (`AQUA_TAIL`) | Water |
| 50 | Waterfall (`WATERFALL`) | Water |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Aqua Tail, Waterfall; TM/HM: Blizzard, Bubble Beam, Counter, Dig, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down, Water Gun.

#### #008 — Wartortle

**Tipagem** — Water  
**Linhagem** — Squirtle → Wartortle → Blastoise  
**Primeira captura possível** — evoluir Squirtle (LEVEL, 16, WARTORTLE); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Tail Whip (`TAIL_WHIP`) | Normal |
| 1 | Bubble (`BUBBLE`) | Water |
| 15 | Water Gun (`WATER_GUN`) | Water |
| 24 | Bite (`BITE`) | Dark |
| 31 | Withdraw (`WITHDRAW`) | Water |
| 35 | Aqua Tail (`AQUA_TAIL`) | Water |
| 39 | Skull Bash (`SKULL_BASH`) | Normal |
| 47 | Hydro Pump (`HYDRO_PUMP`) | Water |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Aqua Tail; TM/HM: Blizzard, Bubble Beam, Counter, Dig, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down, Water Gun.

#### #009 — Blastoise

**Tipagem** — Water  
**Linhagem** — Squirtle → Wartortle → Blastoise  
**Primeira captura possível** — evoluir Wartortle (LEVEL, 36, BLASTOISE); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Tail Whip (`TAIL_WHIP`) | Normal |
| 1 | Bubble (`BUBBLE`) | Water |
| 1 | Water Gun (`WATER_GUN`) | Water |
| 24 | Bite (`BITE`) | Dark |
| 31 | Withdraw (`WITHDRAW`) | Water |
| 36 | Aqua Tail (`AQUA_TAIL`) | Water |
| 42 | Skull Bash (`SKULL_BASH`) | Normal |
| 52 | Hydro Pump (`HYDRO_PUMP`) | Water |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Aqua Tail; TM/HM: Blizzard, Bubble Beam, Counter, Dig, Fissure, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down, Water Gun.

#### #010 — Caterpie

**Tipagem** — Bug  
**Linhagem** — Caterpie → Metapod → Butterfree  
**Primeira captura possível** — Viridian Forest, nível 3, caminhada; acesso à área pela campanha; método conforme tabela de origem.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | String Shot (`STRING_SHOT`) | Bug |
| 14 | Bug Bite (`BUG_BITE`) | Bug |
| 18 | Bug Buzz (`BUG_BUZZ`) | Bug |
| 25 | Twineedle (`TWINEEDLE`) | Bug |
| 29 | Spore (`SPORE`) | Grass |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
Nenhum

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
Nenhum

**Acréscimos propostos** — nível: Bug Bite, Bug Buzz, Spore, Twineedle.

#### #011 — Metapod

**Tipagem** — Bug  
**Linhagem** — Caterpie → Metapod → Butterfree  
**Primeira captura possível** — evoluir Caterpie (LEVEL, 7, METAPOD); captura direta também em Viridian Forest, nível 4, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Harden (`HARDEN`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
Nenhum

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
Nenhum

#### #012 — Butterfree

**Tipagem** — Bug / Flying  
**Linhagem** — Caterpie → Metapod → Butterfree  
**Primeira captura possível** — evoluir Metapod (LEVEL, 10, BUTTERFREE); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Confusion (`CONFUSION`) | Psychic |
| 13 | Poisonpowder (`POISONPOWDER`) | Poison |
| 14 | Stun Spore (`STUN_SPORE`) | Grass |
| 15 | Sleep Powder (`SLEEP_POWDER`) | Grass |
| 18 | Supersonic (`SUPERSONIC`) | Normal |
| 23 | Whirlwind (`WHIRLWIND`) | Normal |
| 28 | Gust (`GUST`) | Normal |
| 28 | Quiver Dance (`QUIVER_DANCE`) | Bug |
| 34 | Psybeam (`PSYBEAM`) | Psychic |
| 38 | Bug Buzz (`BUG_BUZZ`) | Bug |
| 42 | Bug Bite (`BUG_BITE`) | Bug |
| 46 | Ominous Wind (`OMINOUS_WIND`) | Ghost |
| 50 | Fairy Wind (`FAIRY_WIND`) | Fairy |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM05 | Flash (`FLASH`) | Normal |
| TM02 | Razor Wind (`RAZOR_WIND`) | Normal |
| TM04 | Whirlwind (`WHIRLWIND`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM61 | X Scissor (`X_SCISSOR`) | Bug |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Quiver Dance (`QUIVER_DANCE`) | Bug | TUT19 |
| Rage (`RAGE`) | Normal | TUT17 |
| Razor Wind (`RAZOR_WIND`) | Normal | TUT03 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Bug Bite, Bug Buzz, Fairy Wind, Ominous Wind; TM/HM: Rage, Razor Wind, Take Down; tutor: Quiver Dance.

#### #013 — Weedle

**Tipagem** — Bug / Poison  
**Linhagem** — Weedle → Kakuna → Beedrill  
**Primeira captura possível** — Viridian Forest, nível 4, proposta V1, caminhada.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Poison Sting (`POISON_STING`) | Poison |
| 1 | String Shot (`STRING_SHOT`) | Bug |
| 14 | Bug Buzz (`BUG_BUZZ`) | Bug |
| 18 | Sludge Bomb (`SLUDGE_BOMB`) | Poison |
| 25 | Spore (`SPORE`) | Grass |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
Nenhum

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
Nenhum

**Acréscimos propostos** — nível: Bug Buzz, Sludge Bomb, Spore.

#### #014 — Kakuna

**Tipagem** — Bug / Poison  
**Linhagem** — Weedle → Kakuna → Beedrill  
**Primeira captura possível** — evoluir Weedle (LEVEL, 7, KAKUNA); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Harden (`HARDEN`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
Nenhum

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
Nenhum

#### #015 — Beedrill

**Tipagem** — Bug / Poison  
**Linhagem** — Weedle → Kakuna → Beedrill  
**Primeira captura possível** — evoluir Kakuna (LEVEL, 10, BEEDRILL); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Fury Attack (`FURY_ATTACK`) | Normal |
| 16 | Focus Energy (`FOCUS_ENERGY`) | Normal |
| 20 | Twineedle (`TWINEEDLE`) | Bug |
| 25 | Rage (`RAGE`) | Normal |
| 30 | Pin Missile (`PIN_MISSILE`) | Bug |
| 35 | Agility (`AGILITY`) | Psychic |
| 39 | Sludge Bomb (`SLUDGE_BOMB`) | Poison |
| 43 | Bug Buzz (`BUG_BUZZ`) | Bug |
| 47 | Quiver Dance (`QUIVER_DANCE`) | Bug |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM61 | X Scissor (`X_SCISSOR`) | Bug |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Bug Bite (`BUG_BITE`) | Bug | TUT20 |
| Quiver Dance (`QUIVER_DANCE`) | Bug | TUT19 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Bug Buzz, Quiver Dance, Sludge Bomb; TM/HM: Rage, Take Down; tutor: Quiver Dance.

#### #016 — Pidgey

**Tipagem** — Normal / Flying  
**Linhagem** — Pidgey → Pidgeotto → Pidgeot  
**Primeira captura possível** — Route 1, nível 2, caminhada; acesso à área pela campanha; método conforme tabela de origem.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Gust (`GUST`) | Normal |
| 5 | Sand Attack (`SAND_ATTACK`) | Normal |
| 12 | Quick Attack (`QUICK_ATTACK`) | Normal |
| 19 | Whirlwind (`WHIRLWIND`) | Normal |
| 23 | Facade (`FACADE`) | Normal |
| 28 | Wing Attack (`WING_ATTACK`) | Flying |
| 32 | Aerial Ace (`AERIAL_ACE`) | Flying |
| 36 | Agility (`AGILITY`) | Psychic |
| 40 | Feather Dance (`FEATHER_DANCE`) | Flying |
| 44 | Mirror Move (`MIRROR_MOVE`) | Flying |
| 48 | Ominous Wind (`OMINOUS_WIND`) | Ghost |
| 52 | Twister (`TWISTER`) | Dragon |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM02 | Fly (`FLY`) | Flying |
| TM02 | Razor Wind (`RAZOR_WIND`) | Normal |
| TM04 | Whirlwind (`WHIRLWIND`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM43 | Sky Attack (`SKY_ATTACK`) | Flying |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Razor Wind (`RAZOR_WIND`) | Normal | TUT03 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Aerial Ace, Facade, Feather Dance, Ominous Wind, Twister; TM/HM: Rage, Razor Wind, Take Down.

#### #017 — Pidgeotto

**Tipagem** — Normal / Flying  
**Linhagem** — Pidgey → Pidgeotto → Pidgeot  
**Primeira captura possível** — evoluir Pidgey (LEVEL, 18, PIDGEOTTO); captura direta também em Route 11, nível 18, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Gust (`GUST`) | Normal |
| 1 | Sand Attack (`SAND_ATTACK`) | Normal |
| 12 | Quick Attack (`QUICK_ATTACK`) | Normal |
| 21 | Whirlwind (`WHIRLWIND`) | Normal |
| 25 | Ominous Wind (`OMINOUS_WIND`) | Ghost |
| 31 | Wing Attack (`WING_ATTACK`) | Flying |
| 35 | Aerial Ace (`AERIAL_ACE`) | Flying |
| 40 | Agility (`AGILITY`) | Psychic |
| 44 | Facade (`FACADE`) | Normal |
| 49 | Mirror Move (`MIRROR_MOVE`) | Flying |
| 53 | Feather Dance (`FEATHER_DANCE`) | Flying |
| 57 | Twister (`TWISTER`) | Dragon |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM02 | Fly (`FLY`) | Flying |
| TM02 | Razor Wind (`RAZOR_WIND`) | Normal |
| TM04 | Whirlwind (`WHIRLWIND`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM43 | Sky Attack (`SKY_ATTACK`) | Flying |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Razor Wind (`RAZOR_WIND`) | Normal | TUT03 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Aerial Ace, Facade, Feather Dance, Ominous Wind, Twister; TM/HM: Rage, Razor Wind, Take Down.

#### #018 — Pidgeot

**Tipagem** — Normal / Flying  
**Linhagem** — Pidgey → Pidgeotto → Pidgeot  
**Primeira captura possível** — evoluir Pidgeotto (LEVEL, 36, PIDGEOT); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Gust (`GUST`) | Normal |
| 1 | Sand Attack (`SAND_ATTACK`) | Normal |
| 1 | Quick Attack (`QUICK_ATTACK`) | Normal |
| 21 | Whirlwind (`WHIRLWIND`) | Normal |
| 28 | Aerial Ace (`AERIAL_ACE`) | Flying |
| 31 | Wing Attack (`WING_ATTACK`) | Flying |
| 36 | Ominous Wind (`OMINOUS_WIND`) | Ghost |
| 40 | Facade (`FACADE`) | Normal |
| 44 | Agility (`AGILITY`) | Psychic |
| 48 | Feather Dance (`FEATHER_DANCE`) | Flying |
| 54 | Mirror Move (`MIRROR_MOVE`) | Flying |
| 58 | Twister (`TWISTER`) | Dragon |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM02 | Fly (`FLY`) | Flying |
| TM02 | Razor Wind (`RAZOR_WIND`) | Normal |
| TM04 | Whirlwind (`WHIRLWIND`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM43 | Sky Attack (`SKY_ATTACK`) | Flying |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Razor Wind (`RAZOR_WIND`) | Normal | TUT03 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Facade, Feather Dance, Ominous Wind, Twister; TM/HM: Rage, Razor Wind, Take Down.

#### #019 — Rattata

**Tipagem** — Normal  
**Linhagem** — Rattata → Raticate  
**Primeira captura possível** — Route 1, nível 2, caminhada; acesso à área pela campanha; método conforme tabela de origem.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Tail Whip (`TAIL_WHIP`) | Normal |
| 7 | Quick Attack (`QUICK_ATTACK`) | Normal |
| 14 | Hyper Fang (`HYPER_FANG`) | Normal |
| 18 | Facade (`FACADE`) | Normal |
| 23 | Focus Energy (`FOCUS_ENERGY`) | Normal |
| 27 | Crunch (`CRUNCH`) | Dark |
| 34 | Super Fang (`SUPER_FANG`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Dig (`DIG`) | Ground | TUT16 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Crunch, Facade; TM/HM: Blizzard, Bubble Beam, Dig, Rage, Take Down, Thunder, Thunderbolt, Water Gun.

#### #020 — Raticate

**Tipagem** — Normal  
**Linhagem** — Rattata → Raticate  
**Primeira captura possível** — evoluir Rattata (LEVEL, 20, RATICATE); captura direta também em Route 11, nível 17, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Tail Whip (`TAIL_WHIP`) | Normal |
| 1 | Quick Attack (`QUICK_ATTACK`) | Normal |
| 14 | Hyper Fang (`HYPER_FANG`) | Normal |
| 27 | Focus Energy (`FOCUS_ENERGY`) | Normal |
| 32 | Facade (`FACADE`) | Normal |
| 36 | Crunch (`CRUNCH`) | Dark |
| 41 | Super Fang (`SUPER_FANG`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Dig (`DIG`) | Ground | TUT16 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Crunch, Facade; TM/HM: Blizzard, Bubble Beam, Dig, Rage, Take Down, Thunder, Thunderbolt, Water Gun.

#### #021 — Spearow

**Tipagem** — Normal / Flying  
**Linhagem** — Spearow → Fearow  
**Primeira captura possível** — Route 16, nível 22, caminhada; Poké Flute para passar Snorlax, ou acesso alternativo por Surf.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Peck (`PECK`) | Flying |
| 1 | Growl (`GROWL`) | Normal |
| 9 | Leer (`LEER`) | Normal |
| 15 | Fury Attack (`FURY_ATTACK`) | Normal |
| 22 | Mirror Move (`MIRROR_MOVE`) | Flying |
| 29 | Drill Peck (`DRILL_PECK`) | Flying |
| 36 | Agility (`AGILITY`) | Psychic |
| 40 | Facade (`FACADE`) | Normal |
| 44 | Air Cutter (`AIR_CUTTER`) | Flying |
| 48 | Feather Dance (`FEATHER_DANCE`) | Flying |
| 52 | Steel Wing (`STEEL_WING`) | Steel |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM02 | Fly (`FLY`) | Flying |
| TM02 | Razor Wind (`RAZOR_WIND`) | Normal |
| TM04 | Whirlwind (`WHIRLWIND`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM43 | Sky Attack (`SKY_ATTACK`) | Flying |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Razor Wind (`RAZOR_WIND`) | Normal | TUT03 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Air Cutter, Facade, Feather Dance, Steel Wing; TM/HM: Rage, Razor Wind, Take Down.

#### #022 — Fearow

**Tipagem** — Normal / Flying  
**Linhagem** — Spearow → Fearow  
**Primeira captura possível** — evoluir Spearow (LEVEL, 20, FEAROW); captura direta também em Route 16, nível 24, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Peck (`PECK`) | Flying |
| 1 | Growl (`GROWL`) | Normal |
| 1 | Leer (`LEER`) | Normal |
| 15 | Fury Attack (`FURY_ATTACK`) | Normal |
| 25 | Mirror Move (`MIRROR_MOVE`) | Flying |
| 30 | Facade (`FACADE`) | Normal |
| 34 | Drill Peck (`DRILL_PECK`) | Flying |
| 38 | Air Cutter (`AIR_CUTTER`) | Flying |
| 43 | Agility (`AGILITY`) | Psychic |
| 47 | Steel Wing (`STEEL_WING`) | Steel |
| 51 | Feint Attack (`FEINT_ATTACK`) | Dark |
| 55 | Feather Dance (`FEATHER_DANCE`) | Flying |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM02 | Fly (`FLY`) | Flying |
| TM02 | Razor Wind (`RAZOR_WIND`) | Normal |
| TM04 | Whirlwind (`WHIRLWIND`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM43 | Sky Attack (`SKY_ATTACK`) | Flying |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Feint Attack (`FEINT_ATTACK`) | Dark | TUT38 |
| Rage (`RAGE`) | Normal | TUT17 |
| Razor Wind (`RAZOR_WIND`) | Normal | TUT03 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Air Cutter, Facade, Feather Dance, Feint Attack, Steel Wing; TM/HM: Rage, Razor Wind, Take Down.

#### #023 — Ekans

**Tipagem** — Poison  
**Linhagem** — Ekans → Arbok  
**Primeira captura possível** — Route 3, nível 9, proposta V1, caminhada.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Wrap (`WRAP`) | Normal |
| 1 | Leer (`LEER`) | Normal |
| 10 | Poison Sting (`POISON_STING`) | Poison |
| 17 | Bite (`BITE`) | Dark |
| 24 | Glare (`GLARE`) | Normal |
| 31 | Screech (`SCREECH`) | Normal |
| 38 | Acid (`ACID`) | Poison |
| 42 | Sludge Bomb (`SLUDGE_BOMB`) | Poison |
| 46 | Dragon Tail (`DRAGON_TAIL`) | Dragon |
| 50 | Crunch (`CRUNCH`) | Dark |
| 54 | Sucker Punch (`SUCKER_PUNCH`) | Dark |
| 58 | Sludge (`SLUDGE`) | Poison |
| 62 | Constrict (`CONSTRICT`) | Normal |
| 66 | Super Fang (`SUPER_FANG`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Constrict, Crunch, Dragon Tail, Sludge, Sludge Bomb, Sucker Punch, Super Fang; TM/HM: Dig, Fissure, Rage, Take Down.

#### #024 — Arbok

**Tipagem** — Poison  
**Linhagem** — Ekans → Arbok  
**Primeira captura possível** — evoluir Ekans (LEVEL, 22, ARBOK); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Wrap (`WRAP`) | Normal |
| 1 | Leer (`LEER`) | Normal |
| 1 | Poison Sting (`POISON_STING`) | Poison |
| 17 | Bite (`BITE`) | Dark |
| 23 | Sucker Punch (`SUCKER_PUNCH`) | Dark |
| 27 | Glare (`GLARE`) | Normal |
| 28 | Sludge Bomb (`SLUDGE_BOMB`) | Poison |
| 32 | Dragon Tail (`DRAGON_TAIL`) | Dragon |
| 36 | Screech (`SCREECH`) | Normal |
| 40 | Crunch (`CRUNCH`) | Dark |
| 47 | Acid (`ACID`) | Poison |
| 51 | Hyper Fang (`HYPER_FANG`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Crunch (`CRUNCH`) | Dark | TUT35 |
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Crunch, Dragon Tail, Hyper Fang, Sucker Punch; TM/HM: Dig, Fissure, Rage, Take Down.

#### #025 — Pikachu

**Tipagem** — Electric  
**Linhagem** — Pikachu → Raichu  
**Primeira captura possível** — Pallet Town, nível 5, inicial obrigatório.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Thundershock (`THUNDERSHOCK`) | Electric |
| 1 | Growl (`GROWL`) | Normal |
| 6 | Tail Whip (`TAIL_WHIP`) | Normal |
| 8 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| 11 | Quick Attack (`QUICK_ATTACK`) | Normal |
| 15 | Double Team (`DOUBLE_TEAM`) | Normal |
| 20 | Slam (`SLAM`) | Normal |
| 26 | Thunderbolt (`THUNDERBOLT`) | Electric |
| 33 | Agility (`AGILITY`) | Psychic |
| 37 | Thunder Fang (`THUNDER_FANG`) | Electric |
| 41 | Thunder (`THUNDER`) | Electric |
| 45 | Discharge (`DISCHARGE`) | Electric |
| 50 | Light Screen (`LIGHT_SCREEN`) | Psychic |
| 54 | Charge (`CHARGE`) | Electric |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM05 | Flash (`FLASH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM16 | Pay Day (`PAY_DAY`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM64 | Discharge (`DISCHARGE`) | Electric |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Pay Day (`PAY_DAY`) | Normal | TUT02 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Charge, Discharge, Thunder Fang; TM/HM: Mega Kick, Mega Punch, Pay Day, Rage, Seismic Toss, Take Down, Thunder, Thunderbolt.

#### #026 — Raichu

**Tipagem** — Electric  
**Linhagem** — Pikachu → Raichu  
**Primeira captura possível** — evoluir Pikachu (ITEM, THUNDER_STONE, 1, RAICHU); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Thundershock (`THUNDERSHOCK`) | Electric |
| 1 | Growl (`GROWL`) | Normal |
| 1 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| 28 | Thunder Fang (`THUNDER_FANG`) | Electric |
| 32 | Discharge (`DISCHARGE`) | Electric |
| 36 | Charge (`CHARGE`) | Electric |
| 40 | Thunder Punch (`THUNDERPUNCH`) | Electric |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM05 | Flash (`FLASH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM16 | Pay Day (`PAY_DAY`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM64 | Discharge (`DISCHARGE`) | Electric |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Pay Day (`PAY_DAY`) | Normal | TUT02 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Charge, Discharge, Thunder Punch; TM/HM: Mega Kick, Mega Punch, Pay Day, Rage, Seismic Toss, Take Down, Thunder, Thunderbolt.

#### #027 — Sandshrew

**Tipagem** — Ground  
**Linhagem** — Sandshrew → Sandslash  
**Primeira captura possível** — Route 3, nível 8, caminhada; acesso à área pela campanha; método conforme tabela de origem.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Scratch (`SCRATCH`) | Normal |
| 10 | Sand Attack (`SAND_ATTACK`) | Normal |
| 17 | Slash (`SLASH`) | Normal |
| 24 | Poison Sting (`POISON_STING`) | Poison |
| 31 | Swift (`SWIFT`) | Normal |
| 38 | Fury Swipes (`FURY_SWIPES`) | Normal |
| 42 | Crush Claw (`CRUSH_CLAW`) | Normal |
| 46 | Bulldoze (`BULLDOZE`) | Ground |
| 50 | Metal Claw (`METAL_CLAW`) | Steel |
| 54 | Bone Club (`BONE_CLUB`) | Ground |
| 58 | Bonemerang (`BONEMERANG`) | Ground |
| 62 | Sharpen (`SHARPEN`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM55 | Bulldoze (`BULLDOZE`) | Ground |
| TM67 | Earth Power (`EARTH_POWER`) | Ground |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Bonemerang, Bone Club, Bulldoze, Crush Claw, Metal Claw, Sharpen; TM/HM: Crush Claw, Dig, Fissure, Rage, Seismic Toss, Take Down.

#### #028 — Sandslash

**Tipagem** — Ground  
**Linhagem** — Sandshrew → Sandslash  
**Primeira captura possível** — evoluir Sandshrew (LEVEL, 22, SANDSLASH); captura direta também em Cerulean Cave 1F, nível 52, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Scratch (`SCRATCH`) | Normal |
| 1 | Sand Attack (`SAND_ATTACK`) | Normal |
| 17 | Slash (`SLASH`) | Normal |
| 23 | Metal Claw (`METAL_CLAW`) | Steel |
| 27 | Poison Sting (`POISON_STING`) | Poison |
| 28 | Mud Sport (`MUD_SPORT`) | Ground |
| 32 | Crush Claw (`CRUSH_CLAW`) | Normal |
| 36 | Swift (`SWIFT`) | Normal |
| 40 | Bulldoze (`BULLDOZE`) | Ground |
| 47 | Fury Swipes (`FURY_SWIPES`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM55 | Bulldoze (`BULLDOZE`) | Ground |
| TM67 | Earth Power (`EARTH_POWER`) | Ground |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Bulldoze, Crush Claw, Metal Claw; TM/HM: Crush Claw, Dig, Fissure, Rage, Seismic Toss, Take Down.

#### #029 — Nidoran♀

**Tipagem** — Poison  
**Linhagem** — Nidoran♀ → Nidorina → Nidoqueen  
**Primeira captura possível** — Route 10, nível 17, proposta V1, caminhada.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Growl (`GROWL`) | Normal |
| 1 | Tackle (`TACKLE`) | Normal |
| 8 | Scratch (`SCRATCH`) | Normal |
| 12 | Double Kick (`DOUBLE_KICK`) | Fighting |
| 17 | Poison Sting (`POISON_STING`) | Poison |
| 23 | Tail Whip (`TAIL_WHIP`) | Normal |
| 30 | Bite (`BITE`) | Dark |
| 34 | Sludge Bomb (`SLUDGE_BOMB`) | Poison |
| 38 | Fury Swipes (`FURY_SWIPES`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Sludge Bomb; TM/HM: Blizzard, Rage, Take Down, Thunder, Thunderbolt.

#### #030 — Nidorina

**Tipagem** — Poison  
**Linhagem** — Nidoran♀ → Nidorina → Nidoqueen  
**Primeira captura possível** — evoluir Nidoran♀ (LEVEL, 16, NIDORINA); captura direta também em Route 23, nível 41, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Growl (`GROWL`) | Normal |
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Scratch (`SCRATCH`) | Normal |
| 12 | Double Kick (`DOUBLE_KICK`) | Fighting |
| 19 | Poison Sting (`POISON_STING`) | Poison |
| 27 | Tail Whip (`TAIL_WHIP`) | Normal |
| 32 | Sludge Bomb (`SLUDGE_BOMB`) | Poison |
| 36 | Bite (`BITE`) | Dark |
| 46 | Fury Swipes (`FURY_SWIPES`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Horn Drill (`HORN_DRILL`) | Normal | TUT05 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Sludge Bomb; TM/HM: Blizzard, Bubble Beam, Horn Drill, Rage, Take Down, Thunder, Thunderbolt, Water Gun.

#### #031 — Nidoqueen

**Tipagem** — Poison / Ground  
**Linhagem** — Nidoran♀ → Nidorina → Nidoqueen  
**Primeira captura possível** — evoluir Nidorina (ITEM, MOON_STONE, 1, NIDOQUEEN); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Scratch (`SCRATCH`) | Normal |
| 1 | Tail Whip (`TAIL_WHIP`) | Normal |
| 1 | Body Slam (`BODY_SLAM`) | Normal |
| 12 | Double Kick (`DOUBLE_KICK`) | Fighting |
| 32 | Sludge Bomb (`SLUDGE_BOMB`) | Poison |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM16 | Pay Day (`PAY_DAY`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM55 | Bulldoze (`BULLDOZE`) | Ground |
| TM67 | Earth Power (`EARTH_POWER`) | Ground |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Horn Drill (`HORN_DRILL`) | Normal | TUT05 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Pay Day (`PAY_DAY`) | Normal | TUT02 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Sludge Bomb; TM/HM: Blizzard, Bubble Beam, Counter, Fissure, Horn Drill, Mega Kick, Mega Punch, Pay Day, Rage, Seismic Toss, Take Down, Thunder, Thunderbolt, Water Gun.

#### #032 — Nidoran♂

**Tipagem** — Poison  
**Linhagem** — Nidoran♂ → Nidorino → Nidoking  
**Primeira captura possível** — Route 10, nível 17, proposta V1, caminhada.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Leer (`LEER`) | Normal |
| 1 | Tackle (`TACKLE`) | Normal |
| 8 | Horn Attack (`HORN_ATTACK`) | Normal |
| 12 | Double Kick (`DOUBLE_KICK`) | Fighting |
| 17 | Poison Sting (`POISON_STING`) | Poison |
| 23 | Focus Energy (`FOCUS_ENERGY`) | Normal |
| 30 | Fury Attack (`FURY_ATTACK`) | Normal |
| 34 | Poison Jab (`POISON_JAB`) | Poison |
| 38 | Horn Drill (`HORN_DRILL`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Horn Drill (`HORN_DRILL`) | Normal | TUT05 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Poison Jab; TM/HM: Blizzard, Horn Drill, Rage, Take Down, Thunder, Thunderbolt.

#### #033 — Nidorino

**Tipagem** — Poison  
**Linhagem** — Nidoran♂ → Nidorino → Nidoking  
**Primeira captura possível** — evoluir Nidoran♂ (LEVEL, 16, NIDORINO); captura direta também em Route 23, nível 41, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Leer (`LEER`) | Normal |
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Horn Attack (`HORN_ATTACK`) | Normal |
| 12 | Double Kick (`DOUBLE_KICK`) | Fighting |
| 19 | Poison Sting (`POISON_STING`) | Poison |
| 27 | Focus Energy (`FOCUS_ENERGY`) | Normal |
| 32 | Poison Jab (`POISON_JAB`) | Poison |
| 36 | Fury Attack (`FURY_ATTACK`) | Normal |
| 46 | Horn Drill (`HORN_DRILL`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Horn Drill (`HORN_DRILL`) | Normal | TUT05 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Poison Jab; TM/HM: Blizzard, Bubble Beam, Horn Drill, Rage, Take Down, Thunder, Thunderbolt, Water Gun.

#### #034 — Nidoking

**Tipagem** — Poison / Ground  
**Linhagem** — Nidoran♂ → Nidorino → Nidoking  
**Primeira captura possível** — evoluir Nidorino (ITEM, MOON_STONE, 1, NIDOKING); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Horn Attack (`HORN_ATTACK`) | Normal |
| 1 | Poison Sting (`POISON_STING`) | Poison |
| 1 | Thrash (`THRASH`) | Normal |
| 12 | Double Kick (`DOUBLE_KICK`) | Fighting |
| 28 | Poison Jab (`POISON_JAB`) | Poison |
| 32 | Bulldoze (`BULLDOZE`) | Ground |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM16 | Pay Day (`PAY_DAY`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM55 | Bulldoze (`BULLDOZE`) | Ground |
| TM67 | Earth Power (`EARTH_POWER`) | Ground |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Horn Drill (`HORN_DRILL`) | Normal | TUT05 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Pay Day (`PAY_DAY`) | Normal | TUT02 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Bulldoze; TM/HM: Blizzard, Bubble Beam, Counter, Fissure, Horn Drill, Mega Kick, Mega Punch, Pay Day, Rage, Seismic Toss, Take Down, Thunder, Thunderbolt, Water Gun.

#### #035 — Clefairy

**Tipagem** — Fairy  
**Linhagem** — Clefairy → Clefable  
**Primeira captura possível** — Mt. Moon B2F, nível 9, caminhada; acesso à área pela campanha; método conforme tabela de origem.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Pound (`POUND`) | Normal |
| 1 | Growl (`GROWL`) | Normal |
| 9 | Encore (`ENCORE`) | Normal |
| 13 | Sing (`SING`) | Normal |
| 18 | Double Slap (`DOUBLESLAP`) | Fairy |
| 24 | Minimize (`MINIMIZE`) | Normal |
| 31 | Metronome (`METRONOME`) | Normal |
| 39 | Defense Curl (`DEFENSE_CURL`) | Normal |
| 43 | Play Rough (`PLAY_ROUGH`) | Fairy |
| 48 | Light Screen (`LIGHT_SCREEN`) | Psychic |
| 52 | Dazzling Gleam (`DAZZLING_GLEAM`) | Fairy |
| 56 | Charm (`CHARM`) | Fairy |
| 60 | Fairy Wind (`FAIRY_WIND`) | Fairy |
| 64 | Draining Kiss (`DRAINING_KISS`) | Fairy |
| 70 | Moonblast (`MOONBLAST`) | Fairy |
| 74 | Baby Doll Eyes (`BABY_DOLL_EYES`) | Fairy |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| HM05 | Flash (`FLASH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Charm (`CHARM`) | Fairy | TUT44 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Fairy Wind (`FAIRY_WIND`) | Fairy | TUT45 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Moonblast (`MOONBLAST`) | Fairy | TUT47 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Baby Doll Eyes, Charm, Dazzling Gleam, Draining Kiss, Encore, Fairy Wind, Moonblast, Play Rough; TM/HM: Blizzard, Bubble Beam, Counter, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Moonblast.

#### #036 — Clefable

**Tipagem** — Fairy  
**Linhagem** — Clefairy → Clefable  
**Primeira captura possível** — evoluir Clefairy (ITEM, MOON_STONE, 1, CLEFABLE); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Sing (`SING`) | Normal |
| 1 | Double Slap (`DOUBLESLAP`) | Fairy |
| 1 | Minimize (`MINIMIZE`) | Normal |
| 1 | Metronome (`METRONOME`) | Normal |
| 12 | Baby Doll Eyes (`BABY_DOLL_EYES`) | Fairy |
| 16 | Draining Kiss (`DRAINING_KISS`) | Fairy |
| 20 | Charm (`CHARM`) | Fairy |
| 24 | Play Rough (`PLAY_ROUGH`) | Fairy |
| 28 | Encore (`ENCORE`) | Normal |
| 32 | Fake Tears (`FAKE_TEARS`) | Dark |
| 36 | Meteor Mash (`METEOR_MASH`) | Steel |
| 40 | Dazzling Gleam (`DAZZLING_GLEAM`) | Fairy |
| 44 | Fairy Wind (`FAIRY_WIND`) | Fairy |
| 48 | Moonblast (`MOONBLAST`) | Fairy |
| 52 | Lovely Kiss (`LOVELY_KISS`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| HM05 | Flash (`FLASH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dazzling Gleam (`DAZZLING_GLEAM`) | Fairy | TUT43 |
| Draining Kiss (`DRAINING_KISS`) | Fairy | TUT46 |
| Fake Tears (`FAKE_TEARS`) | Dark | TUT41 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Moonblast (`MOONBLAST`) | Fairy | TUT47 |
| Play Rough (`PLAY_ROUGH`) | Fairy | TUT42 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Baby Doll Eyes, Charm, Dazzling Gleam, Draining Kiss, Fairy Wind, Fake Tears, Lovely Kiss, Moonblast, Play Rough; TM/HM: Blizzard, Bubble Beam, Counter, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down, Thunder, Thunderbolt, Water Gun.

#### #037 — Vulpix

**Tipagem** — Fire  
**Linhagem** — Vulpix → Ninetales  
**Primeira captura possível** — Route 7, nível 20, proposta V1, caminhada.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Ember (`EMBER`) | Fire |
| 1 | Tail Whip (`TAIL_WHIP`) | Normal |
| 16 | Quick Attack (`QUICK_ATTACK`) | Normal |
| 21 | Roar (`ROAR`) | Normal |
| 28 | Confuse Ray (`CONFUSE_RAY`) | Ghost |
| 35 | Flamethrower (`FLAMETHROWER`) | Fire |
| 42 | Fire Spin (`FIRE_SPIN`) | Fire |
| 46 | Dazzling Gleam (`DAZZLING_GLEAM`) | Fairy |
| 50 | Charm (`CHARM`) | Fairy |
| 54 | Moonblast (`MOONBLAST`) | Fairy |
| 58 | Baby Doll Eyes (`BABY_DOLL_EYES`) | Fairy |
| 62 | Fake Tears (`FAKE_TEARS`) | Dark |
| 66 | Fire Fang (`FIRE_FANG`) | Fire |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM65 | Heat Wave (`HEAT_WAVE`) | Fire |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Dig (`DIG`) | Ground | TUT16 |
| Moonblast (`MOONBLAST`) | Fairy | TUT47 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Baby Doll Eyes, Charm, Dazzling Gleam, Fake Tears, Fire Fang, Moonblast; TM/HM: Dig, Rage, Take Down; tutor: Moonblast.

#### #038 — Ninetales

**Tipagem** — Fire  
**Linhagem** — Vulpix → Ninetales  
**Primeira captura possível** — evoluir Vulpix (ITEM, FIRE_STONE, 1, NINETALES); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Ember (`EMBER`) | Fire |
| 1 | Tail Whip (`TAIL_WHIP`) | Normal |
| 1 | Quick Attack (`QUICK_ATTACK`) | Normal |
| 1 | Roar (`ROAR`) | Normal |
| 20 | Baby Doll Eyes (`BABY_DOLL_EYES`) | Fairy |
| 24 | Dazzling Gleam (`DAZZLING_GLEAM`) | Fairy |
| 28 | Will-O-Wisp (`WILL_O_WISP`) | Fire |
| 32 | Fire Fang (`FIRE_FANG`) | Fire |
| 36 | Fake Tears (`FAKE_TEARS`) | Dark |
| 40 | Charm (`CHARM`) | Fairy |
| 44 | Moonblast (`MOONBLAST`) | Fairy |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM65 | Heat Wave (`HEAT_WAVE`) | Fire |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Dig (`DIG`) | Ground | TUT16 |
| Moonblast (`MOONBLAST`) | Fairy | TUT47 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Baby Doll Eyes, Charm, Dazzling Gleam, Fake Tears, Fire Fang, Moonblast; TM/HM: Dig, Rage, Take Down; tutor: Moonblast.

#### #039 — Jigglypuff

**Tipagem** — Normal / Fairy  
**Linhagem** — Jigglypuff → Wigglytuff  
**Primeira captura possível** — Route 5, nível 3, caminhada; acesso à área pela campanha; método conforme tabela de origem.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Sing (`SING`) | Normal |
| 9 | Pound (`POUND`) | Normal |
| 14 | Disable (`DISABLE`) | Normal |
| 19 | Defense Curl (`DEFENSE_CURL`) | Normal |
| 24 | Double Slap (`DOUBLESLAP`) | Fairy |
| 29 | Rest (`REST`) | Psychic |
| 34 | Body Slam (`BODY_SLAM`) | Normal |
| 39 | Double Edge (`DOUBLE_EDGE`) | Normal |
| 47 | Encore (`ENCORE`) | Normal |
| 51 | Play Rough (`PLAY_ROUGH`) | Fairy |
| 55 | Dazzling Gleam (`DAZZLING_GLEAM`) | Fairy |
| 59 | Charm (`CHARM`) | Fairy |
| 63 | Fairy Wind (`FAIRY_WIND`) | Fairy |
| 70 | Draining Kiss (`DRAINING_KISS`) | Fairy |
| 74 | Moonblast (`MOONBLAST`) | Fairy |
| 78 | Baby Doll Eyes (`BABY_DOLL_EYES`) | Fairy |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| HM05 | Flash (`FLASH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Baby Doll Eyes (`BABY_DOLL_EYES`) | Fairy | TUT48 |
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Moonblast (`MOONBLAST`) | Fairy | TUT47 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Baby Doll Eyes, Charm, Dazzling Gleam, Draining Kiss, Encore, Fairy Wind, Moonblast, Play Rough; TM/HM: Blizzard, Bubble Beam, Counter, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Moonblast.

#### #040 — Wigglytuff

**Tipagem** — Normal / Fairy  
**Linhagem** — Jigglypuff → Wigglytuff  
**Primeira captura possível** — evoluir Jigglypuff (ITEM, MOON_STONE, 1, WIGGLYTUFF); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Sing (`SING`) | Normal |
| 1 | Disable (`DISABLE`) | Normal |
| 1 | Defense Curl (`DEFENSE_CURL`) | Normal |
| 1 | Double Slap (`DOUBLESLAP`) | Fairy |
| 16 | Baby Doll Eyes (`BABY_DOLL_EYES`) | Fairy |
| 20 | Fairy Wind (`FAIRY_WIND`) | Fairy |
| 24 | Dazzling Gleam (`DAZZLING_GLEAM`) | Fairy |
| 28 | Encore (`ENCORE`) | Normal |
| 32 | Facade (`FACADE`) | Normal |
| 36 | Play Rough (`PLAY_ROUGH`) | Fairy |
| 40 | Charm (`CHARM`) | Fairy |
| 44 | Draining Kiss (`DRAINING_KISS`) | Fairy |
| 48 | Moonblast (`MOONBLAST`) | Fairy |
| 52 | Lovely Kiss (`LOVELY_KISS`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| HM05 | Flash (`FLASH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Moonblast (`MOONBLAST`) | Fairy | TUT47 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Baby Doll Eyes, Charm, Dazzling Gleam, Draining Kiss, Encore, Facade, Fairy Wind, Lovely Kiss, Moonblast, Play Rough; TM/HM: Blizzard, Bubble Beam, Counter, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Moonblast.

#### #041 — Zubat

**Tipagem** — Poison / Flying  
**Linhagem** — Zubat → Golbat  
**Primeira captura possível** — Mt. Moon 1F, nível 6, caminhada; acesso à área pela campanha; método conforme tabela de origem.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Leech Life (`LEECH_LIFE`) | Bug |
| 10 | Supersonic (`SUPERSONIC`) | Normal |
| 15 | Bite (`BITE`) | Dark |
| 21 | Confuse Ray (`CONFUSE_RAY`) | Ghost |
| 28 | Wing Attack (`WING_ATTACK`) | Flying |
| 32 | Crush Claw (`CRUSH_CLAW`) | Normal |
| 36 | Haze (`HAZE`) | Ice |
| 40 | Air Cutter (`AIR_CUTTER`) | Flying |
| 44 | Gust (`GUST`) | Normal |
| 48 | Shadow Sneak (`SHADOW_SNEAK`) | Ghost |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM02 | Razor Wind (`RAZOR_WIND`) | Normal |
| TM04 | Whirlwind (`WHIRLWIND`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Razor Wind (`RAZOR_WIND`) | Normal | TUT03 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Shadow Sneak, Air Cutter, Crush Claw, Gust; TM/HM: Rage, Razor Wind, Take Down.

#### #042 — Golbat

**Tipagem** — Poison / Flying  
**Linhagem** — Zubat → Golbat  
**Primeira captura possível** — evoluir Zubat (LEVEL, 22, GOLBAT); captura direta também em Seafoam Islands 1F, nível 27, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Leech Life (`LEECH_LIFE`) | Bug |
| 1 | Screech (`SCREECH`) | Normal |
| 1 | Bite (`BITE`) | Dark |
| 10 | Supersonic (`SUPERSONIC`) | Normal |
| 21 | Confuse Ray (`CONFUSE_RAY`) | Ghost |
| 28 | Crush Claw (`CRUSH_CLAW`) | Normal |
| 32 | Wing Attack (`WING_ATTACK`) | Flying |
| 36 | Air Cutter (`AIR_CUTTER`) | Flying |
| 43 | Haze (`HAZE`) | Ice |
| 47 | Shadow Sneak (`SHADOW_SNEAK`) | Ghost |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM02 | Razor Wind (`RAZOR_WIND`) | Normal |
| TM04 | Whirlwind (`WHIRLWIND`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Razor Wind (`RAZOR_WIND`) | Normal | TUT03 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Shadow Sneak, Air Cutter, Crush Claw; TM/HM: Rage, Razor Wind, Take Down.

#### #043 — Oddish

**Tipagem** — Grass / Poison  
**Linhagem** — Oddish → Gloom → Vileplume  
**Primeira captura possível** — Route 12, nível 25, caminhada; Poké Flute para passar Snorlax, ou acesso alternativo por Surf.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Absorb (`ABSORB`) | Grass |
| 15 | Poisonpowder (`POISONPOWDER`) | Poison |
| 17 | Stun Spore (`STUN_SPORE`) | Grass |
| 19 | Sleep Powder (`SLEEP_POWDER`) | Grass |
| 28 | Leaf Blade (`LEAF_BLADE`) | Grass |
| 33 | Petal Dance (`PETAL_DANCE`) | Grass |
| 37 | Leech Seed (`LEECH_SEED`) | Grass |
| 41 | Poison Jab (`POISON_JAB`) | Poison |
| 46 | Solar Beam (`SOLARBEAM`) | Grass |
| 50 | Acid (`ACID`) | Poison |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Leaf Blade, Leech Seed, Poison Jab; TM/HM: Rage, Take Down.

**Níveis alterados** — Acid de 24 para 50.

#### #044 — Gloom

**Tipagem** — Grass / Poison  
**Linhagem** — Oddish → Gloom → Vileplume  
**Primeira captura possível** — evoluir Oddish (LEVEL, 21, GLOOM); captura direta também em Route 12, nível 29, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Absorb (`ABSORB`) | Grass |
| 1 | Poisonpowder (`POISONPOWDER`) | Poison |
| 1 | Stun Spore (`STUN_SPORE`) | Grass |
| 19 | Sleep Powder (`SLEEP_POWDER`) | Grass |
| 28 | Acid (`ACID`) | Poison |
| 32 | Poison Jab (`POISON_JAB`) | Poison |
| 38 | Petal Dance (`PETAL_DANCE`) | Grass |
| 42 | Leaf Blade (`LEAF_BLADE`) | Grass |
| 52 | Solar Beam (`SOLARBEAM`) | Grass |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Leaf Blade, Poison Jab; TM/HM: Rage, Take Down.

#### #045 — Vileplume

**Tipagem** — Grass / Poison  
**Linhagem** — Oddish → Gloom → Vileplume  
**Primeira captura possível** — evoluir Gloom (ITEM, LEAF_STONE, 1, VILEPLUME); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Stun Spore (`STUN_SPORE`) | Grass |
| 1 | Sleep Powder (`SLEEP_POWDER`) | Grass |
| 1 | Acid (`ACID`) | Poison |
| 1 | Petal Dance (`PETAL_DANCE`) | Grass |
| 15 | Poisonpowder (`POISONPOWDER`) | Poison |
| 28 | Leaf Blade (`LEAF_BLADE`) | Grass |
| 32 | Poison Jab (`POISON_JAB`) | Poison |
| 38 | Razor Leaf (`RAZOR_LEAF`) | Grass |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Leaf Blade, Poison Jab, Razor Leaf; TM/HM: Rage, Take Down.

#### #046 — Paras

**Tipagem** — Bug / Grass  
**Linhagem** — Paras → Parasect  
**Primeira captura possível** — Mt. Moon B1F, nível 9, caminhada; acesso à área pela campanha; método conforme tabela de origem.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Scratch (`SCRATCH`) | Normal |
| 9 | Bug Buzz (`BUG_BUZZ`) | Bug |
| 13 | Stun Spore (`STUN_SPORE`) | Grass |
| 20 | Leech Life (`LEECH_LIFE`) | Bug |
| 27 | Spore (`SPORE`) | Grass |
| 34 | Slash (`SLASH`) | Normal |
| 41 | Growth (`GROWTH`) | Normal |
| 45 | Bug Bite (`BUG_BITE`) | Bug |
| 49 | Cotton Spore (`COTTON_SPORE`) | Grass |
| 53 | Twineedle (`TWINEEDLE`) | Bug |
| 57 | String Shot (`STRING_SHOT`) | Bug |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM61 | X Scissor (`X_SCISSOR`) | Bug |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Dig (`DIG`) | Ground | TUT16 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Bug Bite, Bug Buzz, Cotton Spore, String Shot, Twineedle; TM/HM: Dig, Rage, Take Down.

#### #047 — Parasect

**Tipagem** — Bug / Grass  
**Linhagem** — Paras → Parasect  
**Primeira captura possível** — evoluir Paras (LEVEL, 24, PARASECT); captura direta também em Safari Zone Center, nível 27, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Scratch (`SCRATCH`) | Normal |
| 1 | Stun Spore (`STUN_SPORE`) | Grass |
| 1 | Leech Life (`LEECH_LIFE`) | Bug |
| 26 | Bug Bite (`BUG_BITE`) | Bug |
| 30 | Spore (`SPORE`) | Grass |
| 34 | Bug Buzz (`BUG_BUZZ`) | Bug |
| 39 | Slash (`SLASH`) | Normal |
| 44 | Quiver Dance (`QUIVER_DANCE`) | Bug |
| 48 | Growth (`GROWTH`) | Normal |
| 52 | Cotton Spore (`COTTON_SPORE`) | Grass |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM61 | X Scissor (`X_SCISSOR`) | Bug |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Bug Bite (`BUG_BITE`) | Bug | TUT20 |
| Dig (`DIG`) | Ground | TUT16 |
| Quiver Dance (`QUIVER_DANCE`) | Bug | TUT19 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Bug Bite, Bug Buzz, Cotton Spore, Quiver Dance; TM/HM: Dig, Rage, Take Down; tutor: Quiver Dance.

#### #048 — Venonat

**Tipagem** — Bug / Poison  
**Linhagem** — Venonat → Venomoth  
**Primeira captura possível** — Route 14, nível 24, caminhada; acesso à área pela campanha; método conforme tabela de origem.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Disable (`DISABLE`) | Normal |
| 11 | Supersonic (`SUPERSONIC`) | Normal |
| 19 | Confusion (`CONFUSION`) | Psychic |
| 22 | Poisonpowder (`POISONPOWDER`) | Poison |
| 27 | Leech Life (`LEECH_LIFE`) | Bug |
| 30 | Stun Spore (`STUN_SPORE`) | Grass |
| 35 | Psybeam (`PSYBEAM`) | Psychic |
| 38 | Sleep Powder (`SLEEP_POWDER`) | Grass |
| 43 | Psychic (`PSYCHIC_M`) | Psychic |
| 47 | Bug Buzz (`BUG_BUZZ`) | Bug |
| 51 | Poison Jab (`POISON_JAB`) | Poison |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM05 | Flash (`FLASH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM61 | X Scissor (`X_SCISSOR`) | Bug |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Bug Buzz, Poison Jab; TM/HM: Rage, Take Down.

#### #049 — Venomoth

**Tipagem** — Bug / Poison  
**Linhagem** — Venonat → Venomoth  
**Primeira captura possível** — evoluir Venonat (LEVEL, 31, VENOMOTH); captura direta também em Route 14, nível 30, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Disable (`DISABLE`) | Normal |
| 1 | Supersonic (`SUPERSONIC`) | Normal |
| 1 | Confusion (`CONFUSION`) | Psychic |
| 22 | Poisonpowder (`POISONPOWDER`) | Poison |
| 27 | Leech Life (`LEECH_LIFE`) | Bug |
| 28 | Bug Buzz (`BUG_BUZZ`) | Bug |
| 30 | Stun Spore (`STUN_SPORE`) | Grass |
| 34 | Poison Jab (`POISON_JAB`) | Poison |
| 38 | Psybeam (`PSYBEAM`) | Psychic |
| 43 | Sleep Powder (`SLEEP_POWDER`) | Grass |
| 50 | Psychic (`PSYCHIC_M`) | Psychic |
| 54 | Quiver Dance (`QUIVER_DANCE`) | Bug |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM05 | Flash (`FLASH`) | Normal |
| TM02 | Razor Wind (`RAZOR_WIND`) | Normal |
| TM04 | Whirlwind (`WHIRLWIND`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM61 | X Scissor (`X_SCISSOR`) | Bug |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Quiver Dance (`QUIVER_DANCE`) | Bug | TUT19 |
| Rage (`RAGE`) | Normal | TUT17 |
| Razor Wind (`RAZOR_WIND`) | Normal | TUT03 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Poison Jab, Quiver Dance; TM/HM: Rage, Razor Wind, Take Down; tutor: Quiver Dance.

#### #050 — Diglett

**Tipagem** — Ground  
**Linhagem** — Diglett → Dugtrio  
**Primeira captura possível** — Diglett's Cave, nível 15, caminhada; acesso à área conforme progresso; verificar HMs locais.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Scratch (`SCRATCH`) | Normal |
| 15 | Growl (`GROWL`) | Normal |
| 19 | Dig (`DIG`) | Ground |
| 24 | Sand Attack (`SAND_ATTACK`) | Normal |
| 31 | Slash (`SLASH`) | Normal |
| 35 | Mud Sport (`MUD_SPORT`) | Ground |
| 40 | Earthquake (`EARTHQUAKE`) | Ground |
| 44 | Earth Power (`EARTH_POWER`) | Ground |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM55 | Bulldoze (`BULLDOZE`) | Ground |
| TM67 | Earth Power (`EARTH_POWER`) | Ground |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Earth Power, Mud Sport; TM/HM: Dig, Fissure, Rage, Take Down.

#### #051 — Dugtrio

**Tipagem** — Ground  
**Linhagem** — Diglett → Dugtrio  
**Primeira captura possível** — evoluir Diglett (LEVEL, 26, DUGTRIO); captura direta também em Diglett's Cave, nível 29, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Scratch (`SCRATCH`) | Normal |
| 1 | Growl (`GROWL`) | Normal |
| 1 | Dig (`DIG`) | Ground |
| 24 | Sand Attack (`SAND_ATTACK`) | Normal |
| 31 | Earth Power (`EARTH_POWER`) | Ground |
| 35 | Slash (`SLASH`) | Normal |
| 39 | Mud Sport (`MUD_SPORT`) | Ground |
| 47 | Earthquake (`EARTHQUAKE`) | Ground |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM55 | Bulldoze (`BULLDOZE`) | Ground |
| TM67 | Earth Power (`EARTH_POWER`) | Ground |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Earth Power, Mud Sport; TM/HM: Dig, Fissure, Rage, Take Down.

**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.
#### #052 — Meowth

**Tipagem** — Normal  
**Linhagem** — Meowth → Persian  
**Primeira captura possível** — Route 5, nível 14, proposta V1, caminhada.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Scratch (`SCRATCH`) | Normal |
| 1 | Growl (`GROWL`) | Normal |
| 12 | Bite (`BITE`) | Dark |
| 17 | Pay Day (`PAY_DAY`) | Normal |
| 24 | Screech (`SCREECH`) | Normal |
| 28 | Shadow Claw (`SHADOW_CLAW`) | Ghost |
| 33 | Fury Swipes (`FURY_SWIPES`) | Normal |
| 37 | Spite (`SPITE`) | Ghost |
| 44 | Slash (`SLASH`) | Normal |
| 48 | Shadow Sneak (`SHADOW_SNEAK`) | Ghost |
| 52 | Crunch (`CRUNCH`) | Dark |
| 56 | Dark Pulse (`DARK_PULSE`) | Dark |
| 60 | Nasty Plot (`NASTY_PLOT`) | Dark |
| 64 | Feint Attack (`FEINT_ATTACK`) | Dark |
| 86 | Hyper Fang (`HYPER_FANG`) | Normal |
| 90 | Super Fang (`SUPER_FANG`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM16 | Pay Day (`PAY_DAY`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM60 | Shadow Claw (`SHADOW_CLAW`) | Ghost |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Nasty Plot (`NASTY_PLOT`) | Dark | TUT37 |
| Pay Day (`PAY_DAY`) | Normal | TUT02 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Crunch, Dark Pulse, Feint Attack, Hyper Fang, Nasty Plot, Shadow Claw, Shadow Sneak, Spite, Super Fang; TM/HM: Bubble Beam, Pay Day, Rage, Shadow Claw, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.

#### #053 — Persian

**Tipagem** — Normal  
**Linhagem** — Meowth → Persian  
**Primeira captura possível** — evoluir Meowth (LEVEL, 28, PERSIAN); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Scratch (`SCRATCH`) | Normal |
| 1 | Growl (`GROWL`) | Normal |
| 1 | Bite (`BITE`) | Dark |
| 1 | Screech (`SCREECH`) | Normal |
| 17 | Pay Day (`PAY_DAY`) | Normal |
| 37 | Fury Swipes (`FURY_SWIPES`) | Normal |
| 41 | Crush Claw (`CRUSH_CLAW`) | Normal |
| 51 | Slash (`SLASH`) | Normal |
| 55 | Shadow Sneak (`SHADOW_SNEAK`) | Ghost |
| 59 | Crunch (`CRUNCH`) | Dark |
| 63 | Nasty Plot (`NASTY_PLOT`) | Dark |
| 67 | Feint Attack (`FEINT_ATTACK`) | Dark |
| 71 | Night Slash (`NIGHT_SLASH`) | Dark |
| 75 | Sucker Punch (`SUCKER_PUNCH`) | Dark |
| 79 | Fake Tears (`FAKE_TEARS`) | Dark |
| 83 | Charm (`CHARM`) | Fairy |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM16 | Pay Day (`PAY_DAY`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM60 | Shadow Claw (`SHADOW_CLAW`) | Ghost |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Crunch (`CRUNCH`) | Dark | TUT35 |
| Feint Attack (`FEINT_ATTACK`) | Dark | TUT38 |
| Nasty Plot (`NASTY_PLOT`) | Dark | TUT37 |
| Night Slash (`NIGHT_SLASH`) | Dark | TUT39 |
| Pay Day (`PAY_DAY`) | Normal | TUT02 |
| Rage (`RAGE`) | Normal | TUT17 |
| Sucker Punch (`SUCKER_PUNCH`) | Dark | TUT40 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Charm, Crunch, Crush Claw, Fake Tears, Feint Attack, Nasty Plot, Night Slash, Shadow Sneak, Sucker Punch; TM/HM: Bubble Beam, Pay Day, Rage, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Nasty Plot.

#### #054 — Psyduck

**Tipagem** — Water  
**Linhagem** — Psyduck → Golduck  
**Primeira captura possível** — Route 6, nível 15, Surf; acesso à área pela campanha; método conforme tabela de origem.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Scratch (`SCRATCH`) | Normal |
| 18 | Aqua Tail (`AQUA_TAIL`) | Water |
| 24 | Ice Punch (`ICE_PUNCH`) | Ice |
| 28 | Tail Whip (`TAIL_WHIP`) | Normal |
| 31 | Disable (`DISABLE`) | Normal |
| 36 | Confusion (`CONFUSION`) | Psychic |
| 43 | Fury Swipes (`FURY_SWIPES`) | Normal |
| 47 | Rain Dance (`RAIN_DANCE`) | Water |
| 52 | Hydro Pump (`HYDRO_PUMP`) | Water |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM16 | Pay Day (`PAY_DAY`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Pay Day (`PAY_DAY`) | Normal | TUT02 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Aqua Tail, Ice Punch, Rain Dance; TM/HM: Blizzard, Bubble Beam, Counter, Dig, Mega Kick, Mega Punch, Pay Day, Rage, Seismic Toss, Take Down, Water Gun.

#### #055 — Golduck

**Tipagem** — Water  
**Linhagem** — Psyduck → Golduck  
**Primeira captura possível** — evoluir Psyduck (LEVEL, 33, GOLDUCK); captura direta também em Route 6, nível 15, Surf; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Scratch (`SCRATCH`) | Normal |
| 1 | Tail Whip (`TAIL_WHIP`) | Normal |
| 1 | Disable (`DISABLE`) | Normal |
| 28 | Feather Dance (`FEATHER_DANCE`) | Flying |
| 36 | Rain Dance (`RAIN_DANCE`) | Water |
| 39 | Confusion (`CONFUSION`) | Psychic |
| 43 | Aqua Tail (`AQUA_TAIL`) | Water |
| 48 | Fury Swipes (`FURY_SWIPES`) | Normal |
| 59 | Hydro Pump (`HYDRO_PUMP`) | Water |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM16 | Pay Day (`PAY_DAY`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Pay Day (`PAY_DAY`) | Normal | TUT02 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Aqua Tail; TM/HM: Blizzard, Bubble Beam, Counter, Dig, Mega Kick, Mega Punch, Pay Day, Rage, Seismic Toss, Take Down, Water Gun.

#### #056 — Mankey

**Tipagem** — Fighting  
**Linhagem** — Mankey → Primeape  
**Primeira captura possível** — Route 22, nível 3, caminhada; acesso à área pela campanha; método conforme tabela de origem.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Scratch (`SCRATCH`) | Normal |
| 1 | Leer (`LEER`) | Normal |
| 9 | Low Kick (`LOW_KICK`) | Fighting |
| 15 | Karate Chop (`KARATE_CHOP`) | Normal |
| 21 | Fury Swipes (`FURY_SWIPES`) | Normal |
| 27 | Focus Energy (`FOCUS_ENERGY`) | Normal |
| 33 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| 39 | Thrash (`THRASH`) | Normal |
| 45 | Screech (`SCREECH`) | Normal |
| 49 | Brick Break (`BRICK_BREAK`) | Fighting |
| 53 | Mach Punch (`MACH_PUNCH`) | Fighting |
| 57 | Bulk Up (`BULK_UP`) | Fighting |
| 61 | Sucker Punch (`SUCKER_PUNCH`) | Dark |
| 65 | Jump Kick (`JUMP_KICK`) | Fighting |
| 69 | Rolling Kick (`ROLLING_KICK`) | Fighting |
| 75 | Hi Jump Kick (`HI_JUMP_KICK`) | Fighting |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM16 | Pay Day (`PAY_DAY`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM53 | Brick Break (`BRICK_BREAK`) | Fighting |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Pay Day (`PAY_DAY`) | Normal | TUT02 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Brick Break, Bulk Up, Hi Jump Kick, Jump Kick, Mach Punch, Rolling Kick, Sucker Punch; TM/HM: Counter, Dig, Mega Kick, Mega Punch, Pay Day, Rage, Seismic Toss, Take Down, Thunder, Thunderbolt.

#### #057 — Primeape

**Tipagem** — Fighting  
**Linhagem** — Mankey → Primeape  
**Primeira captura possível** — evoluir Mankey (LEVEL, 28, PRIMEAPE); captura direta também em Route 23, nível 41, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Scratch (`SCRATCH`) | Normal |
| 1 | Leer (`LEER`) | Normal |
| 1 | Low Kick (`LOW_KICK`) | Fighting |
| 1 | Karate Chop (`KARATE_CHOP`) | Normal |
| 21 | Fury Swipes (`FURY_SWIPES`) | Normal |
| 27 | Focus Energy (`FOCUS_ENERGY`) | Normal |
| 28 | Rage (`RAGE`) | Normal |
| 32 | Brick Break (`BRICK_BREAK`) | Fighting |
| 37 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| 41 | Mach Punch (`MACH_PUNCH`) | Fighting |
| 45 | Screech (`SCREECH`) | Normal |
| 46 | Thrash (`THRASH`) | Normal |
| 50 | Bulk Up (`BULK_UP`) | Fighting |
| 54 | Sucker Punch (`SUCKER_PUNCH`) | Dark |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM16 | Pay Day (`PAY_DAY`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM53 | Brick Break (`BRICK_BREAK`) | Fighting |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Pay Day (`PAY_DAY`) | Normal | TUT02 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Brick Break, Bulk Up, Mach Punch, Sucker Punch; TM/HM: Counter, Dig, Mega Kick, Mega Punch, Pay Day, Rage, Seismic Toss, Take Down, Thunder, Thunderbolt.

#### #058 — Growlithe

**Tipagem** — Fire  
**Linhagem** — Growlithe → Arcanine  
**Primeira captura possível** — Pokémon Mansion 1F, nível 26, caminhada; acesso à área pela campanha; método conforme tabela de origem.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Bite (`BITE`) | Dark |
| 1 | Roar (`ROAR`) | Normal |
| 18 | Ember (`EMBER`) | Fire |
| 23 | Leer (`LEER`) | Normal |
| 30 | Take Down (`TAKE_DOWN`) | Normal |
| 34 | Will-O-Wisp (`WILL_O_WISP`) | Fire |
| 39 | Agility (`AGILITY`) | Psychic |
| 43 | Fire Fang (`FIRE_FANG`) | Fire |
| 50 | Flamethrower (`FLAMETHROWER`) | Fire |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM23 | Dragon Rage (`DRAGON_RAGE`) | Dragon |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM65 | Heat Wave (`HEAT_WAVE`) | Fire |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Dig (`DIG`) | Ground | TUT16 |
| Dragon Rage (`DRAGON_RAGE`) | Dragon | TUT12 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Fire Fang, Will-O-Wisp; TM/HM: Dig, Dragon Rage, Rage, Take Down.

#### #059 — Arcanine

**Tipagem** — Fire  
**Linhagem** — Growlithe → Arcanine  
**Primeira captura possível** — evoluir Growlithe (ITEM, FIRE_STONE, 1, ARCANINE); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Roar (`ROAR`) | Normal |
| 1 | Ember (`EMBER`) | Fire |
| 1 | Leer (`LEER`) | Normal |
| 1 | Take Down (`TAKE_DOWN`) | Normal |
| 28 | Fire Fang (`FIRE_FANG`) | Fire |
| 32 | Will-O-Wisp (`WILL_O_WISP`) | Fire |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM23 | Dragon Rage (`DRAGON_RAGE`) | Dragon |
| TM28 | Dig (`DIG`) | Ground |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM65 | Heat Wave (`HEAT_WAVE`) | Fire |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Dig (`DIG`) | Ground | TUT16 |
| Dragon Rage (`DRAGON_RAGE`) | Dragon | TUT12 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Will-O-Wisp; TM/HM: Dig, Dragon Rage, Rage, Take Down.

#### #060 — Poliwag

**Tipagem** — Water  
**Linhagem** — Poliwag → Poliwhirl → Poliwrath  
**Primeira captura possível** — Pallet Town, nível 10, Good Rod; obter a vara correspondente.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Bubble (`BUBBLE`) | Water |
| 12 | Brick Break (`BRICK_BREAK`) | Fighting |
| 16 | Hypnosis (`HYPNOSIS`) | Psychic |
| 19 | Water Gun (`WATER_GUN`) | Water |
| 25 | Double Slap (`DOUBLESLAP`) | Fairy |
| 31 | Body Slam (`BODY_SLAM`) | Normal |
| 38 | Amnesia (`AMNESIA`) | Psychic |
| 45 | Hydro Pump (`HYDRO_PUMP`) | Water |
| 49 | Rolling Kick (`ROLLING_KICK`) | Fighting |
| 53 | Mach Punch (`MACH_PUNCH`) | Fighting |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM20 | Rage (`RAGE`) | Normal |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM53 | Brick Break (`BRICK_BREAK`) | Fighting |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Brick Break, Mach Punch, Rolling Kick; TM/HM: Blizzard, Brick Break, Bubble Beam, Rage, Take Down, Water Gun.

#### #061 — Poliwhirl

**Tipagem** — Water  
**Linhagem** — Poliwag → Poliwhirl → Poliwrath  
**Primeira captura possível** — evoluir Poliwag (LEVEL, 25, POLIWHIRL); captura direta também em Route 22, nível 15, Super Rod; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Bubble (`BUBBLE`) | Water |
| 1 | Hypnosis (`HYPNOSIS`) | Psychic |
| 1 | Water Gun (`WATER_GUN`) | Water |
| 26 | Double Slap (`DOUBLESLAP`) | Fairy |
| 33 | Body Slam (`BODY_SLAM`) | Normal |
| 37 | Brick Break (`BRICK_BREAK`) | Fighting |
| 41 | Amnesia (`AMNESIA`) | Psychic |
| 45 | Mach Punch (`MACH_PUNCH`) | Fighting |
| 49 | Hydro Pump (`HYDRO_PUMP`) | Water |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM53 | Brick Break (`BRICK_BREAK`) | Fighting |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Brick Break, Mach Punch; TM/HM: Blizzard, Brick Break, Bubble Beam, Counter, Fissure, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down, Water Gun.

#### #062 — Poliwrath

**Tipagem** — Water / Fighting  
**Linhagem** — Poliwag → Poliwhirl → Poliwrath  
**Primeira captura possível** — evoluir Poliwhirl (ITEM, WATER_STONE, 1, POLIWRATH); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Hypnosis (`HYPNOSIS`) | Psychic |
| 1 | Water Gun (`WATER_GUN`) | Water |
| 1 | Double Slap (`DOUBLESLAP`) | Fairy |
| 1 | Body Slam (`BODY_SLAM`) | Normal |
| 28 | Mach Punch (`MACH_PUNCH`) | Fighting |
| 32 | Brick Break (`BRICK_BREAK`) | Fighting |
| 38 | Jump Kick (`JUMP_KICK`) | Fighting |
| 42 | Hi Jump Kick (`HI_JUMP_KICK`) | Fighting |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM53 | Brick Break (`BRICK_BREAK`) | Fighting |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Brick Break, Hi Jump Kick, Jump Kick, Mach Punch; TM/HM: Blizzard, Bubble Beam, Counter, Fissure, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down, Water Gun.

#### #063 — Abra

**Tipagem** — Psychic  
**Linhagem** — Abra → Kadabra → Alakazam  
**Primeira captura possível** — Route 5, nível 7, caminhada; acesso à área pela campanha; método conforme tabela de origem.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Teleport (`TELEPORT`) | Psychic |
| 14 | Dark Pulse (`DARK_PULSE`) | Dark |
| 18 | Encore (`ENCORE`) | Normal |
| 22 | Feint Attack (`FEINT_ATTACK`) | Dark |
| 26 | Night Shade (`NIGHT_SHADE`) | Ghost |
| 30 | Nasty Plot (`NASTY_PLOT`) | Dark |
| 34 | Shadow Ball (`SHADOW_BALL`) | Ghost |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM05 | Flash (`FLASH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Nasty Plot (`NASTY_PLOT`) | Dark | TUT37 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Dark Pulse, Encore, Feint Attack, Nasty Plot, Night Shade, Shadow Ball; TM/HM: Counter, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down; tutor: Nasty Plot.

#### #064 — Kadabra

**Tipagem** — Psychic  
**Linhagem** — Abra → Kadabra → Alakazam  
**Primeira captura possível** — evoluir Abra (LEVEL, 16, KADABRA); captura direta também em Route 8, nível 20, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Teleport (`TELEPORT`) | Psychic |
| 1 | Kinesis (`KINESIS`) | Psychic |
| 16 | Confusion (`CONFUSION`) | Psychic |
| 20 | Disable (`DISABLE`) | Normal |
| 27 | Psybeam (`PSYBEAM`) | Psychic |
| 31 | Recover (`RECOVER`) | Normal |
| 38 | Psychic (`PSYCHIC_M`) | Psychic |
| 42 | Reflect (`REFLECT`) | Psychic |
| 46 | Feint Attack (`FEINT_ATTACK`) | Dark |
| 50 | Encore (`ENCORE`) | Normal |
| 54 | Dark Pulse (`DARK_PULSE`) | Dark |
| 58 | Nasty Plot (`NASTY_PLOT`) | Dark |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM05 | Flash (`FLASH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM28 | Dig (`DIG`) | Ground |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Nasty Plot (`NASTY_PLOT`) | Dark | TUT37 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Dark Pulse, Encore, Feint Attack, Nasty Plot; TM/HM: Counter, Dig, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down; tutor: Nasty Plot.

#### #065 — Alakazam

**Tipagem** — Psychic  
**Linhagem** — Abra → Kadabra → Alakazam  
**Primeira captura possível** — evoluir Kadabra (TRADE, 1, ALAKAZAM); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Teleport (`TELEPORT`) | Psychic |
| 1 | Kinesis (`KINESIS`) | Psychic |
| 16 | Confusion (`CONFUSION`) | Psychic |
| 20 | Disable (`DISABLE`) | Normal |
| 27 | Psybeam (`PSYBEAM`) | Psychic |
| 31 | Recover (`RECOVER`) | Normal |
| 38 | Psychic (`PSYCHIC_M`) | Psychic |
| 42 | Reflect (`REFLECT`) | Psychic |
| 46 | Feint Attack (`FEINT_ATTACK`) | Dark |
| 50 | Encore (`ENCORE`) | Normal |
| 54 | Dark Pulse (`DARK_PULSE`) | Dark |
| 58 | Nasty Plot (`NASTY_PLOT`) | Dark |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM05 | Flash (`FLASH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM28 | Dig (`DIG`) | Ground |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Calm Mind (`CALM_MIND`) | Psychic | TUT26 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dark Pulse (`DARK_PULSE`) | Dark | TUT36 |
| Dig (`DIG`) | Ground | TUT16 |
| Extrasensory (`EXTRASENSORY`) | Psychic | TUT24 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Nasty Plot (`NASTY_PLOT`) | Dark | TUT37 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Zen Headbutt (`ZEN_HEADBUTT`) | Psychic | TUT25 |

**Acréscimos propostos** — nível: Dark Pulse, Encore, Feint Attack, Nasty Plot; TM/HM: Counter, Dig, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down.

#### #066 — Machop

**Tipagem** — Fighting  
**Linhagem** — Machop → Machoke → Machamp  
**Primeira captura possível** — Route 10, nível 16, caminhada; Cut para a passagem a leste de Cerulean; Flash é opcional no túnel.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Karate Chop (`KARATE_CHOP`) | Normal |
| 16 | Brick Break (`BRICK_BREAK`) | Fighting |
| 20 | Low Kick (`LOW_KICK`) | Fighting |
| 25 | Leer (`LEER`) | Normal |
| 32 | Focus Energy (`FOCUS_ENERGY`) | Normal |
| 39 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| 46 | Submission (`SUBMISSION`) | Fighting |
| 50 | Comet Punch (`COMET_PUNCH`) | Normal |
| 54 | Dizzy Punch (`DIZZY_PUNCH`) | Normal |
| 58 | Bulk Up (`BULK_UP`) | Fighting |
| 62 | Mach Punch (`MACH_PUNCH`) | Fighting |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM53 | Brick Break (`BRICK_BREAK`) | Fighting |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Brick Break, Bulk Up, Comet Punch, Dizzy Punch, Mach Punch; TM/HM: Counter, Dig, Fissure, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down.

#### #067 — Machoke

**Tipagem** — Fighting  
**Linhagem** — Machop → Machoke → Machamp  
**Primeira captura possível** — evoluir Machop (LEVEL, 28, MACHOKE); captura direta também em Victory Road 2F, nível 39, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Karate Chop (`KARATE_CHOP`) | Normal |
| 1 | Low Kick (`LOW_KICK`) | Fighting |
| 1 | Leer (`LEER`) | Normal |
| 28 | Bulk Up (`BULK_UP`) | Fighting |
| 32 | Brick Break (`BRICK_BREAK`) | Fighting |
| 36 | Focus Energy (`FOCUS_ENERGY`) | Normal |
| 40 | Mach Punch (`MACH_PUNCH`) | Fighting |
| 44 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| 52 | Submission (`SUBMISSION`) | Fighting |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM53 | Brick Break (`BRICK_BREAK`) | Fighting |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Brick Break, Bulk Up, Mach Punch; TM/HM: Counter, Dig, Fissure, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down.

#### #068 — Machamp

**Tipagem** — Fighting  
**Linhagem** — Machop → Machoke → Machamp  
**Primeira captura possível** — evoluir Machoke (TRADE, 1, MACHAMP); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Karate Chop (`KARATE_CHOP`) | Normal |
| 1 | Low Kick (`LOW_KICK`) | Fighting |
| 1 | Leer (`LEER`) | Normal |
| 28 | Bulk Up (`BULK_UP`) | Fighting |
| 32 | Brick Break (`BRICK_BREAK`) | Fighting |
| 36 | Focus Energy (`FOCUS_ENERGY`) | Normal |
| 40 | Mach Punch (`MACH_PUNCH`) | Fighting |
| 44 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| 52 | Submission (`SUBMISSION`) | Fighting |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM53 | Brick Break (`BRICK_BREAK`) | Fighting |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Brick Break, Mach Punch; TM/HM: Counter, Dig, Fissure, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down.

#### #069 — Bellsprout

**Tipagem** — Grass / Poison  
**Linhagem** — Bellsprout → Weepinbell → Victreebel  
**Primeira captura possível** — Route 12, nível 25, caminhada; Poké Flute para passar Snorlax, ou acesso alternativo por Surf.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Vine Whip (`VINE_WHIP`) | Grass |
| 1 | Growth (`GROWTH`) | Normal |
| 13 | Wrap (`WRAP`) | Normal |
| 15 | Poisonpowder (`POISONPOWDER`) | Poison |
| 18 | Sleep Powder (`SLEEP_POWDER`) | Grass |
| 26 | Acid (`ACID`) | Poison |
| 33 | Razor Leaf (`RAZOR_LEAF`) | Grass |
| 37 | Energy Ball (`ENERGY_BALL`) | Grass |
| 42 | Slam (`SLAM`) | Normal |
| 46 | Cotton Spore (`COTTON_SPORE`) | Grass |
| 50 | Poison Jab (`POISON_JAB`) | Poison |
| 54 | Stun Spore (`STUN_SPORE`) | Grass |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Cotton Spore, Energy Ball, Poison Jab; TM/HM: Rage, Take Down.

**Níveis alterados** — Stun Spore de 21 para 54.

#### #070 — Weepinbell

**Tipagem** — Grass / Poison  
**Linhagem** — Bellsprout → Weepinbell → Victreebel  
**Primeira captura possível** — evoluir Bellsprout (LEVEL, 21, WEEPINBELL); captura direta também em Route 12, nível 29, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Vine Whip (`VINE_WHIP`) | Grass |
| 1 | Growth (`GROWTH`) | Normal |
| 1 | Wrap (`WRAP`) | Normal |
| 15 | Poisonpowder (`POISONPOWDER`) | Poison |
| 18 | Sleep Powder (`SLEEP_POWDER`) | Grass |
| 23 | Stun Spore (`STUN_SPORE`) | Grass |
| 29 | Acid (`ACID`) | Poison |
| 33 | Poison Jab (`POISON_JAB`) | Poison |
| 38 | Razor Leaf (`RAZOR_LEAF`) | Grass |
| 42 | Energy Ball (`ENERGY_BALL`) | Grass |
| 49 | Slam (`SLAM`) | Normal |
| 53 | Cotton Spore (`COTTON_SPORE`) | Grass |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Cotton Spore, Energy Ball, Poison Jab; TM/HM: Rage, Take Down.

#### #071 — Victreebel

**Tipagem** — Grass / Poison  
**Linhagem** — Bellsprout → Weepinbell → Victreebel  
**Primeira captura possível** — evoluir Weepinbell (ITEM, LEAF_STONE, 1, VICTREEBEL); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Sleep Powder (`SLEEP_POWDER`) | Grass |
| 1 | Stun Spore (`STUN_SPORE`) | Grass |
| 1 | Acid (`ACID`) | Poison |
| 1 | Razor Leaf (`RAZOR_LEAF`) | Grass |
| 13 | Wrap (`WRAP`) | Normal |
| 15 | Poisonpowder (`POISONPOWDER`) | Poison |
| 28 | Energy Ball (`ENERGY_BALL`) | Grass |
| 32 | Poison Jab (`POISON_JAB`) | Poison |
| 36 | Cotton Spore (`COTTON_SPORE`) | Grass |
| 40 | Petal Dance (`PETAL_DANCE`) | Grass |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Cotton Spore, Petal Dance, Poison Jab; TM/HM: Rage, Take Down.

#### #072 — Tentacool

**Tipagem** — Water / Poison  
**Linhagem** — Tentacool → Tentacruel  
**Primeira captura possível** — Pallet Town, nível 10, Super Rod; obter a vara correspondente.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Acid (`ACID`) | Poison |
| 7 | Supersonic (`SUPERSONIC`) | Normal |
| 13 | Wrap (`WRAP`) | Normal |
| 18 | Poison Sting (`POISON_STING`) | Poison |
| 22 | Water Gun (`WATER_GUN`) | Water |
| 27 | Constrict (`CONSTRICT`) | Normal |
| 33 | Barrier (`BARRIER`) | Psychic |
| 40 | Screech (`SCREECH`) | Normal |
| 44 | Toxic Spikes (`TOXIC_SPIKES`) | Poison |
| 48 | Hydro Pump (`HYDRO_PUMP`) | Water |
| 52 | Rain Dance (`RAIN_DANCE`) | Water |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| HM03 | Surf (`SURF`) | Water |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Toxic Spikes (`TOXIC_SPIKES`) | Poison | TUT18 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Rain Dance, Toxic Spikes; TM/HM: Blizzard, Bubble Beam, Rage, Take Down, Water Gun.

#### #073 — Tentacruel

**Tipagem** — Water / Poison  
**Linhagem** — Tentacool → Tentacruel  
**Primeira captura possível** — evoluir Tentacool (LEVEL, 30, TENTACRUEL); captura direta também em Route 19, nível 30, Super Rod; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Acid (`ACID`) | Poison |
| 1 | Supersonic (`SUPERSONIC`) | Normal |
| 1 | Wrap (`WRAP`) | Normal |
| 18 | Poison Sting (`POISON_STING`) | Poison |
| 22 | Water Gun (`WATER_GUN`) | Water |
| 27 | Constrict (`CONSTRICT`) | Normal |
| 31 | Toxic Spikes (`TOXIC_SPIKES`) | Poison |
| 35 | Barrier (`BARRIER`) | Psychic |
| 39 | Rain Dance (`RAIN_DANCE`) | Water |
| 43 | Screech (`SCREECH`) | Normal |
| 50 | Hydro Pump (`HYDRO_PUMP`) | Water |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| HM03 | Surf (`SURF`) | Water |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Toxic Spikes (`TOXIC_SPIKES`) | Poison | TUT18 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Rain Dance, Toxic Spikes; TM/HM: Blizzard, Bubble Beam, Rage, Take Down, Water Gun.

#### #074 — Geodude

**Tipagem** — Rock / Ground  
**Linhagem** — Geodude → Graveler → Golem  
**Primeira captura possível** — Mt. Moon 1F, nível 10, caminhada; acesso à área pela campanha; método conforme tabela de origem.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 11 | Defense Curl (`DEFENSE_CURL`) | Normal |
| 16 | Rock Throw (`ROCK_THROW`) | Rock |
| 21 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| 26 | Harden (`HARDEN`) | Normal |
| 31 | Earthquake (`EARTHQUAKE`) | Ground |
| 36 | Explosion (`EXPLOSION`) | Normal |
| 40 | Earth Power (`EARTH_POWER`) | Ground |
| 44 | Rock Tomb (`ROCK_TOMB`) | Rock |
| 48 | Rock Blast (`ROCK_BLAST`) | Rock |
| 52 | Iron Head (`IRON_HEAD`) | Steel |
| 56 | Meteor Mash (`METEOR_MASH`) | Steel |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM44 | Rest (`REST`) | Psychic |
| TM47 | Explosion (`EXPLOSION`) | Normal |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM54 | Rock Tomb (`ROCK_TOMB`) | Rock |
| TM55 | Bulldoze (`BULLDOZE`) | Ground |
| TM59 | Iron Head (`IRON_HEAD`) | Steel |
| TM66 | Rock Blast (`ROCK_BLAST`) | Rock |
| TM67 | Earth Power (`EARTH_POWER`) | Ground |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Meteor Mash (`METEOR_MASH`) | Steel | TUT23 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Earth Power, Iron Head, Meteor Mash, Rock Blast, Rock Tomb; TM/HM: Counter, Dig, Fissure, Iron Head, Mega Punch, Rage, Seismic Toss, Take Down; tutor: Meteor Mash.

#### #075 — Graveler

**Tipagem** — Rock / Ground  
**Linhagem** — Geodude → Graveler → Golem  
**Primeira captura possível** — evoluir Geodude (LEVEL, 25, GRAVELER); captura direta também em Victory Road 1F, nível 41, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Defense Curl (`DEFENSE_CURL`) | Normal |
| 16 | Rock Throw (`ROCK_THROW`) | Rock |
| 21 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| 25 | Earth Power (`EARTH_POWER`) | Ground |
| 29 | Harden (`HARDEN`) | Normal |
| 36 | Earthquake (`EARTHQUAKE`) | Ground |
| 43 | Explosion (`EXPLOSION`) | Normal |
| 47 | Rock Tomb (`ROCK_TOMB`) | Rock |
| 51 | Rock Blast (`ROCK_BLAST`) | Rock |
| 55 | Iron Head (`IRON_HEAD`) | Steel |
| 59 | Meteor Mash (`METEOR_MASH`) | Steel |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM44 | Rest (`REST`) | Psychic |
| TM47 | Explosion (`EXPLOSION`) | Normal |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM54 | Rock Tomb (`ROCK_TOMB`) | Rock |
| TM55 | Bulldoze (`BULLDOZE`) | Ground |
| TM59 | Iron Head (`IRON_HEAD`) | Steel |
| TM66 | Rock Blast (`ROCK_BLAST`) | Rock |
| TM67 | Earth Power (`EARTH_POWER`) | Ground |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Meteor Mash (`METEOR_MASH`) | Steel | TUT23 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Earth Power, Iron Head, Meteor Mash, Rock Blast, Rock Tomb; TM/HM: Counter, Dig, Fissure, Iron Head, Mega Punch, Rage, Seismic Toss, Take Down; tutor: Meteor Mash.

#### #076 — Golem

**Tipagem** — Rock / Ground  
**Linhagem** — Geodude → Graveler → Golem  
**Primeira captura possível** — evoluir Graveler (TRADE, 1, GOLEM); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Defense Curl (`DEFENSE_CURL`) | Normal |
| 16 | Rock Throw (`ROCK_THROW`) | Rock |
| 21 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| 28 | Rock Polish (`ROCK_POLISH`) | Rock |
| 29 | Harden (`HARDEN`) | Normal |
| 36 | Earthquake (`EARTHQUAKE`) | Ground |
| 43 | Explosion (`EXPLOSION`) | Normal |
| 47 | Earth Power (`EARTH_POWER`) | Ground |
| 51 | Rock Tomb (`ROCK_TOMB`) | Rock |
| 55 | Rock Blast (`ROCK_BLAST`) | Rock |
| 59 | Iron Head (`IRON_HEAD`) | Steel |
| 63 | Meteor Mash (`METEOR_MASH`) | Steel |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM44 | Rest (`REST`) | Psychic |
| TM47 | Explosion (`EXPLOSION`) | Normal |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM54 | Rock Tomb (`ROCK_TOMB`) | Rock |
| TM55 | Bulldoze (`BULLDOZE`) | Ground |
| TM59 | Iron Head (`IRON_HEAD`) | Steel |
| TM66 | Rock Blast (`ROCK_BLAST`) | Rock |
| TM67 | Earth Power (`EARTH_POWER`) | Ground |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Meteor Mash (`METEOR_MASH`) | Steel | TUT23 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Earth Power, Iron Head, Meteor Mash, Rock Blast, Rock Tomb; TM/HM: Counter, Dig, Fissure, Iron Head, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down; tutor: Meteor Mash.

#### #077 — Ponyta

**Tipagem** — Fire  
**Linhagem** — Ponyta → Rapidash  
**Primeira captura possível** — Route 17, nível 28, caminhada; Poké Flute para passar Snorlax, ou acesso alternativo por Surf.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Ember (`EMBER`) | Fire |
| 30 | Tail Whip (`TAIL_WHIP`) | Normal |
| 32 | Stomp (`STOMP`) | Normal |
| 35 | Growl (`GROWL`) | Normal |
| 39 | Fire Spin (`FIRE_SPIN`) | Fire |
| 43 | Take Down (`TAKE_DOWN`) | Normal |
| 48 | Agility (`AGILITY`) | Psychic |
| 52 | Fire Fang (`FIRE_FANG`) | Fire |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM65 | Heat Wave (`HEAT_WAVE`) | Fire |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Horn Drill (`HORN_DRILL`) | Normal | TUT05 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Fire Fang; TM/HM: Horn Drill, Rage, Take Down.

#### #078 — Rapidash

**Tipagem** — Fire  
**Linhagem** — Ponyta → Rapidash  
**Primeira captura possível** — evoluir Ponyta (LEVEL, 40, RAPIDASH); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Ember (`EMBER`) | Fire |
| 1 | Tail Whip (`TAIL_WHIP`) | Normal |
| 1 | Stomp (`STOMP`) | Normal |
| 1 | Growl (`GROWL`) | Normal |
| 39 | Fire Spin (`FIRE_SPIN`) | Fire |
| 43 | Fire Fang (`FIRE_FANG`) | Fire |
| 47 | Take Down (`TAKE_DOWN`) | Normal |
| 55 | Agility (`AGILITY`) | Psychic |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM65 | Heat Wave (`HEAT_WAVE`) | Fire |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Horn Drill (`HORN_DRILL`) | Normal | TUT05 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Fire Fang; TM/HM: Horn Drill, Rage, Take Down.

#### #079 — Slowpoke

**Tipagem** — Water / Psychic  
**Linhagem** — Slowpoke → Slowbro  
**Primeira captura possível** — Route 12, nível 15, Surf; Poké Flute para passar Snorlax, ou acesso alternativo por Surf.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Confusion (`CONFUSION`) | Psychic |
| 18 | Disable (`DISABLE`) | Normal |
| 22 | Headbutt (`HEADBUTT`) | Normal |
| 27 | Growl (`GROWL`) | Normal |
| 33 | Water Gun (`WATER_GUN`) | Water |
| 40 | Amnesia (`AMNESIA`) | Psychic |
| 44 | Calm Mind (`CALM_MIND`) | Psychic |
| 48 | Psychic (`PSYCHIC_M`) | Psychic |
| 52 | Aqua Tail (`AQUA_TAIL`) | Water |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| HM05 | Flash (`FLASH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM16 | Pay Day (`PAY_DAY`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Pay Day (`PAY_DAY`) | Normal | TUT02 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Aqua Tail, Calm Mind; TM/HM: Blizzard, Bubble Beam, Dig, Fissure, Pay Day, Rage, Take Down, Water Gun.

#### #080 — Slowbro

**Tipagem** — Water / Psychic  
**Linhagem** — Slowpoke → Slowbro  
**Primeira captura possível** — evoluir Slowpoke (LEVEL, 37, SLOWBRO); captura direta também em Route 12, nível 15, Surf; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Confusion (`CONFUSION`) | Psychic |
| 1 | Disable (`DISABLE`) | Normal |
| 1 | Headbutt (`HEADBUTT`) | Normal |
| 27 | Growl (`GROWL`) | Normal |
| 33 | Water Gun (`WATER_GUN`) | Water |
| 37 | Withdraw (`WITHDRAW`) | Water |
| 44 | Amnesia (`AMNESIA`) | Psychic |
| 48 | Calm Mind (`CALM_MIND`) | Psychic |
| 55 | Psychic (`PSYCHIC_M`) | Psychic |
| 59 | Aqua Tail (`AQUA_TAIL`) | Water |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| HM05 | Flash (`FLASH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM16 | Pay Day (`PAY_DAY`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Extrasensory (`EXTRASENSORY`) | Psychic | TUT24 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Pay Day (`PAY_DAY`) | Normal | TUT02 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Aqua Tail, Calm Mind; TM/HM: Blizzard, Bubble Beam, Counter, Dig, Fissure, Mega Kick, Mega Punch, Pay Day, Rage, Seismic Toss, Take Down, Water Gun.

#### #081 — Magnemite

**Tipagem** — Electric / Steel  
**Linhagem** — Magnemite → Magneton  
**Primeira captura possível** — Route 10, nível 16, caminhada; Cut para a passagem a leste de Cerulean; Flash é opcional no túnel.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 17 | Iron Head (`IRON_HEAD`) | Steel |
| 21 | Sonic Boom (`SONICBOOM`) | Normal |
| 25 | Thundershock (`THUNDERSHOCK`) | Electric |
| 29 | Supersonic (`SUPERSONIC`) | Normal |
| 32 | Vice Grip (`VICEGRIP`) | Steel |
| 35 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| 41 | Swift (`SWIFT`) | Normal |
| 47 | Screech (`SCREECH`) | Normal |
| 51 | Meteor Mash (`METEOR_MASH`) | Steel |
| 55 | Metal Sound (`METAL_SOUND`) | Steel |
| 59 | Iron Defense (`IRON_DEFENSE`) | Steel |
| 63 | Flash Cannon (`FLASH_CANNON`) | Steel |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM05 | Flash (`FLASH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM59 | Iron Head (`IRON_HEAD`) | Steel |
| TM64 | Discharge (`DISCHARGE`) | Electric |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Meteor Mash (`METEOR_MASH`) | Steel | TUT23 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Flash Cannon, Iron Defense, Iron Head, Metal Sound, Meteor Mash; TM/HM: Rage, Take Down, Thunder, Thunderbolt; tutor: Meteor Mash.

#### #082 — Magneton

**Tipagem** — Electric / Steel  
**Linhagem** — Magnemite → Magneton  
**Primeira captura possível** — evoluir Magnemite (LEVEL, 30, MAGNETON); captura direta também em Power Plant, nível 33, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Sonic Boom (`SONICBOOM`) | Normal |
| 1 | Thundershock (`THUNDERSHOCK`) | Electric |
| 28 | Metal Sound (`METAL_SOUND`) | Steel |
| 29 | Supersonic (`SUPERSONIC`) | Normal |
| 36 | Vice Grip (`VICEGRIP`) | Steel |
| 36 | Charge (`CHARGE`) | Electric |
| 38 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| 42 | Flash Cannon (`FLASH_CANNON`) | Steel |
| 46 | Swift (`SWIFT`) | Normal |
| 50 | Iron Head (`IRON_HEAD`) | Steel |
| 54 | Screech (`SCREECH`) | Normal |
| 58 | Iron Defense (`IRON_DEFENSE`) | Steel |
| 62 | Meteor Mash (`METEOR_MASH`) | Steel |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM05 | Flash (`FLASH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM59 | Iron Head (`IRON_HEAD`) | Steel |
| TM64 | Discharge (`DISCHARGE`) | Electric |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Flash Cannon (`FLASH_CANNON`) | Steel | TUT22 |
| Meteor Mash (`METEOR_MASH`) | Steel | TUT23 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Flash Cannon, Iron Defense, Iron Head, Meteor Mash; TM/HM: Rage, Take Down, Thunder, Thunderbolt; tutor: Meteor Mash.

#### #083 — Farfetch’d

**Tipagem** — Normal / Flying  
**Linhagem** — Farfetch’d  
**Primeira captura possível** — Route 12, nível 26, caminhada; Poké Flute para passar Snorlax, ou acesso alternativo por Surf.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Peck (`PECK`) | Flying |
| 1 | Sand Attack (`SAND_ATTACK`) | Normal |
| 7 | Leer (`LEER`) | Normal |
| 15 | Fury Attack (`FURY_ATTACK`) | Normal |
| 23 | Swords Dance (`SWORDS_DANCE`) | Normal |
| 27 | Feather Dance (`FEATHER_DANCE`) | Flying |
| 31 | Agility (`AGILITY`) | Psychic |
| 35 | Steel Wing (`STEEL_WING`) | Steel |
| 39 | Slash (`SLASH`) | Normal |
| 43 | Mirror Move (`MIRROR_MOVE`) | Flying |
| 47 | Aerial Ace (`AERIAL_ACE`) | Flying |
| 51 | Air Cutter (`AIR_CUTTER`) | Flying |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| HM02 | Fly (`FLY`) | Flying |
| TM02 | Razor Wind (`RAZOR_WIND`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM04 | Whirlwind (`WHIRLWIND`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Razor Wind (`RAZOR_WIND`) | Normal | TUT03 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Aerial Ace, Air Cutter, Feather Dance, Mirror Move, Steel Wing; TM/HM: Rage, Razor Wind, Take Down.

#### #084 — Doduo

**Tipagem** — Normal / Flying  
**Linhagem** — Doduo → Dodrio  
**Primeira captura possível** — Route 16, nível 22, caminhada; Poké Flute para passar Snorlax, ou acesso alternativo por Surf.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Peck (`PECK`) | Flying |
| 20 | Growl (`GROWL`) | Normal |
| 24 | Fury Attack (`FURY_ATTACK`) | Normal |
| 30 | Drill Peck (`DRILL_PECK`) | Flying |
| 36 | Rage (`RAGE`) | Normal |
| 40 | Tri Attack (`TRI_ATTACK`) | Normal |
| 44 | Agility (`AGILITY`) | Psychic |
| 48 | Feather Dance (`FEATHER_DANCE`) | Flying |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM02 | Fly (`FLY`) | Flying |
| TM04 | Whirlwind (`WHIRLWIND`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM43 | Sky Attack (`SKY_ATTACK`) | Flying |
| TM44 | Rest (`REST`) | Psychic |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Feather Dance; TM/HM: Rage, Take Down.

#### #085 — Dodrio

**Tipagem** — Normal / Flying  
**Linhagem** — Doduo → Dodrio  
**Primeira captura possível** — evoluir Doduo (LEVEL, 31, DODRIO); captura direta também em Route 17, nível 29, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Peck (`PECK`) | Flying |
| 1 | Growl (`GROWL`) | Normal |
| 1 | Fury Attack (`FURY_ATTACK`) | Normal |
| 30 | Drill Peck (`DRILL_PECK`) | Flying |
| 34 | Feather Dance (`FEATHER_DANCE`) | Flying |
| 39 | Rage (`RAGE`) | Normal |
| 45 | Tri Attack (`TRI_ATTACK`) | Normal |
| 51 | Agility (`AGILITY`) | Psychic |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM02 | Fly (`FLY`) | Flying |
| TM04 | Whirlwind (`WHIRLWIND`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM43 | Sky Attack (`SKY_ATTACK`) | Flying |
| TM44 | Rest (`REST`) | Psychic |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Feather Dance; TM/HM: Rage, Take Down.

#### #086 — Seel

**Tipagem** — Water  
**Linhagem** — Seel → Dewgong  
**Primeira captura possível** — Seafoam Islands B1F, nível 22, caminhada; acesso à área pela campanha; método conforme tabela de origem.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Headbutt (`HEADBUTT`) | Normal |
| 22 | Aqua Tail (`AQUA_TAIL`) | Water |
| 30 | Growl (`GROWL`) | Normal |
| 35 | Aurora Beam (`AURORA_BEAM`) | Ice |
| 40 | Rest (`REST`) | Psychic |
| 45 | Take Down (`TAKE_DOWN`) | Normal |
| 50 | Ice Beam (`ICE_BEAM`) | Ice |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM16 | Pay Day (`PAY_DAY`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Horn Drill (`HORN_DRILL`) | Normal | TUT05 |
| Pay Day (`PAY_DAY`) | Normal | TUT02 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Aqua Tail; TM/HM: Blizzard, Bubble Beam, Horn Drill, Pay Day, Rage, Take Down, Water Gun.

#### #087 — Dewgong

**Tipagem** — Water / Ice  
**Linhagem** — Seel → Dewgong  
**Primeira captura possível** — evoluir Seel (LEVEL, 34, DEWGONG); captura direta também em Seafoam Islands B3F, nível 28, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Headbutt (`HEADBUTT`) | Normal |
| 1 | Growl (`GROWL`) | Normal |
| 1 | Aurora Beam (`AURORA_BEAM`) | Ice |
| 34 | Hail (`HAIL`) | Ice |
| 38 | Icy Wind (`ICY_WIND`) | Ice |
| 44 | Rest (`REST`) | Psychic |
| 50 | Take Down (`TAKE_DOWN`) | Normal |
| 56 | Ice Beam (`ICE_BEAM`) | Ice |
| 60 | Aqua Tail (`AQUA_TAIL`) | Water |
| 64 | Ice Shard (`ICE_SHARD`) | Ice |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM16 | Pay Day (`PAY_DAY`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |
| TM58 | Icy Wind (`ICY_WIND`) | Ice |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Hail (`HAIL`) | Ice | TUT28 |
| Horn Drill (`HORN_DRILL`) | Normal | TUT05 |
| Ice Shard (`ICE_SHARD`) | Ice | TUT27 |
| Pay Day (`PAY_DAY`) | Normal | TUT02 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Aqua Tail, Hail, Ice Shard, Icy Wind; TM/HM: Blizzard, Bubble Beam, Horn Drill, Pay Day, Rage, Take Down, Water Gun.

#### #088 — Grimer

**Tipagem** — Poison  
**Linhagem** — Grimer → Muk  
**Primeira captura possível** — Pokémon Mansion 1F, nível 23, caminhada; acesso à área pela campanha; método conforme tabela de origem.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Pound (`POUND`) | Normal |
| 1 | Disable (`DISABLE`) | Normal |
| 23 | Toxic Spikes (`TOXIC_SPIKES`) | Poison |
| 30 | Poison Gas (`POISON_GAS`) | Poison |
| 33 | Minimize (`MINIMIZE`) | Normal |
| 37 | Sludge (`SLUDGE`) | Poison |
| 42 | Harden (`HARDEN`) | Normal |
| 48 | Screech (`SCREECH`) | Normal |
| 55 | Acid Armor (`ACID_ARMOR`) | Poison |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM44 | Rest (`REST`) | Psychic |
| TM47 | Explosion (`EXPLOSION`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Toxic Spikes; TM/HM: Rage, Thunder, Thunderbolt.

#### #089 — Muk

**Tipagem** — Poison  
**Linhagem** — Grimer → Muk  
**Primeira captura possível** — evoluir Grimer (LEVEL, 38, MUK); captura direta também em Pokémon Mansion 2F, nível 35, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Pound (`POUND`) | Normal |
| 1 | Disable (`DISABLE`) | Normal |
| 1 | Poison Gas (`POISON_GAS`) | Poison |
| 33 | Minimize (`MINIMIZE`) | Normal |
| 37 | Sludge (`SLUDGE`) | Poison |
| 41 | Toxic Spikes (`TOXIC_SPIKES`) | Poison |
| 45 | Harden (`HARDEN`) | Normal |
| 53 | Screech (`SCREECH`) | Normal |
| 60 | Acid Armor (`ACID_ARMOR`) | Poison |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM44 | Rest (`REST`) | Psychic |
| TM47 | Explosion (`EXPLOSION`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Toxic Spikes; TM/HM: Rage, Thunder, Thunderbolt.

#### #090 — Shellder

**Tipagem** — Water  
**Linhagem** — Shellder → Cloyster  
**Primeira captura possível** — Route 18, nível 20, Super Rod; Poké Flute para passar Snorlax, ou acesso alternativo por Surf.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Withdraw (`WITHDRAW`) | Water |
| 18 | Supersonic (`SUPERSONIC`) | Normal |
| 23 | Clamp (`CLAMP`) | Water |
| 30 | Aurora Beam (`AURORA_BEAM`) | Ice |
| 34 | Iron Defense (`IRON_DEFENSE`) | Steel |
| 39 | Leer (`LEER`) | Normal |
| 50 | Ice Beam (`ICE_BEAM`) | Ice |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM20 | Rage (`RAGE`) | Normal |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM47 | Explosion (`EXPLOSION`) | Normal |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Iron Defense; TM/HM: Blizzard, Bubble Beam, Rage, Take Down, Water Gun.

#### #091 — Cloyster

**Tipagem** — Water / Ice  
**Linhagem** — Shellder → Cloyster  
**Primeira captura possível** — evoluir Shellder (ITEM, WATER_STONE, 1, CLOYSTER); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Withdraw (`WITHDRAW`) | Water |
| 1 | Supersonic (`SUPERSONIC`) | Normal |
| 1 | Clamp (`CLAMP`) | Water |
| 1 | Aurora Beam (`AURORA_BEAM`) | Ice |
| 28 | Ice Shard (`ICE_SHARD`) | Ice |
| 32 | Iron Defense (`IRON_DEFENSE`) | Steel |
| 36 | Icy Wind (`ICY_WIND`) | Ice |
| 50 | Spike Cannon (`SPIKE_CANNON`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM47 | Explosion (`EXPLOSION`) | Normal |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |
| TM58 | Icy Wind (`ICY_WIND`) | Ice |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Ice Shard (`ICE_SHARD`) | Ice | TUT27 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Ice Shard, Icy Wind, Iron Defense; TM/HM: Blizzard, Bubble Beam, Rage, Take Down, Water Gun.

#### #092 — Gastly

**Tipagem** — Ghost / Poison  
**Linhagem** — Gastly → Haunter → Gengar  
**Primeira captura possível** — Pokémon Tower 3F, nível 18, caminhada; chegar a Lavender; Silph Scope para o encontro de Marowak.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Lick (`LICK`) | Ghost |
| 1 | Confuse Ray (`CONFUSE_RAY`) | Ghost |
| 1 | Night Shade (`NIGHT_SHADE`) | Ghost |
| 18 | Toxic Spikes (`TOXIC_SPIKES`) | Poison |
| 22 | Shadow Claw (`SHADOW_CLAW`) | Ghost |
| 27 | Hypnosis (`HYPNOSIS`) | Psychic |
| 28 | Spite (`SPITE`) | Ghost |
| 35 | Dream Eater (`DREAM_EATER`) | Psychic |
| 39 | Ominous Wind (`OMINOUS_WIND`) | Ghost |
| 43 | Dark Pulse (`DARK_PULSE`) | Dark |
| 47 | Nasty Plot (`NASTY_PLOT`) | Dark |
| 51 | Sucker Punch (`SUCKER_PUNCH`) | Dark |
| 55 | Shadow Sneak (`SHADOW_SNEAK`) | Ghost |
| 59 | Shadow Ball (`SHADOW_BALL`) | Ghost |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM42 | Dream Eater (`DREAM_EATER`) | Psychic |
| TM44 | Rest (`REST`) | Psychic |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM47 | Explosion (`EXPLOSION`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM60 | Shadow Claw (`SHADOW_CLAW`) | Ghost |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Nasty Plot (`NASTY_PLOT`) | Dark | TUT37 |
| Rage (`RAGE`) | Normal | TUT17 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Dark Pulse, Nasty Plot, Ominous Wind, Shadow Ball, Shadow Claw, Shadow Sneak, Sucker Punch, Toxic Spikes; TM/HM: Rage, Thunder, Thunderbolt; tutor: Nasty Plot.

#### #093 — Haunter

**Tipagem** — Ghost / Poison  
**Linhagem** — Gastly → Haunter → Gengar  
**Primeira captura possível** — evoluir Gastly (LEVEL, 25, HAUNTER); captura direta também em Pokémon Tower 3F, nível 20, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Lick (`LICK`) | Ghost |
| 1 | Confuse Ray (`CONFUSE_RAY`) | Ghost |
| 1 | Night Shade (`NIGHT_SHADE`) | Ghost |
| 28 | Shadow Sneak (`SHADOW_SNEAK`) | Ghost |
| 29 | Hypnosis (`HYPNOSIS`) | Psychic |
| 33 | Sucker Punch (`SUCKER_PUNCH`) | Dark |
| 38 | Dream Eater (`DREAM_EATER`) | Psychic |
| 42 | Dark Pulse (`DARK_PULSE`) | Dark |
| 46 | Spite (`SPITE`) | Ghost |
| 50 | Shadow Ball (`SHADOW_BALL`) | Ghost |
| 54 | Toxic Spikes (`TOXIC_SPIKES`) | Poison |
| 58 | Shadow Claw (`SHADOW_CLAW`) | Ghost |
| 62 | Ominous Wind (`OMINOUS_WIND`) | Ghost |
| 66 | Nasty Plot (`NASTY_PLOT`) | Dark |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM42 | Dream Eater (`DREAM_EATER`) | Psychic |
| TM44 | Rest (`REST`) | Psychic |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM47 | Explosion (`EXPLOSION`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM60 | Shadow Claw (`SHADOW_CLAW`) | Ghost |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Nasty Plot (`NASTY_PLOT`) | Dark | TUT37 |
| Ominous Wind (`OMINOUS_WIND`) | Ghost | TUT21 |
| Rage (`RAGE`) | Normal | TUT17 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Dark Pulse, Nasty Plot, Ominous Wind, Shadow Ball, Shadow Claw, Spite, Sucker Punch, Toxic Spikes; TM/HM: Rage, Thunder, Thunderbolt; tutor: Nasty Plot.

#### #094 — Gengar

**Tipagem** — Ghost / Poison  
**Linhagem** — Gastly → Haunter → Gengar  
**Primeira captura possível** — evoluir Haunter (TRADE, 1, GENGAR); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Lick (`LICK`) | Ghost |
| 1 | Confuse Ray (`CONFUSE_RAY`) | Ghost |
| 1 | Night Shade (`NIGHT_SHADE`) | Ghost |
| 28 | Shadow Ball (`SHADOW_BALL`) | Ghost |
| 29 | Hypnosis (`HYPNOSIS`) | Psychic |
| 33 | Sucker Punch (`SUCKER_PUNCH`) | Dark |
| 38 | Dream Eater (`DREAM_EATER`) | Psychic |
| 42 | Dark Pulse (`DARK_PULSE`) | Dark |
| 46 | Shadow Sneak (`SHADOW_SNEAK`) | Ghost |
| 50 | Shadow Claw (`SHADOW_CLAW`) | Ghost |
| 54 | Toxic Spikes (`TOXIC_SPIKES`) | Poison |
| 58 | Spite (`SPITE`) | Ghost |
| 62 | Ominous Wind (`OMINOUS_WIND`) | Ghost |
| 66 | Nasty Plot (`NASTY_PLOT`) | Dark |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM42 | Dream Eater (`DREAM_EATER`) | Psychic |
| TM44 | Rest (`REST`) | Psychic |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM47 | Explosion (`EXPLOSION`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM60 | Shadow Claw (`SHADOW_CLAW`) | Ghost |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dark Pulse (`DARK_PULSE`) | Dark | TUT36 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Nasty Plot (`NASTY_PLOT`) | Dark | TUT37 |
| Ominous Wind (`OMINOUS_WIND`) | Ghost | TUT21 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Dark Pulse, Nasty Plot, Ominous Wind, Shadow Claw, Shadow Sneak, Spite, Sucker Punch, Toxic Spikes; TM/HM: Counter, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down, Thunder, Thunderbolt; tutor: Nasty Plot.

#### #095 — Onix

**Tipagem** — Rock / Ground  
**Linhagem** — Onix  
**Primeira captura possível** — Rock Tunnel B1F, nível 14, caminhada; Cut para a passagem a leste de Cerulean; Flash é opcional no túnel.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Screech (`SCREECH`) | Normal |
| 15 | Bind (`BIND`) | Normal |
| 19 | Rock Throw (`ROCK_THROW`) | Rock |
| 25 | Rage (`RAGE`) | Normal |
| 28 | Sandstorm (`SANDSTORM`) | Rock |
| 33 | Slam (`SLAM`) | Normal |
| 36 | Iron Defense (`IRON_DEFENSE`) | Steel |
| 43 | Harden (`HARDEN`) | Normal |
| 47 | Bulldoze (`BULLDOZE`) | Ground |
| 51 | Mud Sport (`MUD_SPORT`) | Ground |
| 55 | Power Gem (`POWER_GEM`) | Rock |
| 59 | Rock Polish (`ROCK_POLISH`) | Rock |
| 63 | Rock Blast (`ROCK_BLAST`) | Rock |
| 70 | Stone Edge (`STONE_EDGE`) | Rock |
| 86 | Glare (`GLARE`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM47 | Explosion (`EXPLOSION`) | Normal |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM54 | Rock Tomb (`ROCK_TOMB`) | Rock |
| TM55 | Bulldoze (`BULLDOZE`) | Ground |
| TM59 | Iron Head (`IRON_HEAD`) | Steel |
| TM66 | Rock Blast (`ROCK_BLAST`) | Rock |
| TM67 | Earth Power (`EARTH_POWER`) | Ground |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Meteor Mash (`METEOR_MASH`) | Steel | TUT23 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Bulldoze, Glare, Mud Sport, Power Gem, Rock Blast, Rock Polish, Stone Edge; TM/HM: Dig, Fissure, Rage, Take Down; tutor: Meteor Mash.

#### #096 — Drowzee

**Tipagem** — Psychic  
**Linhagem** — Drowzee → Hypno  
**Primeira captura possível** — Route 11, nível 15, caminhada; acesso à área pela campanha; método conforme tabela de origem.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Pound (`POUND`) | Normal |
| 1 | Hypnosis (`HYPNOSIS`) | Psychic |
| 12 | Disable (`DISABLE`) | Normal |
| 17 | Confusion (`CONFUSION`) | Psychic |
| 24 | Headbutt (`HEADBUTT`) | Normal |
| 29 | Poison Gas (`POISON_GAS`) | Poison |
| 32 | Psychic (`PSYCHIC_M`) | Psychic |
| 37 | Meditate (`MEDITATE`) | Psychic |
| 41 | Calm Mind (`CALM_MIND`) | Psychic |
| 45 | Dark Pulse (`DARK_PULSE`) | Dark |
| 49 | Nasty Plot (`NASTY_PLOT`) | Dark |
| 53 | Night Shade (`NIGHT_SHADE`) | Ghost |
| 57 | Kinesis (`KINESIS`) | Psychic |
| 61 | Shadow Ball (`SHADOW_BALL`) | Ghost |
| 65 | Spite (`SPITE`) | Ghost |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM05 | Flash (`FLASH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM42 | Dream Eater (`DREAM_EATER`) | Psychic |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Nasty Plot (`NASTY_PLOT`) | Dark | TUT37 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Calm Mind, Dark Pulse, Kinesis, Nasty Plot, Night Shade, Shadow Ball, Spite; TM/HM: Counter, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down; tutor: Nasty Plot.

#### #097 — Hypno

**Tipagem** — Psychic  
**Linhagem** — Drowzee → Hypno  
**Primeira captura possível** — evoluir Drowzee (LEVEL, 26, HYPNO); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Pound (`POUND`) | Normal |
| 1 | Hypnosis (`HYPNOSIS`) | Psychic |
| 1 | Disable (`DISABLE`) | Normal |
| 1 | Confusion (`CONFUSION`) | Psychic |
| 24 | Headbutt (`HEADBUTT`) | Normal |
| 29 | Spite (`SPITE`) | Ghost |
| 33 | Poison Gas (`POISON_GAS`) | Poison |
| 37 | Psychic (`PSYCHIC_M`) | Psychic |
| 43 | Meditate (`MEDITATE`) | Psychic |
| 47 | Calm Mind (`CALM_MIND`) | Psychic |
| 51 | Dark Pulse (`DARK_PULSE`) | Dark |
| 55 | Nasty Plot (`NASTY_PLOT`) | Dark |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM05 | Flash (`FLASH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM42 | Dream Eater (`DREAM_EATER`) | Psychic |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Nasty Plot (`NASTY_PLOT`) | Dark | TUT37 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Zen Headbutt (`ZEN_HEADBUTT`) | Psychic | TUT25 |

**Acréscimos propostos** — nível: Calm Mind, Dark Pulse, Nasty Plot, Spite; TM/HM: Counter, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down; tutor: Nasty Plot.

#### #098 — Krabby

**Tipagem** — Water  
**Linhagem** — Krabby → Kingler  
**Primeira captura possível** — Route 10, nível 15, Super Rod; Cut para a passagem a leste de Cerulean; Flash é opcional no túnel.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Bubble (`BUBBLE`) | Water |
| 1 | Leer (`LEER`) | Normal |
| 16 | Crush Claw (`CRUSH_CLAW`) | Normal |
| 20 | Vice Grip (`VICEGRIP`) | Steel |
| 25 | Guillotine (`GUILLOTINE`) | Normal |
| 30 | Stomp (`STOMP`) | Normal |
| 35 | Crabhammer (`CRABHAMMER`) | Water |
| 40 | Harden (`HARDEN`) | Normal |
| 44 | Clamp (`CLAMP`) | Water |
| 48 | X Scissor (`X_SCISSOR`) | Bug |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |
| TM61 | X Scissor (`X_SCISSOR`) | Bug |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Clamp, Crush Claw, X Scissor; TM/HM: Blizzard, Bubble Beam, Crush Claw, Rage, Take Down, Water Gun, X Scissor.

#### #099 — Kingler

**Tipagem** — Water  
**Linhagem** — Krabby → Kingler  
**Primeira captura possível** — evoluir Krabby (LEVEL, 28, KINGLER); captura direta também em Route 10, nível 25, Super Rod; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Bubble (`BUBBLE`) | Water |
| 1 | Leer (`LEER`) | Normal |
| 1 | Vice Grip (`VICEGRIP`) | Steel |
| 25 | Guillotine (`GUILLOTINE`) | Normal |
| 30 | Crush Claw (`CRUSH_CLAW`) | Normal |
| 34 | Stomp (`STOMP`) | Normal |
| 38 | X Scissor (`X_SCISSOR`) | Bug |
| 42 | Crabhammer (`CRABHAMMER`) | Water |
| 49 | Harden (`HARDEN`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |
| TM61 | X Scissor (`X_SCISSOR`) | Bug |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Crush Claw, X Scissor; TM/HM: Blizzard, Bubble Beam, Crush Claw, Rage, Take Down, Water Gun, X Scissor.

#### #100 — Voltorb

**Tipagem** — Electric  
**Linhagem** — Voltorb → Electrode  
**Primeira captura possível** — Power Plant, nível 33, caminhada; Surf fora de batalha após Soul Badge.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Screech (`SCREECH`) | Normal |
| 17 | Sonic Boom (`SONICBOOM`) | Normal |
| 22 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| 29 | Light Screen (`LIGHT_SCREEN`) | Psychic |
| 36 | Swift (`SWIFT`) | Normal |
| 43 | Explosion (`EXPLOSION`) | Normal |
| 47 | Thunder Fang (`THUNDER_FANG`) | Electric |
| 51 | Metal Sound (`METAL_SOUND`) | Steel |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM05 | Flash (`FLASH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM47 | Explosion (`EXPLOSION`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM64 | Discharge (`DISCHARGE`) | Electric |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Metal Sound, Thunder Fang; TM/HM: Rage, Take Down, Thunder, Thunderbolt.

#### #101 — Electrode

**Tipagem** — Electric  
**Linhagem** — Voltorb → Electrode  
**Primeira captura possível** — evoluir Voltorb (LEVEL, 30, ELECTRODE); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Screech (`SCREECH`) | Normal |
| 1 | Sonic Boom (`SONICBOOM`) | Normal |
| 22 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| 29 | Light Screen (`LIGHT_SCREEN`) | Psychic |
| 34 | Metal Sound (`METAL_SOUND`) | Steel |
| 40 | Swift (`SWIFT`) | Normal |
| 44 | Thunder Fang (`THUNDER_FANG`) | Electric |
| 50 | Explosion (`EXPLOSION`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM05 | Flash (`FLASH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM47 | Explosion (`EXPLOSION`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM64 | Discharge (`DISCHARGE`) | Electric |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Metal Sound, Thunder Fang; TM/HM: Rage, Take Down, Thunder, Thunderbolt.

#### #102 — Exeggcute

**Tipagem** — Grass / Psychic  
**Linhagem** — Exeggcute → Exeggutor  
**Primeira captura possível** — Safari Zone North, nível 20, caminhada; entrada paga na Safari Zone; acesso por Fuchsia.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Barrage (`BARRAGE`) | Normal |
| 1 | Hypnosis (`HYPNOSIS`) | Psychic |
| 20 | Cotton Spore (`COTTON_SPORE`) | Grass |
| 25 | Reflect (`REFLECT`) | Psychic |
| 28 | Leech Seed (`LEECH_SEED`) | Grass |
| 32 | Stun Spore (`STUN_SPORE`) | Grass |
| 37 | Poisonpowder (`POISONPOWDER`) | Poison |
| 42 | Solar Beam (`SOLARBEAM`) | Grass |
| 48 | Sleep Powder (`SLEEP_POWDER`) | Grass |
| 52 | Energy Ball (`ENERGY_BALL`) | Grass |
| 56 | Leaf Blade (`LEAF_BLADE`) | Grass |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM37 | Egg Bomb (`EGG_BOMB`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM47 | Explosion (`EXPLOSION`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Cotton Spore, Energy Ball, Leaf Blade; TM/HM: Rage, Take Down.

#### #103 — Exeggutor

**Tipagem** — Grass / Psychic  
**Linhagem** — Exeggcute → Exeggutor  
**Primeira captura possível** — evoluir Exeggcute (ITEM, LEAF_STONE, 1, EXEGGUTOR); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Barrage (`BARRAGE`) | Normal |
| 1 | Hypnosis (`HYPNOSIS`) | Psychic |
| 24 | Cotton Spore (`COTTON_SPORE`) | Grass |
| 28 | Stomp (`STOMP`) | Normal |
| 32 | Leaf Blade (`LEAF_BLADE`) | Grass |
| 36 | Energy Ball (`ENERGY_BALL`) | Grass |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM37 | Egg Bomb (`EGG_BOMB`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM47 | Explosion (`EXPLOSION`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Cotton Spore, Energy Ball, Leaf Blade; TM/HM: Rage, Take Down.

#### #104 — Cubone

**Tipagem** — Ground  
**Linhagem** — Cubone → Marowak  
**Primeira captura possível** — Pokémon Tower 5F, nível 20, caminhada; chegar a Lavender; Silph Scope para o encontro de Marowak.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Growl (`GROWL`) | Normal |
| 10 | Bone Club (`BONE_CLUB`) | Ground |
| 13 | Tail Whip (`TAIL_WHIP`) | Normal |
| 18 | Headbutt (`HEADBUTT`) | Normal |
| 25 | Leer (`LEER`) | Normal |
| 31 | Focus Energy (`FOCUS_ENERGY`) | Normal |
| 38 | Thrash (`THRASH`) | Normal |
| 43 | Bonemerang (`BONEMERANG`) | Ground |
| 46 | Rage (`RAGE`) | Normal |
| 50 | Earth Power (`EARTH_POWER`) | Ground |
| 54 | Mud Sport (`MUD_SPORT`) | Ground |
| 66 | Barrage (`BARRAGE`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM55 | Bulldoze (`BULLDOZE`) | Ground |
| TM67 | Earth Power (`EARTH_POWER`) | Ground |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Barrage, Earth Power, Mud Sport; TM/HM: Blizzard, Bubble Beam, Counter, Dig, Fissure, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down, Water Gun.

#### #105 — Marowak

**Tipagem** — Ground  
**Linhagem** — Cubone → Marowak  
**Primeira captura possível** — evoluir Cubone (LEVEL, 28, MAROWAK); captura direta também em Safari Zone East, nível 24, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Bone Club (`BONE_CLUB`) | Ground |
| 1 | Tail Whip (`TAIL_WHIP`) | Normal |
| 18 | Headbutt (`HEADBUTT`) | Normal |
| 25 | Leer (`LEER`) | Normal |
| 29 | Earth Power (`EARTH_POWER`) | Ground |
| 33 | Focus Energy (`FOCUS_ENERGY`) | Normal |
| 37 | Mud Sport (`MUD_SPORT`) | Ground |
| 41 | Thrash (`THRASH`) | Normal |
| 48 | Bonemerang (`BONEMERANG`) | Ground |
| 55 | Rage (`RAGE`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM55 | Bulldoze (`BULLDOZE`) | Ground |
| TM67 | Earth Power (`EARTH_POWER`) | Ground |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Earth Power, Mud Sport; TM/HM: Blizzard, Bubble Beam, Counter, Dig, Fissure, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down, Water Gun.

##### Variante de encontro — Ghost Marowak

**Tipagem** — Ghost / Ground  
**Linhagem** — Cubone → Marowak, com Ghost Marowak tratado como variante própria   
**Encontro confirmado no código** — Pokémon Tower 6F, nível 30, após obter Silph Scope. A obtenção da variante pelo jogador ainda precisa ser definida na implementação.

Ghost Marowak tem tipagem Ghost / Ground e aprendizado próprio por nível, TM e tutor. O Marowak comum e Cubone continuam sem ensino de golpes Ghost. No código atual, RESTLESS_SOUL aponta para MAROWAK. A implementação deverá distinguir a variante na tipagem, na aprendizagem e na persistência em equipe e PC. O uso atual no evento da torre não limita esta proposta de learnset.

###### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Bone Club (`BONE_CLUB`) | Ground |
| 1 | Lick (`LICK`) | Ghost |
| 6 | Spite (`SPITE`) | Ghost |
| 10 | Confuse Ray (`CONFUSE_RAY`) | Ghost |
| 14 | Night Shade (`NIGHT_SHADE`) | Ghost |
| 18 | Shadow Sneak (`SHADOW_SNEAK`) | Ghost |
| 22 | Shadow Claw (`SHADOW_CLAW`) | Ghost |
| 26 | Bonemerang (`BONEMERANG`) | Ground |
| 30 | Ominous Wind (`OMINOUS_WIND`) | Ghost |
| 36 | Shadow Ball (`SHADOW_BALL`) | Ghost |
| 42 | Bulldoze (`BULLDOZE`) | Ground |
| 48 | Earth Power (`EARTH_POWER`) | Ground |
| 54 | Earthquake (`EARTHQUAKE`) | Ground |

###### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM55 | Bulldoze (`BULLDOZE`) | Ground |
| TM60 | Shadow Claw (`SHADOW_CLAW`) | Ghost |
| TM67 | Earth Power (`EARTH_POWER`) | Ground |

###### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |
| Ominous Wind (`OMINOUS_WIND`) | Ghost | TUT21 |
| Dark Pulse (`DARK_PULSE`) | Dark | TUT36 |
| Nasty Plot (`NASTY_PLOT`) | Dark | TUT37 |
| Sucker Punch (`SUCKER_PUNCH`) | Dark | TUT40 |

O encontro atual usa nível 30 em `scripts/PokemonTower6F.asm`. Para esse encontro, propõe-se iniciar com Shadow Sneak, Shadow Claw, Bonemerang e Ominous Wind, os quatro últimos golpes disponíveis até o nível 30. Shadow Ball e os golpes Ground posteriores pertencem à progressão proposta acima desse nível. A seleção dos quatro golpes exige tratamento específico do evento.

A compatibilidade herdada de Marowak preserva a base Ground e sua cobertura. Shadow Claw acrescenta uma TM Ghost. Ominous Wind, Dark Pulse, Nasty Plot e Sucker Punch acrescentam técnicas de assombração e emboscada nos tutores já distribuídos por Kanto.

#### #106 — Hitmonlee

**Tipagem** — Fighting  
**Linhagem** — Hitmonlee  
**Primeira captura possível** — Saffron City, nível 30, escolha no Fighting Dojo.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Double Kick (`DOUBLE_KICK`) | Fighting |
| 1 | Meditate (`MEDITATE`) | Psychic |
| 33 | Rolling Kick (`ROLLING_KICK`) | Fighting |
| 38 | Jump Kick (`JUMP_KICK`) | Fighting |
| 43 | Focus Energy (`FOCUS_ENERGY`) | Normal |
| 48 | Hi Jump Kick (`HI_JUMP_KICK`) | Fighting |
| 53 | Mega Kick (`MEGA_KICK`) | Normal |
| 57 | Bulk Up (`BULK_UP`) | Fighting |
| 61 | Brick Break (`BRICK_BREAK`) | Fighting |
| 65 | Low Kick (`LOW_KICK`) | Fighting |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM53 | Brick Break (`BRICK_BREAK`) | Fighting |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Brick Break, Bulk Up, Low Kick; TM/HM: Counter, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down.

#### #107 — Hitmonchan

**Tipagem** — Fighting  
**Linhagem** — Hitmonchan  
**Primeira captura possível** — Saffron City, nível 30, escolha no Fighting Dojo.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Comet Punch (`COMET_PUNCH`) | Normal |
| 1 | Agility (`AGILITY`) | Psychic |
| 28 | Mach Punch (`MACH_PUNCH`) | Fighting |
| 33 | Fire Punch (`FIRE_PUNCH`) | Fire |
| 38 | Ice Punch (`ICE_PUNCH`) | Ice |
| 43 | Thunder Punch (`THUNDERPUNCH`) | Electric |
| 48 | Mega Punch (`MEGA_PUNCH`) | Normal |
| 53 | Counter (`COUNTER`) | Fighting |
| 57 | Dizzy Punch (`DIZZY_PUNCH`) | Normal |
| 61 | Bulk Up (`BULK_UP`) | Fighting |
| 65 | Karate Chop (`KARATE_CHOP`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM53 | Brick Break (`BRICK_BREAK`) | Fighting |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Bulk Up, Dizzy Punch, Karate Chop; TM/HM: Counter, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down.

#### #108 — Lickitung

**Tipagem** — Normal  
**Linhagem** — Lickitung  
**Primeira captura possível** — Cerulean Cave B1F, nível 50, caminhada; acesso à área conforme progresso; verificar HMs locais.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Wrap (`WRAP`) | Normal |
| 1 | Supersonic (`SUPERSONIC`) | Normal |
| 7 | Stomp (`STOMP`) | Normal |
| 15 | Disable (`DISABLE`) | Normal |
| 23 | Defense Curl (`DEFENSE_CURL`) | Normal |
| 50 | Lick (`LICK`) | Ghost |
| 54 | Slam (`SLAM`) | Normal |
| 58 | Screech (`SCREECH`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Lick; TM/HM: Blizzard, Bubble Beam, Counter, Fissure, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down, Thunder, Thunderbolt, Water Gun.

**Níveis alterados** — Slam de 31 para 54; Screech de 39 para 58.

#### #109 — Koffing

**Tipagem** — Poison  
**Linhagem** — Koffing → Weezing  
**Primeira captura possível** — Route 8, nível 20, proposta V1, caminhada.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Smog (`SMOG`) | Poison |
| 22 | Metal Sound (`METAL_SOUND`) | Steel |
| 26 | Poison Gas (`POISON_GAS`) | Poison |
| 32 | Sludge (`SLUDGE`) | Poison |
| 37 | Smokescreen (`SMOKESCREEN`) | Normal |
| 40 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| 45 | Haze (`HAZE`) | Ice |
| 48 | Explosion (`EXPLOSION`) | Normal |
| 52 | Acid Armor (`ACID_ARMOR`) | Poison |
| 56 | Flash Cannon (`FLASH_CANNON`) | Steel |
| 60 | Toxic Spikes (`TOXIC_SPIKES`) | Poison |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM44 | Rest (`REST`) | Psychic |
| TM47 | Explosion (`EXPLOSION`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Acid Armor, Flash Cannon, Metal Sound, Poison Gas, Toxic Spikes; TM/HM: Rage, Thunder, Thunderbolt.

#### #110 — Weezing

**Tipagem** — Poison  
**Linhagem** — Koffing → Weezing  
**Primeira captura possível** — evoluir Koffing (LEVEL, 35, WEEZING); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Smog (`SMOG`) | Poison |
| 1 | Sludge (`SLUDGE`) | Poison |
| 35 | Metal Sound (`METAL_SOUND`) | Steel |
| 39 | Smokescreen (`SMOKESCREEN`) | Normal |
| 43 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| 49 | Haze (`HAZE`) | Ice |
| 53 | Explosion (`EXPLOSION`) | Normal |
| 57 | Flash Cannon (`FLASH_CANNON`) | Steel |
| 61 | Toxic Spikes (`TOXIC_SPIKES`) | Poison |
| 65 | Sonic Boom (`SONICBOOM`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM44 | Rest (`REST`) | Psychic |
| TM47 | Explosion (`EXPLOSION`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Flash Cannon, Metal Sound, Sonic Boom, Toxic Spikes; TM/HM: Rage, Thunder, Thunderbolt.

#### #111 — Rhyhorn

**Tipagem** — Ground / Rock  
**Linhagem** — Rhyhorn → Rhydon  
**Primeira captura possível** — Safari Zone Center, nível 20, caminhada; entrada paga na Safari Zone; acesso por Fuchsia.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Horn Attack (`HORN_ATTACK`) | Normal |
| 22 | Rock Polish (`ROCK_POLISH`) | Rock |
| 26 | Sandstorm (`SANDSTORM`) | Rock |
| 30 | Stomp (`STOMP`) | Normal |
| 35 | Tail Whip (`TAIL_WHIP`) | Normal |
| 40 | Fury Attack (`FURY_ATTACK`) | Normal |
| 45 | Horn Drill (`HORN_DRILL`) | Normal |
| 50 | Leer (`LEER`) | Normal |
| 55 | Take Down (`TAKE_DOWN`) | Normal |
| 59 | Iron Head (`IRON_HEAD`) | Steel |
| 63 | Meteor Mash (`METEOR_MASH`) | Steel |
| 67 | Rock Throw (`ROCK_THROW`) | Rock |
| 71 | Rock Blast (`ROCK_BLAST`) | Rock |
| 75 | Bone Club (`BONE_CLUB`) | Ground |
| 79 | Mud Sport (`MUD_SPORT`) | Ground |
| 83 | Bulldoze (`BULLDOZE`) | Ground |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM54 | Rock Tomb (`ROCK_TOMB`) | Rock |
| TM55 | Bulldoze (`BULLDOZE`) | Ground |
| TM59 | Iron Head (`IRON_HEAD`) | Steel |
| TM66 | Rock Blast (`ROCK_BLAST`) | Rock |
| TM67 | Earth Power (`EARTH_POWER`) | Ground |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Horn Drill (`HORN_DRILL`) | Normal | TUT05 |
| Meteor Mash (`METEOR_MASH`) | Steel | TUT23 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Bone Club, Bulldoze, Iron Head, Meteor Mash, Mud Sport, Rock Blast, Rock Polish, Rock Throw, Sandstorm; TM/HM: Dig, Fissure, Horn Drill, Iron Head, Rage, Take Down, Thunder, Thunderbolt; tutor: Meteor Mash.

#### #112 — Rhydon

**Tipagem** — Ground / Rock  
**Linhagem** — Rhyhorn → Rhydon  
**Primeira captura possível** — evoluir Rhyhorn (LEVEL, 42, RHYDON); captura direta também em Cerulean Cave 2F, nível 58, caminhada; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Horn Attack (`HORN_ATTACK`) | Normal |
| 1 | Stomp (`STOMP`) | Normal |
| 1 | Tail Whip (`TAIL_WHIP`) | Normal |
| 1 | Fury Attack (`FURY_ATTACK`) | Normal |
| 42 | Iron Head (`IRON_HEAD`) | Steel |
| 48 | Horn Drill (`HORN_DRILL`) | Normal |
| 55 | Leer (`LEER`) | Normal |
| 59 | Sandstorm (`SANDSTORM`) | Rock |
| 64 | Take Down (`TAKE_DOWN`) | Normal |
| 68 | Rock Blast (`ROCK_BLAST`) | Rock |
| 72 | Mud Sport (`MUD_SPORT`) | Ground |
| 76 | Bulldoze (`BULLDOZE`) | Ground |
| 80 | Rock Polish (`ROCK_POLISH`) | Rock |
| 84 | Meteor Mash (`METEOR_MASH`) | Steel |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM16 | Pay Day (`PAY_DAY`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM54 | Rock Tomb (`ROCK_TOMB`) | Rock |
| TM55 | Bulldoze (`BULLDOZE`) | Ground |
| TM59 | Iron Head (`IRON_HEAD`) | Steel |
| TM66 | Rock Blast (`ROCK_BLAST`) | Rock |
| TM67 | Earth Power (`EARTH_POWER`) | Ground |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Horn Drill (`HORN_DRILL`) | Normal | TUT05 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Meteor Mash (`METEOR_MASH`) | Steel | TUT23 |
| Pay Day (`PAY_DAY`) | Normal | TUT02 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Bulldoze, Iron Head, Meteor Mash, Mud Sport, Rock Blast, Rock Polish, Sandstorm; TM/HM: Blizzard, Bubble Beam, Counter, Dig, Fissure, Horn Drill, Iron Head, Mega Kick, Mega Punch, Pay Day, Rage, Seismic Toss, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Meteor Mash.

#### #113 — Chansey

**Tipagem** — Normal  
**Linhagem** — Chansey  
**Primeira captura possível** — Safari Zone Center, nível 7, caminhada; entrada paga na Safari Zone; acesso por Fuchsia.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Pound (`POUND`) | Normal |
| 1 | Tail Whip (`TAIL_WHIP`) | Normal |
| 12 | Double Slap (`DOUBLESLAP`) | Fairy |
| 24 | Sing (`SING`) | Normal |
| 30 | Growl (`GROWL`) | Normal |
| 38 | Minimize (`MINIMIZE`) | Normal |
| 44 | Defense Curl (`DEFENSE_CURL`) | Normal |
| 48 | Light Screen (`LIGHT_SCREEN`) | Psychic |
| 54 | Double Edge (`DOUBLE_EDGE`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| HM05 | Flash (`FLASH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM37 | Egg Bomb (`EGG_BOMB`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM41 | Soft-Boiled (`SOFTBOILED`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — TM/HM: Blizzard, Bubble Beam, Counter, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down, Thunder, Thunderbolt, Water Gun.

#### #114 — Tangela

**Tipagem** — Grass  
**Linhagem** — Tangela  
**Primeira captura possível** — Safari Zone Center, nível 22, caminhada; entrada paga na Safari Zone; acesso por Fuchsia.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Constrict (`CONSTRICT`) | Normal |
| 24 | Bind (`BIND`) | Normal |
| 27 | Absorb (`ABSORB`) | Grass |
| 28 | Cotton Spore (`COTTON_SPORE`) | Grass |
| 29 | Vine Whip (`VINE_WHIP`) | Grass |
| 32 | Poisonpowder (`POISONPOWDER`) | Poison |
| 36 | Stun Spore (`STUN_SPORE`) | Grass |
| 39 | Sleep Powder (`SLEEP_POWDER`) | Grass |
| 45 | Slam (`SLAM`) | Normal |
| 48 | Growth (`GROWTH`) | Normal |
| 52 | Energy Ball (`ENERGY_BALL`) | Grass |
| 56 | Leaf Blade (`LEAF_BLADE`) | Grass |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Energy Ball, Leaf Blade; TM/HM: Rage, Take Down.

#### #115 — Kangaskhan

**Tipagem** — Normal  
**Linhagem** — Kangaskhan  
**Primeira captura possível** — Safari Zone North, nível 28, caminhada; entrada paga na Safari Zone; acesso por Fuchsia.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Comet Punch (`COMET_PUNCH`) | Normal |
| 1 | Rage (`RAGE`) | Normal |
| 26 | Bite (`BITE`) | Dark |
| 31 | Tail Whip (`TAIL_WHIP`) | Normal |
| 36 | Mega Punch (`MEGA_PUNCH`) | Normal |
| 41 | Leer (`LEER`) | Normal |
| 46 | Dizzy Punch (`DIZZY_PUNCH`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — TM/HM: Blizzard, Bubble Beam, Counter, Fissure, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down, Thunder, Thunderbolt, Water Gun.

#### #116 — Horsea

**Tipagem** — Water  
**Linhagem** — Horsea → Seadra  
**Primeira captura possível** — Route 11, nível 5, Super Rod; obter a vara correspondente.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Bubble (`BUBBLE`) | Water |
| 11 | Pin Missile (`PIN_MISSILE`) | Bug |
| 15 | Scald (`SCALD`) | Water |
| 19 | Smokescreen (`SMOKESCREEN`) | Normal |
| 24 | Leer (`LEER`) | Normal |
| 30 | Water Gun (`WATER_GUN`) | Water |
| 37 | Agility (`AGILITY`) | Psychic |
| 41 | Waterfall (`WATERFALL`) | Water |
| 45 | Hydro Pump (`HYDRO_PUMP`) | Water |
| 49 | Barrage (`BARRAGE`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Barrage, Pin Missile, Scald, Waterfall; TM/HM: Blizzard, Bubble Beam, Rage, Take Down, Water Gun.

#### #117 — Seadra

**Tipagem** — Water  
**Linhagem** — Horsea → Seadra  
**Primeira captura possível** — evoluir Horsea (LEVEL, 32, SEADRA); captura direta também em Route 13, nível 20, Super Rod; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Bubble (`BUBBLE`) | Water |
| 1 | Smokescreen (`SMOKESCREEN`) | Normal |
| 24 | Leer (`LEER`) | Normal |
| 30 | Water Gun (`WATER_GUN`) | Water |
| 34 | Scald (`SCALD`) | Water |
| 41 | Agility (`AGILITY`) | Psychic |
| 45 | Spike Cannon (`SPIKE_CANNON`) | Normal |
| 52 | Hydro Pump (`HYDRO_PUMP`) | Water |
| 56 | Crabhammer (`CRABHAMMER`) | Water |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Crabhammer, Scald, Spike Cannon; TM/HM: Blizzard, Bubble Beam, Rage, Take Down, Water Gun.

#### #118 — Goldeen

**Tipagem** — Water  
**Linhagem** — Goldeen → Seaking  
**Primeira captura possível** — Pallet Town, nível 10, Good Rod; obter a vara correspondente.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Peck (`PECK`) | Flying |
| 1 | Tail Whip (`TAIL_WHIP`) | Normal |
| 15 | Scald (`SCALD`) | Water |
| 19 | Supersonic (`SUPERSONIC`) | Normal |
| 24 | Horn Attack (`HORN_ATTACK`) | Normal |
| 30 | Fury Attack (`FURY_ATTACK`) | Normal |
| 37 | Waterfall (`WATERFALL`) | Water |
| 45 | Horn Drill (`HORN_DRILL`) | Normal |
| 54 | Agility (`AGILITY`) | Psychic |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Horn Drill (`HORN_DRILL`) | Normal | TUT05 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Scald; TM/HM: Blizzard, Bubble Beam, Horn Drill, Rage, Take Down, Water Gun.

#### #119 — Seaking

**Tipagem** — Water  
**Linhagem** — Goldeen → Seaking  
**Primeira captura possível** — evoluir Goldeen (LEVEL, 33, SEAKING); captura direta também em Route 24, nível 30, Super Rod; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Peck (`PECK`) | Flying |
| 1 | Tail Whip (`TAIL_WHIP`) | Normal |
| 1 | Supersonic (`SUPERSONIC`) | Normal |
| 24 | Horn Attack (`HORN_ATTACK`) | Normal |
| 30 | Fury Attack (`FURY_ATTACK`) | Normal |
| 34 | Scald (`SCALD`) | Water |
| 39 | Waterfall (`WATERFALL`) | Water |
| 48 | Horn Drill (`HORN_DRILL`) | Normal |
| 54 | Agility (`AGILITY`) | Psychic |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Horn Drill (`HORN_DRILL`) | Normal | TUT05 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Scald; TM/HM: Blizzard, Bubble Beam, Horn Drill, Rage, Take Down, Water Gun.

#### #120 — Staryu

**Tipagem** — Water  
**Linhagem** — Staryu → Starmie  
**Primeira captura possível** — Pallet Town, nível 5, Super Rod; obter a vara correspondente.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 13 | Flash Cannon (`FLASH_CANNON`) | Steel |
| 17 | Water Gun (`WATER_GUN`) | Water |
| 22 | Harden (`HARDEN`) | Normal |
| 27 | Recover (`RECOVER`) | Normal |
| 32 | Swift (`SWIFT`) | Normal |
| 37 | Minimize (`MINIMIZE`) | Normal |
| 42 | Light Screen (`LIGHT_SCREEN`) | Psychic |
| 47 | Hydro Pump (`HYDRO_PUMP`) | Water |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM05 | Flash (`FLASH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Flash Cannon; TM/HM: Blizzard, Bubble Beam, Rage, Take Down, Thunder, Thunderbolt, Water Gun.

#### #121 — Starmie

**Tipagem** — Water / Psychic  
**Linhagem** — Staryu → Starmie  
**Primeira captura possível** — evoluir Staryu (ITEM, WATER_STONE, 1, STARMIE); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Water Gun (`WATER_GUN`) | Water |
| 1 | Harden (`HARDEN`) | Normal |
| 28 | Power Gem (`POWER_GEM`) | Rock |
| 32 | Flash Cannon (`FLASH_CANNON`) | Steel |
| 36 | Calm Mind (`CALM_MIND`) | Psychic |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM05 | Flash (`FLASH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Flash Cannon (`FLASH_CANNON`) | Steel | TUT22 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Calm Mind, Flash Cannon; TM/HM: Blizzard, Bubble Beam, Rage, Take Down, Thunder, Thunderbolt, Water Gun.

#### #122 — Mr. Mime

**Tipagem** — Psychic / Fairy  
**Linhagem** — Mr. Mime  
**Primeira captura possível** — Route 2, nível 5, proposta V1, caminhada.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Confusion (`CONFUSION`) | Psychic |
| 1 | Barrier (`BARRIER`) | Psychic |
| 11 | Zen Headbutt (`ZEN_HEADBUTT`) | Psychic |
| 19 | Extrasensory (`EXTRASENSORY`) | Psychic |
| 23 | Light Screen (`LIGHT_SCREEN`) | Psychic |
| 27 | Calm Mind (`CALM_MIND`) | Psychic |
| 31 | Double Slap (`DOUBLESLAP`) | Fairy |
| 35 | Play Rough (`PLAY_ROUGH`) | Fairy |
| 39 | Meditate (`MEDITATE`) | Psychic |
| 43 | Dazzling Gleam (`DAZZLING_GLEAM`) | Fairy |
| 47 | Substitute (`SUBSTITUTE`) | Normal |
| 51 | Draining Kiss (`DRAINING_KISS`) | Fairy |
| 55 | Kinesis (`KINESIS`) | Psychic |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM05 | Flash (`FLASH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Calm Mind, Dazzling Gleam, Draining Kiss, Extrasensory, Kinesis, Play Rough, Zen Headbutt; TM/HM: Counter, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down, Thunder, Thunderbolt.

#### #123 — Scyther

**Tipagem** — Bug / Flying  
**Linhagem** — Scyther  
**Primeira captura possível** — Safari Zone East, nível 15, caminhada; entrada paga na Safari Zone; acesso por Fuchsia.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Quick Attack (`QUICK_ATTACK`) | Normal |
| 17 | Leer (`LEER`) | Normal |
| 20 | Focus Energy (`FOCUS_ENERGY`) | Normal |
| 24 | Double Team (`DOUBLE_TEAM`) | Normal |
| 28 | Steel Wing (`STEEL_WING`) | Steel |
| 29 | Slash (`SLASH`) | Normal |
| 35 | Swords Dance (`SWORDS_DANCE`) | Normal |
| 42 | Agility (`AGILITY`) | Psychic |
| 46 | Bug Bite (`BUG_BITE`) | Bug |
| 50 | Wing Attack (`WING_ATTACK`) | Flying |
| 54 | Shadow Claw (`SHADOW_CLAW`) | Ghost |
| 58 | Metal Claw (`METAL_CLAW`) | Steel |
| 62 | Night Slash (`NIGHT_SLASH`) | Dark |
| 66 | Guillotine (`GUILLOTINE`) | Normal |
| 70 | X Scissor (`X_SCISSOR`) | Bug |
| 74 | Aerial Ace (`AERIAL_ACE`) | Flying |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM60 | Shadow Claw (`SHADOW_CLAW`) | Ghost |
| TM61 | X Scissor (`X_SCISSOR`) | Bug |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Night Slash (`NIGHT_SLASH`) | Dark | TUT39 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Aerial Ace, Bug Bite, Guillotine, Metal Claw, Night Slash, Shadow Claw, X Scissor; TM/HM: Rage, Shadow Claw, Take Down.

#### #124 — Jynx

**Tipagem** — Ice / Psychic  
**Linhagem** — Jynx  
**Primeira captura possível** — Route 8, nível 20, proposta V1, caminhada.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Pound (`POUND`) | Normal |
| 1 | Lovely Kiss (`LOVELY_KISS`) | Normal |
| 18 | Lick (`LICK`) | Ghost |
| 23 | Double Slap (`DOUBLESLAP`) | Fairy |
| 27 | Ice Shard (`ICE_SHARD`) | Ice |
| 31 | Ice Punch (`ICE_PUNCH`) | Ice |
| 35 | Hail (`HAIL`) | Ice |
| 39 | Body Slam (`BODY_SLAM`) | Normal |
| 43 | Zen Headbutt (`ZEN_HEADBUTT`) | Psychic |
| 47 | Thrash (`THRASH`) | Normal |
| 51 | Extrasensory (`EXTRASENSORY`) | Psychic |
| 58 | Blizzard (`BLIZZARD`) | Ice |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM58 | Icy Wind (`ICY_WIND`) | Ice |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Extrasensory, Hail, Ice Shard, Zen Headbutt; TM/HM: Blizzard, Bubble Beam, Counter, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down, Water Gun.

#### #125 — Electabuzz

**Tipagem** — Electric  
**Linhagem** — Electabuzz  
**Primeira captura possível** — Route 10, nível 18, proposta V1, caminhada.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Quick Attack (`QUICK_ATTACK`) | Normal |
| 1 | Leer (`LEER`) | Normal |
| 18 | Thunder Fang (`THUNDER_FANG`) | Electric |
| 22 | Charge (`CHARGE`) | Electric |
| 26 | Discharge (`DISCHARGE`) | Electric |
| 34 | Thundershock (`THUNDERSHOCK`) | Electric |
| 37 | Screech (`SCREECH`) | Normal |
| 42 | Thunder Punch (`THUNDERPUNCH`) | Electric |
| 49 | Light Screen (`LIGHT_SCREEN`) | Psychic |
| 54 | Thunder (`THUNDER`) | Electric |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| HM05 | Flash (`FLASH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM64 | Discharge (`DISCHARGE`) | Electric |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Charge, Discharge, Thunder Fang; TM/HM: Counter, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down, Thunder, Thunderbolt.

#### #126 — Magmar

**Tipagem** — Fire  
**Linhagem** — Magmar  
**Primeira captura possível** — Route 17, nível 27, proposta V1, caminhada.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Ember (`EMBER`) | Fire |
| 27 | Will-O-Wisp (`WILL_O_WISP`) | Fire |
| 31 | Heat Wave (`HEAT_WAVE`) | Fire |
| 36 | Leer (`LEER`) | Normal |
| 39 | Confuse Ray (`CONFUSE_RAY`) | Ghost |
| 43 | Fire Punch (`FIRE_PUNCH`) | Fire |
| 48 | Smokescreen (`SMOKESCREEN`) | Normal |
| 52 | Smog (`SMOG`) | Poison |
| 55 | Flamethrower (`FLAMETHROWER`) | Fire |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM65 | Heat Wave (`HEAT_WAVE`) | Fire |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Counter (`COUNTER`) | Fighting | TUT10 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Heat Wave, Will-O-Wisp; TM/HM: Counter, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down.

#### #127 — Pinsir

**Tipagem** — Bug  
**Linhagem** — Pinsir  
**Primeira captura possível** — Safari Zone North, nível 15, caminhada; entrada paga na Safari Zone; acesso por Fuchsia.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Vice Grip (`VICEGRIP`) | Steel |
| 17 | X Scissor (`X_SCISSOR`) | Bug |
| 21 | Bind (`BIND`) | Normal |
| 25 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| 30 | Guillotine (`GUILLOTINE`) | Normal |
| 36 | Focus Energy (`FOCUS_ENERGY`) | Normal |
| 43 | Harden (`HARDEN`) | Normal |
| 49 | Slash (`SLASH`) | Normal |
| 54 | Swords Dance (`SWORDS_DANCE`) | Normal |
| 58 | Bug Bite (`BUG_BITE`) | Bug |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM61 | X Scissor (`X_SCISSOR`) | Bug |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Bug Bite (`BUG_BITE`) | Bug | TUT20 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Bug Bite, X Scissor; TM/HM: Rage, Seismic Toss, Take Down.

#### #128 — Tauros

**Tipagem** — Normal  
**Linhagem** — Tauros  
**Primeira captura possível** — Safari Zone East, nível 21, caminhada; entrada paga na Safari Zone; acesso por Fuchsia.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 21 | Stomp (`STOMP`) | Normal |
| 28 | Tail Whip (`TAIL_WHIP`) | Normal |
| 35 | Leer (`LEER`) | Normal |
| 44 | Rage (`RAGE`) | Normal |
| 51 | Take Down (`TAKE_DOWN`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Horn Drill (`HORN_DRILL`) | Normal | TUT05 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — TM/HM: Blizzard, Fissure, Horn Drill, Rage, Take Down, Thunder, Thunderbolt.

#### #129 — Magikarp

**Tipagem** — Water  
**Linhagem** — Magikarp → Gyarados  
**Primeira captura possível** — Mt. Moon Pokémon Center, nível 5, compra do vendedor.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Splash (`SPLASH`) | Normal |
| 15 | Tackle (`TACKLE`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
Nenhum

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
Nenhum

#### #130 — Gyarados

**Tipagem** — Water / Flying  
**Linhagem** — Magikarp → Gyarados  
**Primeira captura possível** — evoluir Magikarp (LEVEL, 20, GYARADOS); captura direta também em Fuchsia City, nível 15, Super Rod; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 20 | Bite (`BITE`) | Dark |
| 25 | Dragon Rage (`DRAGON_RAGE`) | Dragon |
| 32 | Leer (`LEER`) | Normal |
| 36 | Dragon Dance (`DRAGON_DANCE`) | Dragon |
| 41 | Hydro Pump (`HYDRO_PUMP`) | Water |
| 45 | Dragon Pulse (`DRAGON_PULSE`) | Dragon |
| 52 | Hyper Beam (`HYPER_BEAM`) | Normal |
| 56 | Dragon Claw (`DRAGON_CLAW`) | Dragon |
| 60 | Scald (`SCALD`) | Water |
| 64 | Rain Dance (`RAIN_DANCE`) | Water |
| 68 | Dragon Breath (`DRAGON_BREATH`) | Dragon |
| 72 | Twister (`TWISTER`) | Dragon |
| 76 | Outrage (`OUTRAGE`) | Dragon |
| 80 | Dragon Tail (`DRAGON_TAIL`) | Dragon |
| 84 | Crunch (`CRUNCH`) | Dark |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM23 | Dragon Rage (`DRAGON_RAGE`) | Dragon |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |
| TM62 | Facade (`FACADE`) | Normal |
| TM63 | Dragon Pulse (`DRAGON_PULSE`) | Dragon |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Dragon Dance (`DRAGON_DANCE`) | Dragon | TUT30 |
| Dragon Rage (`DRAGON_RAGE`) | Dragon | TUT12 |
| Outrage (`OUTRAGE`) | Dragon | TUT33 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Crunch, Dragon Breath, Dragon Claw, Dragon Dance, Dragon Pulse, Dragon Tail, Outrage, Rain Dance, Scald, Twister; TM/HM: Blizzard, Bubble Beam, Dragon Pulse, Dragon Rage, Rage, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Outrage.

#### #131 — Lapras

**Tipagem** — Water / Ice  
**Linhagem** — Lapras  
**Primeira captura possível** — Silph Co., nível 15, presente após rival.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Water Gun (`WATER_GUN`) | Water |
| 1 | Growl (`GROWL`) | Normal |
| 16 | Sing (`SING`) | Normal |
| 20 | Mist (`MIST`) | Ice |
| 25 | Body Slam (`BODY_SLAM`) | Normal |
| 31 | Confuse Ray (`CONFUSE_RAY`) | Ghost |
| 38 | Ice Beam (`ICE_BEAM`) | Ice |
| 42 | Icy Wind (`ICY_WIND`) | Ice |
| 46 | Hydro Pump (`HYDRO_PUMP`) | Water |
| 50 | Hail (`HAIL`) | Ice |
| 54 | Rain Dance (`RAIN_DANCE`) | Water |
| 58 | Scald (`SCALD`) | Water |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM23 | Dragon Rage (`DRAGON_RAGE`) | Dragon |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |
| TM58 | Icy Wind (`ICY_WIND`) | Ice |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Dragon Rage (`DRAGON_RAGE`) | Dragon | TUT12 |
| Horn Drill (`HORN_DRILL`) | Normal | TUT05 |
| Ice Shard (`ICE_SHARD`) | Ice | TUT27 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Hail, Icy Wind, Rain Dance, Scald; TM/HM: Blizzard, Bubble Beam, Dragon Rage, Horn Drill, Rage, Take Down, Thunder, Thunderbolt, Water Gun.

#### #132 — Ditto

**Tipagem** — Normal  
**Linhagem** — Ditto  
**Primeira captura possível** — Pokémon Mansion B1F, nível 12, caminhada; acesso à área pela campanha; método conforme tabela de origem.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Transform (`TRANSFORM`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
Nenhum

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
Nenhum

#### #133 — Eevee

**Tipagem** — Normal  
**Linhagem** — Eevee → (Vaporeon / Jolteon / Flareon)  
**Primeira captura possível** — Celadon City, nível 25, presente na mansão.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Tail Whip (`TAIL_WHIP`) | Normal |
| 8 | Sand Attack (`SAND_ATTACK`) | Normal |
| 16 | Growl (`GROWL`) | Normal |
| 23 | Quick Attack (`QUICK_ATTACK`) | Normal |
| 30 | Bite (`BITE`) | Dark |
| 36 | Focus Energy (`FOCUS_ENERGY`) | Normal |
| 42 | Take Down (`TAKE_DOWN`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — TM/HM: Rage, Take Down.

#### #134 — Vaporeon

**Tipagem** — Water  
**Linhagem** — Eevee → (Vaporeon / Jolteon / Flareon)  
**Primeira captura possível** — evoluir Eevee (ITEM, WATER_STONE, 1, VAPOREON); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Tail Whip (`TAIL_WHIP`) | Normal |
| 1 | Quick Attack (`QUICK_ATTACK`) | Normal |
| 1 | Water Gun (`WATER_GUN`) | Water |
| 8 | Sand Attack (`SAND_ATTACK`) | Normal |
| 30 | Bite (`BITE`) | Dark |
| 36 | Aurora Beam (`AURORA_BEAM`) | Ice |
| 42 | Haze (`HAZE`) | Ice |
| 42 | Mist (`MIST`) | Ice |
| 47 | Acid Armor (`ACID_ARMOR`) | Poison |
| 52 | Hydro Pump (`HYDRO_PUMP`) | Water |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — TM/HM: Blizzard, Bubble Beam, Rage, Take Down, Water Gun.

#### #135 — Jolteon

**Tipagem** — Electric  
**Linhagem** — Eevee → (Vaporeon / Jolteon / Flareon)  
**Primeira captura possível** — evoluir Eevee (ITEM, THUNDER_STONE, 1, JOLTEON); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Tail Whip (`TAIL_WHIP`) | Normal |
| 1 | Quick Attack (`QUICK_ATTACK`) | Normal |
| 1 | Thundershock (`THUNDERSHOCK`) | Electric |
| 8 | Sand Attack (`SAND_ATTACK`) | Normal |
| 12 | Discharge (`DISCHARGE`) | Electric |
| 30 | Double Kick (`DOUBLE_KICK`) | Fighting |
| 36 | Pin Missile (`PIN_MISSILE`) | Bug |
| 42 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| 47 | Agility (`AGILITY`) | Psychic |
| 52 | Thunder (`THUNDER`) | Electric |
| 56 | Charge (`CHARGE`) | Electric |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM05 | Flash (`FLASH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM64 | Discharge (`DISCHARGE`) | Electric |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Charge, Discharge; TM/HM: Rage, Take Down, Thunder, Thunderbolt.

#### #136 — Flareon

**Tipagem** — Fire  
**Linhagem** — Eevee → (Vaporeon / Jolteon / Flareon)  
**Primeira captura possível** — evoluir Eevee (ITEM, FIRE_STONE, 1, FLAREON); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Tail Whip (`TAIL_WHIP`) | Normal |
| 1 | Quick Attack (`QUICK_ATTACK`) | Normal |
| 1 | Ember (`EMBER`) | Fire |
| 8 | Sand Attack (`SAND_ATTACK`) | Normal |
| 12 | Heat Wave (`HEAT_WAVE`) | Fire |
| 30 | Bite (`BITE`) | Dark |
| 36 | Fire Spin (`FIRE_SPIN`) | Fire |
| 42 | Smog (`SMOG`) | Poison |
| 47 | Leer (`LEER`) | Normal |
| 52 | Flamethrower (`FLAMETHROWER`) | Fire |
| 56 | Will-O-Wisp (`WILL_O_WISP`) | Fire |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM65 | Heat Wave (`HEAT_WAVE`) | Fire |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Heat Wave, Will-O-Wisp; TM/HM: Rage, Take Down.

#### #137 — Porygon

**Tipagem** — Normal  
**Linhagem** — Porygon  
**Primeira captura possível** — Route 7, nível 20, encontro a pé. O Game Corner de Celadon também oferece Porygon no nível 26.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Sharpen (`SHARPEN`) | Normal |
| 1 | Conversion (`CONVERSION`) | Normal |
| 23 | Psybeam (`PSYBEAM`) | Psychic |
| 28 | Recover (`RECOVER`) | Normal |
| 35 | Agility (`AGILITY`) | Psychic |
| 42 | Tri Attack (`TRI_ATTACK`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM05 | Flash (`FLASH`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — TM/HM: Blizzard, Rage, Take Down, Thunder, Thunderbolt.

#### #138 — Omanyte

**Tipagem** — Rock / Water  
**Linhagem** — Omanyte → Omastar  
**Primeira captura possível** — Cinnabar Island, nível 30, reviver Helix Fossil.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Water Gun (`WATER_GUN`) | Water |
| 1 | Withdraw (`WITHDRAW`) | Water |
| 30 | Clamp (`CLAMP`) | Water |
| 34 | Horn Attack (`HORN_ATTACK`) | Normal |
| 39 | Leer (`LEER`) | Normal |
| 46 | Spike Cannon (`SPIKE_CANNON`) | Normal |
| 53 | Hydro Pump (`HYDRO_PUMP`) | Water |
| 57 | Stone Edge (`STONE_EDGE`) | Rock |
| 61 | Power Gem (`POWER_GEM`) | Rock |
| 65 | Rock Tomb (`ROCK_TOMB`) | Rock |
| 69 | Rock Polish (`ROCK_POLISH`) | Rock |
| 73 | Sandstorm (`SANDSTORM`) | Rock |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM54 | Rock Tomb (`ROCK_TOMB`) | Rock |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |
| TM66 | Rock Blast (`ROCK_BLAST`) | Rock |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Clamp, Power Gem, Rock Polish, Rock Tomb, Sandstorm, Stone Edge; TM/HM: Blizzard, Bubble Beam, Rage, Take Down, Water Gun.

#### #139 — Omastar

**Tipagem** — Rock / Water  
**Linhagem** — Omanyte → Omastar  
**Primeira captura possível** — evoluir Omanyte (LEVEL, 40, OMASTAR); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Water Gun (`WATER_GUN`) | Water |
| 1 | Withdraw (`WITHDRAW`) | Water |
| 1 | Horn Attack (`HORN_ATTACK`) | Normal |
| 39 | Leer (`LEER`) | Normal |
| 44 | Spike Cannon (`SPIKE_CANNON`) | Normal |
| 49 | Hydro Pump (`HYDRO_PUMP`) | Water |
| 53 | Sandstorm (`SANDSTORM`) | Rock |
| 57 | Stone Edge (`STONE_EDGE`) | Rock |
| 61 | Rock Polish (`ROCK_POLISH`) | Rock |
| 65 | Power Gem (`POWER_GEM`) | Rock |
| 69 | Rock Tomb (`ROCK_TOMB`) | Rock |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM54 | Rock Tomb (`ROCK_TOMB`) | Rock |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |
| TM66 | Rock Blast (`ROCK_BLAST`) | Rock |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Horn Drill (`HORN_DRILL`) | Normal | TUT05 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Power Gem, Rock Polish, Rock Tomb, Sandstorm, Stone Edge; TM/HM: Blizzard, Bubble Beam, Horn Drill, Rage, Seismic Toss, Take Down, Water Gun.

#### #140 — Kabuto

**Tipagem** — Rock / Water  
**Linhagem** — Kabuto → Kabutops  
**Primeira captura possível** — Cinnabar Island, nível 30, reviver Dome Fossil.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Scratch (`SCRATCH`) | Normal |
| 1 | Harden (`HARDEN`) | Normal |
| 30 | Iron Defense (`IRON_DEFENSE`) | Steel |
| 34 | Absorb (`ABSORB`) | Grass |
| 39 | Slash (`SLASH`) | Normal |
| 44 | Leer (`LEER`) | Normal |
| 49 | Hydro Pump (`HYDRO_PUMP`) | Water |
| 53 | Metal Claw (`METAL_CLAW`) | Steel |
| 57 | Night Slash (`NIGHT_SLASH`) | Dark |
| 61 | Crabhammer (`CRABHAMMER`) | Water |
| 65 | Bonemerang (`BONEMERANG`) | Ground |
| 69 | Stone Edge (`STONE_EDGE`) | Rock |
| 73 | Power Gem (`POWER_GEM`) | Rock |
| 77 | Rock Tomb (`ROCK_TOMB`) | Rock |
| 81 | Rock Polish (`ROCK_POLISH`) | Rock |
| 85 | X Scissor (`X_SCISSOR`) | Bug |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM54 | Rock Tomb (`ROCK_TOMB`) | Rock |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |
| TM61 | X Scissor (`X_SCISSOR`) | Bug |
| TM66 | Rock Blast (`ROCK_BLAST`) | Rock |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Bonemerang, Crabhammer, Iron Defense, Metal Claw, Night Slash, Power Gem, Rock Polish, Rock Tomb, Stone Edge, X Scissor; TM/HM: Blizzard, Bubble Beam, Rage, Take Down, Water Gun, X Scissor.

#### #141 — Kabutops

**Tipagem** — Rock / Water  
**Linhagem** — Kabuto → Kabutops  
**Primeira captura possível** — evoluir Kabuto (LEVEL, 40, KABUTOPS); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Scratch (`SCRATCH`) | Normal |
| 1 | Harden (`HARDEN`) | Normal |
| 1 | Absorb (`ABSORB`) | Grass |
| 28 | Metal Claw (`METAL_CLAW`) | Steel |
| 39 | Slash (`SLASH`) | Normal |
| 46 | Leer (`LEER`) | Normal |
| 53 | Hydro Pump (`HYDRO_PUMP`) | Water |
| 57 | X Scissor (`X_SCISSOR`) | Bug |
| 61 | Stone Edge (`STONE_EDGE`) | Rock |
| 65 | Rock Polish (`ROCK_POLISH`) | Rock |
| 69 | Power Gem (`POWER_GEM`) | Rock |
| 73 | Rock Tomb (`ROCK_TOMB`) | Rock |
| 77 | Iron Defense (`IRON_DEFENSE`) | Steel |
| 81 | Night Slash (`NIGHT_SLASH`) | Dark |
| 85 | Sharpen (`SHARPEN`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| HM03 | Surf (`SURF`) | Water |
| TM02 | Razor Wind (`RAZOR_WIND`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM54 | Rock Tomb (`ROCK_TOMB`) | Rock |
| TM56 | Aqua Tail (`AQUA_TAIL`) | Water |
| TM57 | Scald (`SCALD`) | Water |
| TM61 | X Scissor (`X_SCISSOR`) | Bug |
| TM66 | Rock Blast (`ROCK_BLAST`) | Rock |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Rage (`RAGE`) | Normal | TUT17 |
| Razor Wind (`RAZOR_WIND`) | Normal | TUT03 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Iron Defense, Night Slash, Power Gem, Rock Polish, Rock Tomb, Sharpen, Stone Edge, X Scissor; TM/HM: Blizzard, Bubble Beam, Mega Kick, Rage, Razor Wind, Seismic Toss, Take Down, Water Gun, X Scissor.

#### #142 — Aerodactyl

**Tipagem** — Rock / Flying  
**Linhagem** — Aerodactyl  
**Primeira captura possível** — Cinnabar Island, nível 30, reviver Old Amber.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Wing Attack (`WING_ATTACK`) | Flying |
| 1 | Agility (`AGILITY`) | Psychic |
| 28 | Stone Edge (`STONE_EDGE`) | Rock |
| 33 | Supersonic (`SUPERSONIC`) | Normal |
| 38 | Bite (`BITE`) | Dark |
| 45 | Take Down (`TAKE_DOWN`) | Normal |
| 49 | Rock Blast (`ROCK_BLAST`) | Rock |
| 54 | Hyper Beam (`HYPER_BEAM`) | Normal |
| 58 | Sandstorm (`SANDSTORM`) | Rock |
| 62 | Steel Wing (`STEEL_WING`) | Steel |
| 66 | Power Gem (`POWER_GEM`) | Rock |
| 70 | Dragon Claw (`DRAGON_CLAW`) | Dragon |
| 74 | Aerial Ace (`AERIAL_ACE`) | Flying |
| 78 | Air Cutter (`AIR_CUTTER`) | Flying |
| 82 | Rock Tomb (`ROCK_TOMB`) | Rock |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM02 | Fly (`FLY`) | Flying |
| TM02 | Razor Wind (`RAZOR_WIND`) | Normal |
| TM04 | Whirlwind (`WHIRLWIND`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM23 | Dragon Rage (`DRAGON_RAGE`) | Dragon |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM39 | Swift (`SWIFT`) | Normal |
| TM43 | Sky Attack (`SKY_ATTACK`) | Flying |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM54 | Rock Tomb (`ROCK_TOMB`) | Rock |
| TM62 | Facade (`FACADE`) | Normal |
| TM66 | Rock Blast (`ROCK_BLAST`) | Rock |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Dragon Rage (`DRAGON_RAGE`) | Dragon | TUT12 |
| Rage (`RAGE`) | Normal | TUT17 |
| Razor Wind (`RAZOR_WIND`) | Normal | TUT03 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Aerial Ace, Air Cutter, Dragon Claw, Power Gem, Rock Blast, Rock Tomb, Sandstorm, Steel Wing; TM/HM: Dragon Rage, Rage, Razor Wind, Take Down.

#### #143 — Snorlax

**Tipagem** — Normal  
**Linhagem** — Snorlax  
**Primeira captura possível** — Route 12 ou 16, nível 30, Poké Flute.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Headbutt (`HEADBUTT`) | Normal |
| 1 | Amnesia (`AMNESIA`) | Psychic |
| 1 | Rest (`REST`) | Psychic |
| 35 | Body Slam (`BODY_SLAM`) | Normal |
| 41 | Harden (`HARDEN`) | Normal |
| 48 | Double Edge (`DOUBLE_EDGE`) | Normal |
| 56 | Hyper Beam (`HYPER_BEAM`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM16 | Pay Day (`PAY_DAY`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Pay Day (`PAY_DAY`) | Normal | TUT02 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — TM/HM: Blizzard, Bubble Beam, Counter, Fissure, Mega Kick, Mega Punch, Pay Day, Rage, Seismic Toss, Take Down, Thunder, Thunderbolt, Water Gun.

#### #144 — Articuno

**Tipagem** — Ice / Flying  
**Linhagem** — Articuno  
**Primeira captura possível** — Seafoam Islands B4F, nível 50, estático.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Peck (`PECK`) | Flying |
| 1 | Ice Beam (`ICE_BEAM`) | Ice |
| 51 | Blizzard (`BLIZZARD`) | Ice |
| 55 | Agility (`AGILITY`) | Psychic |
| 60 | Mist (`MIST`) | Ice |
| 64 | Icy Wind (`ICY_WIND`) | Ice |
| 68 | Ice Shard (`ICE_SHARD`) | Ice |
| 72 | Hail (`HAIL`) | Ice |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM02 | Fly (`FLY`) | Flying |
| TM02 | Razor Wind (`RAZOR_WIND`) | Normal |
| TM04 | Whirlwind (`WHIRLWIND`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM43 | Sky Attack (`SKY_ATTACK`) | Flying |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM58 | Icy Wind (`ICY_WIND`) | Ice |
| TM62 | Facade (`FACADE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Hail (`HAIL`) | Ice | TUT28 |
| Rage (`RAGE`) | Normal | TUT17 |
| Razor Wind (`RAZOR_WIND`) | Normal | TUT03 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Hail, Ice Shard, Icy Wind; TM/HM: Blizzard, Bubble Beam, Rage, Razor Wind, Take Down, Water Gun.

#### #145 — Zapdos

**Tipagem** — Electric / Flying  
**Linhagem** — Zapdos  
**Primeira captura possível** — Power Plant, nível 50, estático.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Thundershock (`THUNDERSHOCK`) | Electric |
| 1 | Drill Peck (`DRILL_PECK`) | Flying |
| 51 | Thunder (`THUNDER`) | Electric |
| 55 | Agility (`AGILITY`) | Psychic |
| 60 | Light Screen (`LIGHT_SCREEN`) | Psychic |
| 64 | Discharge (`DISCHARGE`) | Electric |
| 68 | Thunder Fang (`THUNDER_FANG`) | Electric |
| 72 | Charge (`CHARGE`) | Electric |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM02 | Fly (`FLY`) | Flying |
| HM05 | Flash (`FLASH`) | Normal |
| TM02 | Razor Wind (`RAZOR_WIND`) | Normal |
| TM04 | Whirlwind (`WHIRLWIND`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM39 | Swift (`SWIFT`) | Normal |
| TM43 | Sky Attack (`SKY_ATTACK`) | Flying |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM62 | Facade (`FACADE`) | Normal |
| TM64 | Discharge (`DISCHARGE`) | Electric |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Razor Wind (`RAZOR_WIND`) | Normal | TUT03 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |

**Acréscimos propostos** — nível: Charge, Discharge, Thunder Fang; TM/HM: Rage, Razor Wind, Take Down, Thunder, Thunderbolt.

#### #146 — Moltres

**Tipagem** — Fire / Flying  
**Linhagem** — Moltres  
**Primeira captura possível** — Victory Road 2F, nível 50, estático.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Peck (`PECK`) | Flying |
| 1 | Fire Spin (`FIRE_SPIN`) | Fire |
| 51 | Leer (`LEER`) | Normal |
| 55 | Agility (`AGILITY`) | Psychic |
| 60 | Sky Attack (`SKY_ATTACK`) | Flying |
| 64 | Will-O-Wisp (`WILL_O_WISP`) | Fire |
| 68 | Heat Wave (`HEAT_WAVE`) | Fire |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM02 | Fly (`FLY`) | Flying |
| TM02 | Razor Wind (`RAZOR_WIND`) | Normal |
| TM04 | Whirlwind (`WHIRLWIND`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM39 | Swift (`SWIFT`) | Normal |
| TM43 | Sky Attack (`SKY_ATTACK`) | Flying |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM62 | Facade (`FACADE`) | Normal |
| TM65 | Heat Wave (`HEAT_WAVE`) | Fire |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Razor Wind (`RAZOR_WIND`) | Normal | TUT03 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Heat Wave, Will-O-Wisp; TM/HM: Rage, Razor Wind, Take Down.

#### #147 — Dratini

**Tipagem** — Dragon  
**Linhagem** — Dratini → Dragonair → Dragonite  
**Primeira captura possível** — Safari Zone Center, nível 10, Super Rod; entrada paga na Safari Zone; acesso por Fuchsia.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Wrap (`WRAP`) | Normal |
| 1 | Leer (`LEER`) | Normal |
| 10 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| 16 | Dragon Claw (`DRAGON_CLAW`) | Dragon |
| 20 | Agility (`AGILITY`) | Psychic |
| 24 | Dragon Pulse (`DRAGON_PULSE`) | Dragon |
| 30 | Slam (`SLAM`) | Normal |
| 34 | Dragon Dance (`DRAGON_DANCE`) | Dragon |
| 40 | Dragon Rage (`DRAGON_RAGE`) | Dragon |
| 44 | Dragon Breath (`DRAGON_BREATH`) | Dragon |
| 50 | Hyper Beam (`HYPER_BEAM`) | Normal |
| 54 | Twister (`TWISTER`) | Dragon |
| 58 | Outrage (`OUTRAGE`) | Dragon |
| 62 | Dragon Tail (`DRAGON_TAIL`) | Dragon |
| 66 | Glare (`GLARE`) | Normal |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM20 | Rage (`RAGE`) | Normal |
| TM23 | Dragon Rage (`DRAGON_RAGE`) | Dragon |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM63 | Dragon Pulse (`DRAGON_PULSE`) | Dragon |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Dragon Rage (`DRAGON_RAGE`) | Dragon | TUT12 |
| Outrage (`OUTRAGE`) | Dragon | TUT33 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Dragon Breath, Dragon Claw, Dragon Dance, Dragon Pulse, Dragon Tail, Glare, Outrage, Twister; TM/HM: Blizzard, Bubble Beam, Dragon Rage, Rage, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Outrage.

#### #148 — Dragonair

**Tipagem** — Dragon  
**Linhagem** — Dratini → Dragonair → Dragonite  
**Primeira captura possível** — evoluir Dratini (LEVEL, 30, DRAGONAIR); captura direta também em Safari Zone Center, nível 15, Super Rod; acesso conforme mapa e HMs.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Wrap (`WRAP`) | Normal |
| 1 | Leer (`LEER`) | Normal |
| 1 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| 20 | Agility (`AGILITY`) | Psychic |
| 30 | Dragon Breath (`DRAGON_BREATH`) | Dragon |
| 35 | Slam (`SLAM`) | Normal |
| 39 | Dragon Pulse (`DRAGON_PULSE`) | Dragon |
| 45 | Dragon Rage (`DRAGON_RAGE`) | Dragon |
| 49 | Dragon Claw (`DRAGON_CLAW`) | Dragon |
| 55 | Hyper Beam (`HYPER_BEAM`) | Normal |
| 59 | Dragon Dance (`DRAGON_DANCE`) | Dragon |
| 63 | Twister (`TWISTER`) | Dragon |
| 67 | Outrage (`OUTRAGE`) | Dragon |
| 71 | Dragon Tail (`DRAGON_TAIL`) | Dragon |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM20 | Rage (`RAGE`) | Normal |
| TM23 | Dragon Rage (`DRAGON_RAGE`) | Dragon |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM63 | Dragon Pulse (`DRAGON_PULSE`) | Dragon |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Dragon Breath (`DRAGON_BREATH`) | Dragon | TUT31 |
| Dragon Rage (`DRAGON_RAGE`) | Dragon | TUT12 |
| Dragon Tail (`DRAGON_TAIL`) | Dragon | TUT34 |
| Horn Drill (`HORN_DRILL`) | Normal | TUT05 |
| Outrage (`OUTRAGE`) | Dragon | TUT33 |
| Rage (`RAGE`) | Normal | TUT17 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Twister (`TWISTER`) | Dragon | TUT32 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Dragon Breath, Dragon Claw, Dragon Dance, Dragon Pulse, Dragon Tail, Outrage, Twister; TM/HM: Blizzard, Bubble Beam, Dragon Rage, Horn Drill, Rage, Take Down, Thunder, Thunderbolt, Water Gun; tutor: Outrage.

#### #149 — Dragonite

**Tipagem** — Dragon / Flying  
**Linhagem** — Dratini → Dragonair → Dragonite  
**Primeira captura possível** — evoluir Dragonair (LEVEL, 55, DRAGONITE); acesso após obter a forma anterior.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Wrap (`WRAP`) | Normal |
| 1 | Leer (`LEER`) | Normal |
| 1 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| 1 | Agility (`AGILITY`) | Psychic |
| 35 | Slam (`SLAM`) | Normal |
| 45 | Dragon Rage (`DRAGON_RAGE`) | Dragon |
| 55 | Dragon Breath (`DRAGON_BREATH`) | Dragon |
| 60 | Hyper Beam (`HYPER_BEAM`) | Normal |
| 64 | Dragon Pulse (`DRAGON_PULSE`) | Dragon |
| 68 | Dragon Claw (`DRAGON_CLAW`) | Dragon |
| 72 | Dragon Dance (`DRAGON_DANCE`) | Dragon |
| 76 | Twister (`TWISTER`) | Dragon |
| 80 | Outrage (`OUTRAGE`) | Dragon |
| 84 | Dragon Tail (`DRAGON_TAIL`) | Dragon |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| TM02 | Razor Wind (`RAZOR_WIND`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM23 | Dragon Rage (`DRAGON_RAGE`) | Dragon |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM62 | Facade (`FACADE`) | Normal |
| TM63 | Dragon Pulse (`DRAGON_PULSE`) | Dragon |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Dragon Breath (`DRAGON_BREATH`) | Dragon | TUT31 |
| Dragon Claw (`DRAGON_CLAW`) | Dragon | TUT29 |
| Dragon Dance (`DRAGON_DANCE`) | Dragon | TUT30 |
| Dragon Rage (`DRAGON_RAGE`) | Dragon | TUT12 |
| Dragon Tail (`DRAGON_TAIL`) | Dragon | TUT34 |
| Horn Drill (`HORN_DRILL`) | Normal | TUT05 |
| Outrage (`OUTRAGE`) | Dragon | TUT33 |
| Rage (`RAGE`) | Normal | TUT17 |
| Razor Wind (`RAZOR_WIND`) | Normal | TUT03 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Twister (`TWISTER`) | Dragon | TUT32 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Dragon Breath, Dragon Claw, Dragon Dance, Dragon Pulse, Dragon Tail, Outrage, Twister; TM/HM: Blizzard, Bubble Beam, Dragon Rage, Horn Drill, Rage, Razor Wind, Take Down, Thunder, Thunderbolt, Water Gun.

#### #150 — Mewtwo

**Tipagem** — Psychic  
**Linhagem** — Mewtwo  
**Primeira captura possível** — Cerulean Cave B1F, nível 70, estático após Liga.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Confusion (`CONFUSION`) | Psychic |
| 1 | Disable (`DISABLE`) | Normal |
| 1 | Swift (`SWIFT`) | Normal |
| 1 | Psychic (`PSYCHIC_M`) | Psychic |
| 63 | Barrier (`BARRIER`) | Psychic |
| 70 | Recover (`RECOVER`) | Normal |
| 75 | Mist (`MIST`) | Ice |
| 81 | Amnesia (`AMNESIA`) | Psychic |
| 85 | Zen Headbutt (`ZEN_HEADBUTT`) | Psychic |
| 89 | Extrasensory (`EXTRASENSORY`) | Psychic |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM04 | Strength (`STRENGTH`) | Normal |
| HM05 | Flash (`FLASH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Calm Mind (`CALM_MIND`) | Psychic | TUT26 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Rage (`RAGE`) | Normal | TUT17 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Extrasensory, Zen Headbutt; TM/HM: Blizzard, Bubble Beam, Counter, Mega Kick, Mega Punch, Rage, Seismic Toss, Take Down, Thunder, Thunderbolt, Water Gun.

#### #151 — Mew

**Tipagem** — Psychic  
**Linhagem** — Mew  
**Primeira captura possível** — Vermilion Dock, sob o caminhão após alcançar o cais. Nível variável = mínimo entre 100 e o maior nível da equipe + 5.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Pound (`POUND`) | Normal |
| 10 | Transform (`TRANSFORM`) | Normal |
| 16 | Extrasensory (`EXTRASENSORY`) | Psychic |
| 20 | Mega Punch (`MEGA_PUNCH`) | Normal |
| 24 | Zen Headbutt (`ZEN_HEADBUTT`) | Psychic |
| 30 | Metronome (`METRONOME`) | Normal |
| 40 | Psychic (`PSYCHIC_M`) | Psychic |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM01 | Cut (`CUT`) | Normal |
| HM02 | Fly (`FLY`) | Flying |
| HM03 | Surf (`SURF`) | Water |
| HM04 | Strength (`STRENGTH`) | Normal |
| HM05 | Flash (`FLASH`) | Normal |
| TM01 | Mega Punch (`MEGA_PUNCH`) | Normal |
| TM02 | Razor Wind (`RAZOR_WIND`) | Normal |
| TM03 | Swords Dance (`SWORDS_DANCE`) | Normal |
| TM04 | Whirlwind (`WHIRLWIND`) | Normal |
| TM05 | Mega Kick (`MEGA_KICK`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM07 | Horn Drill (`HORN_DRILL`) | Normal |
| TM08 | Body Slam (`BODY_SLAM`) | Normal |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM11 | Bubble Beam (`BUBBLEBEAM`) | Water |
| TM12 | Water Gun (`WATER_GUN`) | Water |
| TM13 | Ice Beam (`ICE_BEAM`) | Ice |
| TM14 | Blizzard (`BLIZZARD`) | Ice |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM16 | Pay Day (`PAY_DAY`) | Normal |
| TM17 | Submission (`SUBMISSION`) | Fighting |
| TM18 | Counter (`COUNTER`) | Fighting |
| TM19 | Seismic Toss (`SEISMIC_TOSS`) | Fighting |
| TM20 | Rage (`RAGE`) | Normal |
| TM21 | Mega Drain (`MEGA_DRAIN`) | Grass |
| TM22 | Solar Beam (`SOLARBEAM`) | Grass |
| TM23 | Dragon Rage (`DRAGON_RAGE`) | Dragon |
| TM24 | Thunderbolt (`THUNDERBOLT`) | Electric |
| TM25 | Thunder (`THUNDER`) | Electric |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM27 | Fissure (`FISSURE`) | Ground |
| TM28 | Dig (`DIG`) | Ground |
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM30 | Teleport (`TELEPORT`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM35 | Metronome (`METRONOME`) | Normal |
| TM36 | Selfdestruct (`SELFDESTRUCT`) | Normal |
| TM37 | Egg Bomb (`EGG_BOMB`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM39 | Swift (`SWIFT`) | Normal |
| TM40 | Skull Bash (`SKULL_BASH`) | Normal |
| TM41 | Soft-Boiled (`SOFTBOILED`) | Normal |
| TM42 | Dream Eater (`DREAM_EATER`) | Psychic |
| TM43 | Sky Attack (`SKY_ATTACK`) | Flying |
| TM44 | Rest (`REST`) | Psychic |
| TM45 | Thunder Wave (`THUNDER_WAVE`) | Electric |
| TM46 | Psywave (`PSYWAVE`) | Psychic |
| TM47 | Explosion (`EXPLOSION`) | Normal |
| TM48 | Rock Slide (`ROCK_SLIDE`) | Rock |
| TM49 | Tri Attack (`TRI_ATTACK`) | Normal |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Blizzard (`BLIZZARD`) | Ice | TUT08 |
| Bubble Beam (`BUBBLEBEAM`) | Water | TUT09 |
| Counter (`COUNTER`) | Fighting | TUT10 |
| Dig (`DIG`) | Ground | TUT16 |
| Dragon Rage (`DRAGON_RAGE`) | Dragon | TUT12 |
| Fissure (`FISSURE`) | Ground | TUT15 |
| Horn Drill (`HORN_DRILL`) | Normal | TUT05 |
| Mega Kick (`MEGA_KICK`) | Normal | TUT04 |
| Mega Punch (`MEGA_PUNCH`) | Normal | TUT01 |
| Pay Day (`PAY_DAY`) | Normal | TUT02 |
| Rage (`RAGE`) | Normal | TUT17 |
| Razor Wind (`RAZOR_WIND`) | Normal | TUT03 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | TUT11 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |
| Thunder (`THUNDER`) | Electric | TUT14 |
| Thunderbolt (`THUNDERBOLT`) | Electric | TUT13 |
| Water Gun (`WATER_GUN`) | Water | TUT07 |

**Acréscimos propostos** — nível: Extrasensory, Zen Headbutt; TM/HM: Blizzard, Bubble Beam, Counter, Dig, Dragon Rage, Fissure, Horn Drill, Mega Kick, Mega Punch, Pay Day, Rage, Razor Wind, Seismic Toss, Take Down, Thunder, Thunderbolt, Water Gun.

#### #152 — Ho-Oh

**Tipagem** — Fire / Flying  
**Linhagem** — Ho-Oh  
**Primeira captura possível** — ainda não definida para o jogador. O código usa Ho-Oh apenas na equipe de Kavhsao, nível 87.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Peck (`PECK`) | Flying |
| 1 | Growl (`GROWL`) | Normal |
| 18 | Heat Wave (`HEAT_WAVE`) | Fire |
| 22 | Wing Attack (`WING_ATTACK`) | Flying |
| 33 | Recover (`RECOVER`) | Normal |
| 45 | Flamethrower (`FLAMETHROWER`) | Fire |
| 66 | Fire Blast (`FIRE_BLAST`) | Fire |
| 77 | Sky Attack (`SKY_ATTACK`) | Flying |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| HM02 | Fly (`FLY`) | Flying |
| TM02 | Razor Wind (`RAZOR_WIND`) | Normal |
| TM04 | Whirlwind (`WHIRLWIND`) | Normal |
| TM06 | Toxic (`TOXIC`) | Poison |
| TM09 | Take Down (`TAKE_DOWN`) | Normal |
| TM10 | Double Edge (`DOUBLE_EDGE`) | Normal |
| TM15 | Hyper Beam (`HYPER_BEAM`) | Normal |
| TM20 | Rage (`RAGE`) | Normal |
| TM26 | Earthquake (`EARTHQUAKE`) | Ground |
| TM31 | Mimic (`MIMIC`) | Normal |
| TM32 | Double Team (`DOUBLE_TEAM`) | Normal |
| TM33 | Reflect (`REFLECT`) | Psychic |
| TM34 | Bide (`BIDE`) | Normal |
| TM38 | Fire Blast (`FIRE_BLAST`) | Fire |
| TM39 | Swift (`SWIFT`) | Normal |
| TM43 | Sky Attack (`SKY_ATTACK`) | Flying |
| TM44 | Rest (`REST`) | Psychic |
| TM50 | Substitute (`SUBSTITUTE`) | Normal |
| TM51 | Crush Claw (`CRUSH_CLAW`) | Normal |
| TM52 | Air Cutter (`AIR_CUTTER`) | Flying |
| TM62 | Facade (`FACADE`) | Normal |
| TM65 | Heat Wave (`HEAT_WAVE`) | Fire |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
| Rage (`RAGE`) | Normal | TUT17 |
| Razor Wind (`RAZOR_WIND`) | Normal | TUT03 |
| Take Down (`TAKE_DOWN`) | Normal | TUT06 |

**Acréscimos propostos** — nível: Heat Wave; TM/HM: Rage, Razor Wind, Take Down.

#### #153 — MissingNo.

**Tipagem** — Dark  
**Linhagem** — MissingNo.  
**Primeira captura possível** — Route 20, nível 30, evento após diário da Mansion, Surf e interação a oeste.

##### Level up

| Nível | Golpe | Tipo |
|---:|---|---|
| 1 | Tackle (`TACKLE`) | Normal |
| 1 | Bite (`BITE`) | Dark |
| 5 | Disable (`DISABLE`) | Normal |
| 12 | Confusion (`CONFUSION`) | Psychic |
| 18 | Screech (`SCREECH`) | Normal |
| 24 | Psybeam (`PSYBEAM`) | Psychic |
| 30 | Mimic (`MIMIC`) | Normal |
| 34 | Feint Attack (`FEINT_ATTACK`) | Dark |
| 38 | Fake Tears (`FAKE_TEARS`) | Dark |
| 42 | Psychic (`PSYCHIC_M`) | Psychic |
| 46 | Night Slash (`NIGHT_SLASH`) | Dark |
| 50 | Metronome (`METRONOME`) | Normal |
| 52 | Crunch (`CRUNCH`) | Dark |
| 58 | Sucker Punch (`SUCKER_PUNCH`) | Dark |
| 64 | Nasty Plot (`NASTY_PLOT`) | Dark |
| 70 | Dark Pulse (`DARK_PULSE`) | Dark |

##### TM

| TM | Golpe | Tipo |
|---|---|---|
| TM29 | Psychic (`PSYCHIC_M`) | Psychic |
| TM31 | Mimic (`MIMIC`) | Normal |

##### Tutor

| Golpe | Tipo | Tutor |
|---|---|---|
Nenhum

**Acréscimos propostos** — nível: Crunch, Dark Pulse, Fake Tears, Feint Attack, Nasty Plot, Night Slash, Sucker Punch.

## 5. Cobertura dos 241 golpes por linhagem

Cada coluna de método conta linhagens distintas. Uma mesma linhagem pode aparecer em mais de uma coluna. O total conta a união. Ghost Marowak participa da cobertura proposta na mesma linhagem de Cubone e Marowak. A família conta uma única vez por golpe e método, mesmo quando as duas formas são compatíveis.

| Golpe | Tipo | Linhagens compatíveis | Level up | TM | Tutor |
|---|---|---:|---:|---:|---:|
| Pound (`POUND`) | Normal | 7 | 7 | 0 | 0 |
| Karate Chop (`KARATE_CHOP`) | Normal | 3 | 3 | 0 | 0 |
| Double Slap (`DOUBLESLAP`) | Fairy | 6 | 6 | 0 | 0 |
| Comet Punch (`COMET_PUNCH`) | Normal | 3 | 3 | 0 | 0 |
| Mega Punch (`MEGA_PUNCH`) | Normal | 30 | 3 | 30 | 30 |
| Pay Day (`PAY_DAY`) | Normal | 11 | 1 | 11 | 11 |
| Fire Punch (`FIRE_PUNCH`) | Fire | 3 | 3 | 0 | 0 |
| Ice Punch (`ICE_PUNCH`) | Ice | 3 | 3 | 0 | 0 |
| Thunder Punch (`THUNDERPUNCH`) | Electric | 3 | 3 | 0 | 0 |
| Scratch (`SCRATCH`) | Normal | 9 | 9 | 0 | 0 |
| Vice Grip (`VICEGRIP`) | Steel | 3 | 3 | 0 | 0 |
| Guillotine (`GUILLOTINE`) | Normal | 3 | 3 | 0 | 0 |
| Razor Wind (`RAZOR_WIND`) | Normal | 14 | 0 | 14 | 14 |
| Swords Dance (`SWORDS_DANCE`) | Normal | 16 | 3 | 16 | 0 |
| Cut (`CUT`) | Normal | 17 | 0 | 17 | 0 |
| Gust (`GUST`) | Normal | 3 | 3 | 0 | 0 |
| Wing Attack (`WING_ATTACK`) | Flying | 5 | 5 | 0 | 0 |
| Whirlwind (`WHIRLWIND`) | Normal | 13 | 2 | 13 | 0 |
| Fly (`FLY`) | Flying | 11 | 0 | 11 | 0 |
| Bind (`BIND`) | Normal | 3 | 3 | 0 | 0 |
| Slam (`SLAM`) | Normal | 6 | 6 | 0 | 0 |
| Vine Whip (`VINE_WHIP`) | Grass | 3 | 3 | 0 | 0 |
| Stomp (`STOMP`) | Normal | 6 | 6 | 0 | 0 |
| Double Kick (`DOUBLE_KICK`) | Fighting | 4 | 4 | 0 | 0 |
| Mega Kick (`MEGA_KICK`) | Normal | 31 | 1 | 31 | 31 |
| Jump Kick (`JUMP_KICK`) | Fighting | 3 | 3 | 0 | 0 |
| Rolling Kick (`ROLLING_KICK`) | Fighting | 3 | 3 | 0 | 0 |
| Sand Attack (`SAND_ATTACK`) | Normal | 5 | 5 | 0 | 0 |
| Headbutt (`HEADBUTT`) | Normal | 5 | 5 | 0 | 0 |
| Horn Attack (`HORN_ATTACK`) | Normal | 4 | 4 | 0 | 0 |
| Fury Attack (`FURY_ATTACK`) | Normal | 7 | 7 | 0 | 0 |
| Horn Drill (`HORN_DRILL`) | Normal | 11 | 3 | 11 | 11 |
| Tackle (`TACKLE`) | Normal | 19 | 19 | 0 | 0 |
| Body Slam (`BODY_SLAM`) | Normal | 57 | 6 | 57 | 0 |
| Wrap (`WRAP`) | Normal | 5 | 5 | 0 | 0 |
| Take Down (`TAKE_DOWN`) | Normal | 77 | 7 | 77 | 77 |
| Thrash (`THRASH`) | Normal | 4 | 4 | 0 | 0 |
| Double Edge (`DOUBLE_EDGE`) | Normal | 76 | 3 | 76 | 0 |
| Tail Whip (`TAIL_WHIP`) | Normal | 14 | 14 | 0 | 0 |
| Poison Sting (`POISON_STING`) | Poison | 6 | 6 | 0 | 0 |
| Twineedle (`TWINEEDLE`) | Bug | 3 | 3 | 0 | 0 |
| Pin Missile (`PIN_MISSILE`) | Bug | 3 | 3 | 0 | 0 |
| Leer (`LEER`) | Normal | 24 | 24 | 0 | 0 |
| Bite (`BITE`) | Dark | 11 | 11 | 0 | 0 |
| Growl (`GROWL`) | Normal | 17 | 17 | 0 | 0 |
| Roar (`ROAR`) | Normal | 3 | 3 | 0 | 0 |
| Sing (`SING`) | Normal | 4 | 4 | 0 | 0 |
| Supersonic (`SUPERSONIC`) | Normal | 9 | 9 | 0 | 0 |
| Sonic Boom (`SONICBOOM`) | Normal | 3 | 3 | 0 | 0 |
| Disable (`DISABLE`) | Normal | 10 | 10 | 0 | 0 |
| Acid (`ACID`) | Poison | 4 | 4 | 0 | 0 |
| Ember (`EMBER`) | Fire | 6 | 6 | 0 | 0 |
| Flamethrower (`FLAMETHROWER`) | Fire | 6 | 6 | 0 | 0 |
| Mist (`MIST`) | Ice | 4 | 4 | 0 | 0 |
| Water Gun (`WATER_GUN`) | Water | 33 | 9 | 33 | 33 |
| Hydro Pump (`HYDRO_PUMP`) | Water | 11 | 11 | 0 | 0 |
| Surf (`SURF`) | Water | 24 | 0 | 24 | 0 |
| Ice Beam (`ICE_BEAM`) | Ice | 34 | 4 | 34 | 0 |
| Blizzard (`BLIZZARD`) | Ice | 34 | 2 | 34 | 34 |
| Psybeam (`PSYBEAM`) | Psychic | 5 | 5 | 0 | 0 |
| Bubble Beam (`BUBBLEBEAM`) | Water | 33 | 0 | 33 | 33 |
| Aurora Beam (`AURORA_BEAM`) | Ice | 3 | 3 | 0 | 0 |
| Hyper Beam (`HYPER_BEAM`) | Normal | 75 | 4 | 75 | 0 |
| Peck (`PECK`) | Flying | 7 | 7 | 0 | 0 |
| Drill Peck (`DRILL_PECK`) | Flying | 3 | 3 | 0 | 0 |
| Submission (`SUBMISSION`) | Fighting | 34 | 1 | 34 | 0 |
| Low Kick (`LOW_KICK`) | Fighting | 3 | 3 | 0 | 0 |
| Counter (`COUNTER`) | Fighting | 29 | 1 | 29 | 29 |
| Seismic Toss (`SEISMIC_TOSS`) | Fighting | 34 | 3 | 34 | 34 |
| Strength (`STRENGTH`) | Normal | 36 | 0 | 36 | 0 |
| Absorb (`ABSORB`) | Grass | 3 | 3 | 0 | 0 |
| Mega Drain (`MEGA_DRAIN`) | Grass | 15 | 0 | 15 | 0 |
| Leech Seed (`LEECH_SEED`) | Grass | 3 | 3 | 0 | 0 |
| Growth (`GROWTH`) | Normal | 4 | 4 | 0 | 0 |
| Razor Leaf (`RAZOR_LEAF`) | Grass | 3 | 3 | 0 | 0 |
| Solar Beam (`SOLARBEAM`) | Grass | 16 | 3 | 16 | 0 |
| Poisonpowder (`POISONPOWDER`) | Poison | 7 | 7 | 0 | 0 |
| Stun Spore (`STUN_SPORE`) | Grass | 7 | 7 | 0 | 0 |
| Sleep Powder (`SLEEP_POWDER`) | Grass | 7 | 7 | 0 | 0 |
| Petal Dance (`PETAL_DANCE`) | Grass | 3 | 3 | 0 | 0 |
| String Shot (`STRING_SHOT`) | Bug | 3 | 3 | 0 | 0 |
| Dragon Rage (`DRAGON_RAGE`) | Dragon | 7 | 2 | 7 | 7 |
| Fire Spin (`FIRE_SPIN`) | Fire | 5 | 5 | 0 | 0 |
| Thundershock (`THUNDERSHOCK`) | Electric | 5 | 5 | 0 | 0 |
| Thunderbolt (`THUNDERBOLT`) | Electric | 30 | 1 | 30 | 30 |
| Thunder Wave (`THUNDER_WAVE`) | Electric | 18 | 4 | 18 | 0 |
| Thunder (`THUNDER`) | Electric | 30 | 4 | 30 | 30 |
| Rock Throw (`ROCK_THROW`) | Rock | 3 | 3 | 0 | 0 |
| Earthquake (`EARTHQUAKE`) | Ground | 20 | 3 | 20 | 0 |
| Fissure (`FISSURE`) | Ground | 19 | 0 | 19 | 19 |
| Dig (`DIG`) | Ground | 19 | 1 | 19 | 19 |
| Toxic (`TOXIC`) | Poison | 79 | 0 | 79 | 0 |
| Confusion (`CONFUSION`) | Psychic | 9 | 9 | 0 | 0 |
| Psychic (`PSYCHIC_M`) | Psychic | 22 | 7 | 22 | 0 |
| Hypnosis (`HYPNOSIS`) | Psychic | 4 | 4 | 0 | 0 |
| Meditate (`MEDITATE`) | Psychic | 3 | 3 | 0 | 0 |
| Agility (`AGILITY`) | Psychic | 19 | 19 | 0 | 0 |
| Quick Attack (`QUICK_ATTACK`) | Normal | 7 | 7 | 0 | 0 |
| Rage (`RAGE`) | Normal | 79 | 8 | 79 | 79 |
| Teleport (`TELEPORT`) | Psychic | 21 | 1 | 21 | 0 |
| Night Shade (`NIGHT_SHADE`) | Ghost | 4 | 4 | 0 | 0 |
| Mimic (`MIMIC`) | Normal | 80 | 1 | 80 | 0 |
| Screech (`SCREECH`) | Normal | 12 | 12 | 0 | 0 |
| Double Team (`DOUBLE_TEAM`) | Normal | 79 | 2 | 79 | 0 |
| Recover (`RECOVER`) | Normal | 5 | 5 | 0 | 0 |
| Harden (`HARDEN`) | Normal | 10 | 10 | 0 | 0 |
| Minimize (`MINIMIZE`) | Normal | 4 | 4 | 0 | 0 |
| Smokescreen (`SMOKESCREEN`) | Normal | 3 | 3 | 0 | 0 |
| Confuse Ray (`CONFUSE_RAY`) | Ghost | 6 | 6 | 0 | 0 |
| Withdraw (`WITHDRAW`) | Water | 4 | 4 | 0 | 0 |
| Defense Curl (`DEFENSE_CURL`) | Normal | 5 | 5 | 0 | 0 |
| Barrier (`BARRIER`) | Psychic | 3 | 3 | 0 | 0 |
| Light Screen (`LIGHT_SCREEN`) | Psychic | 8 | 8 | 0 | 0 |
| Haze (`HAZE`) | Ice | 3 | 3 | 0 | 0 |
| Reflect (`REFLECT`) | Psychic | 48 | 2 | 48 | 0 |
| Focus Energy (`FOCUS_ENERGY`) | Normal | 10 | 10 | 0 | 0 |
| Bide (`BIDE`) | Normal | 79 | 0 | 79 | 0 |
| Metronome (`METRONOME`) | Normal | 19 | 3 | 18 | 0 |
| Mirror Move (`MIRROR_MOVE`) | Flying | 3 | 3 | 0 | 0 |
| Selfdestruct (`SELFDESTRUCT`) | Normal | 11 | 3 | 11 | 0 |
| Egg Bomb (`EGG_BOMB`) | Normal | 3 | 0 | 3 | 0 |
| Lick (`LICK`) | Ghost | 4 | 4 | 0 | 0 |
| Smog (`SMOG`) | Poison | 3 | 3 | 0 | 0 |
| Sludge (`SLUDGE`) | Poison | 3 | 3 | 0 | 0 |
| Bone Club (`BONE_CLUB`) | Ground | 3 | 3 | 0 | 0 |
| Fire Blast (`FIRE_BLAST`) | Fire | 29 | 1 | 29 | 0 |
| Waterfall (`WATERFALL`) | Water | 3 | 3 | 0 | 0 |
| Clamp (`CLAMP`) | Water | 3 | 3 | 0 | 0 |
| Swift (`SWIFT`) | Normal | 38 | 5 | 37 | 0 |
| Skull Bash (`SKULL_BASH`) | Normal | 57 | 1 | 57 | 0 |
| Spike Cannon (`SPIKE_CANNON`) | Normal | 3 | 3 | 0 | 0 |
| Constrict (`CONSTRICT`) | Normal | 3 | 3 | 0 | 0 |
| Amnesia (`AMNESIA`) | Psychic | 4 | 4 | 0 | 0 |
| Kinesis (`KINESIS`) | Psychic | 3 | 3 | 0 | 0 |
| Soft-Boiled (`SOFTBOILED`) | Normal | 2 | 0 | 2 | 0 |
| Hi Jump Kick (`HI_JUMP_KICK`) | Fighting | 3 | 3 | 0 | 0 |
| Glare (`GLARE`) | Normal | 3 | 3 | 0 | 0 |
| Dream Eater (`DREAM_EATER`) | Psychic | 3 | 1 | 3 | 0 |
| Poison Gas (`POISON_GAS`) | Poison | 3 | 3 | 0 | 0 |
| Barrage (`BARRAGE`) | Normal | 3 | 3 | 0 | 0 |
| Leech Life (`LEECH_LIFE`) | Bug | 3 | 3 | 0 | 0 |
| Lovely Kiss (`LOVELY_KISS`) | Normal | 3 | 3 | 0 | 0 |
| Sky Attack (`SKY_ATTACK`) | Flying | 9 | 2 | 9 | 0 |
| Transform (`TRANSFORM`) | Normal | 2 | 2 | 0 | 0 |
| Bubble (`BUBBLE`) | Water | 4 | 4 | 0 | 0 |
| Dizzy Punch (`DIZZY_PUNCH`) | Normal | 3 | 3 | 0 | 0 |
| Spore (`SPORE`) | Grass | 3 | 3 | 0 | 0 |
| Flash (`FLASH`) | Normal | 19 | 0 | 19 | 0 |
| Psywave (`PSYWAVE`) | Psychic | 21 | 0 | 21 | 0 |
| Splash (`SPLASH`) | Normal | 1 | 1 | 0 | 0 |
| Acid Armor (`ACID_ARMOR`) | Poison | 3 | 3 | 0 | 0 |
| Crabhammer (`CRABHAMMER`) | Water | 3 | 3 | 0 | 0 |
| Explosion (`EXPLOSION`) | Normal | 9 | 3 | 9 | 0 |
| Fury Swipes (`FURY_SWIPES`) | Normal | 5 | 5 | 0 | 0 |
| Bonemerang (`BONEMERANG`) | Ground | 3 | 3 | 0 | 0 |
| Rest (`REST`) | Psychic | 79 | 3 | 79 | 0 |
| Rock Slide (`ROCK_SLIDE`) | Rock | 13 | 0 | 13 | 0 |
| Hyper Fang (`HYPER_FANG`) | Normal | 3 | 3 | 0 | 0 |
| Sharpen (`SHARPEN`) | Normal | 3 | 3 | 0 | 0 |
| Conversion (`CONVERSION`) | Normal | 1 | 1 | 0 | 0 |
| Tri Attack (`TRI_ATTACK`) | Normal | 12 | 2 | 12 | 0 |
| Super Fang (`SUPER_FANG`) | Normal | 3 | 3 | 0 | 0 |
| Slash (`SLASH`) | Normal | 9 | 9 | 0 | 0 |
| Substitute (`SUBSTITUTE`) | Normal | 79 | 1 | 79 | 0 |
| Struggle (`STRUGGLE`) | Normal | 0 | 0 | 0 | 0 |
| Crush Claw (`CRUSH_CLAW`) | Normal | 27 | 4 | 27 | 0 |
| Facade (`FACADE`) | Normal | 25 | 4 | 25 | 0 |
| Encore (`ENCORE`) | Normal | 3 | 3 | 0 | 0 |
| Brick Break (`BRICK_BREAK`) | Fighting | 5 | 4 | 5 | 0 |
| Mach Punch (`MACH_PUNCH`) | Fighting | 4 | 4 | 0 | 0 |
| Bulk Up (`BULK_UP`) | Fighting | 4 | 4 | 0 | 0 |
| Air Cutter (`AIR_CUTTER`) | Flying | 15 | 4 | 15 | 0 |
| Aerial Ace (`AERIAL_ACE`) | Flying | 4 | 4 | 0 | 0 |
| Feather Dance (`FEATHER_DANCE`) | Flying | 5 | 5 | 0 | 0 |
| Sludge Bomb (`SLUDGE_BOMB`) | Poison | 4 | 4 | 0 | 0 |
| Poison Jab (`POISON_JAB`) | Poison | 4 | 4 | 0 | 0 |
| Toxic Spikes (`TOXIC_SPIKES`) | Poison | 4 | 4 | 0 | 1 |
| Earth Power (`EARTH_POWER`) | Ground | 8 | 3 | 8 | 0 |
| Bulldoze (`BULLDOZE`) | Ground | 8 | 5 | 8 | 0 |
| Mud Sport (`MUD_SPORT`) | Ground | 5 | 5 | 0 | 0 |
| Rock Tomb (`ROCK_TOMB`) | Rock | 6 | 4 | 6 | 0 |
| Power Gem (`POWER_GEM`) | Rock | 5 | 5 | 0 | 0 |
| Rock Polish (`ROCK_POLISH`) | Rock | 5 | 5 | 0 | 0 |
| Rock Blast (`ROCK_BLAST`) | Rock | 6 | 4 | 6 | 0 |
| Stone Edge (`STONE_EDGE`) | Rock | 4 | 4 | 0 | 0 |
| Sandstorm (`SANDSTORM`) | Rock | 4 | 4 | 0 | 0 |
| X Scissor (`X_SCISSOR`) | Bug | 8 | 4 | 8 | 0 |
| Bug Buzz (`BUG_BUZZ`) | Bug | 4 | 4 | 0 | 0 |
| Quiver Dance (`QUIVER_DANCE`) | Bug | 4 | 4 | 0 | 4 |
| Bug Bite (`BUG_BITE`) | Bug | 5 | 4 | 0 | 3 |
| Shadow Ball (`SHADOW_BALL`) | Ghost | 4 | 4 | 0 | 0 |
| Shadow Claw (`SHADOW_CLAW`) | Ghost | 4 | 4 | 4 | 0 |
| Spite (`SPITE`) | Ghost | 4 | 4 | 0 | 0 |
| Shadow Sneak (`SHADOW_SNEAK`) | Ghost | 4 | 4 | 0 | 0 |
| Ominous Wind (`OMINOUS_WIND`) | Ghost | 4 | 4 | 0 | 2 |
| Iron Head (`IRON_HEAD`) | Steel | 4 | 3 | 4 | 0 |
| Flash Cannon (`FLASH_CANNON`) | Steel | 3 | 3 | 0 | 2 |
| Iron Defense (`IRON_DEFENSE`) | Steel | 4 | 4 | 0 | 0 |
| Metal Claw (`METAL_CLAW`) | Steel | 3 | 3 | 0 | 0 |
| Steel Wing (`STEEL_WING`) | Steel | 4 | 4 | 0 | 0 |
| Meteor Mash (`METEOR_MASH`) | Steel | 5 | 4 | 0 | 4 |
| Metal Sound (`METAL_SOUND`) | Steel | 3 | 3 | 0 | 0 |
| Fire Fang (`FIRE_FANG`) | Fire | 4 | 4 | 0 | 0 |
| Heat Wave (`HEAT_WAVE`) | Fire | 8 | 4 | 8 | 0 |
| Will-O-Wisp (`WILL_O_WISP`) | Fire | 5 | 5 | 0 | 0 |
| Aqua Tail (`AQUA_TAIL`) | Water | 16 | 4 | 16 | 0 |
| Scald (`SCALD`) | Water | 16 | 4 | 16 | 0 |
| Rain Dance (`RAIN_DANCE`) | Water | 4 | 4 | 0 | 0 |
| Leaf Blade (`LEAF_BLADE`) | Grass | 4 | 4 | 0 | 0 |
| Energy Ball (`ENERGY_BALL`) | Grass | 4 | 4 | 0 | 0 |
| Cotton Spore (`COTTON_SPORE`) | Grass | 4 | 4 | 0 | 0 |
| Thunder Fang (`THUNDER_FANG`) | Electric | 4 | 4 | 0 | 0 |
| Discharge (`DISCHARGE`) | Electric | 6 | 4 | 6 | 0 |
| Charge (`CHARGE`) | Electric | 5 | 5 | 0 | 0 |
| Extrasensory (`EXTRASENSORY`) | Psychic | 6 | 4 | 0 | 2 |
| Zen Headbutt (`ZEN_HEADBUTT`) | Psychic | 6 | 4 | 0 | 2 |
| Calm Mind (`CALM_MIND`) | Psychic | 6 | 4 | 0 | 2 |
| Ice Shard (`ICE_SHARD`) | Ice | 5 | 4 | 0 | 3 |
| Icy Wind (`ICY_WIND`) | Ice | 5 | 4 | 5 | 0 |
| Hail (`HAIL`) | Ice | 4 | 4 | 0 | 2 |
| Dragon Claw (`DRAGON_CLAW`) | Dragon | 4 | 4 | 0 | 1 |
| Dragon Pulse (`DRAGON_PULSE`) | Dragon | 3 | 3 | 3 | 0 |
| Dragon Dance (`DRAGON_DANCE`) | Dragon | 3 | 3 | 0 | 2 |
| Dragon Breath (`DRAGON_BREATH`) | Dragon | 3 | 3 | 0 | 1 |
| Twister (`TWISTER`) | Dragon | 4 | 4 | 0 | 1 |
| Outrage (`OUTRAGE`) | Dragon | 3 | 3 | 0 | 3 |
| Dragon Tail (`DRAGON_TAIL`) | Dragon | 3 | 3 | 0 | 1 |
| Crunch (`CRUNCH`) | Dark | 5 | 5 | 0 | 2 |
| Dark Pulse (`DARK_PULSE`) | Dark | 6 | 5 | 0 | 3 |
| Nasty Plot (`NASTY_PLOT`) | Dark | 6 | 5 | 0 | 5 |
| Feint Attack (`FEINT_ATTACK`) | Dark | 4 | 4 | 0 | 2 |
| Night Slash (`NIGHT_SLASH`) | Dark | 4 | 4 | 0 | 2 |
| Sucker Punch (`SUCKER_PUNCH`) | Dark | 6 | 5 | 0 | 2 |
| Fake Tears (`FAKE_TEARS`) | Dark | 4 | 4 | 0 | 1 |
| Play Rough (`PLAY_ROUGH`) | Fairy | 3 | 3 | 0 | 1 |
| Dazzling Gleam (`DAZZLING_GLEAM`) | Fairy | 4 | 4 | 0 | 1 |
| Charm (`CHARM`) | Fairy | 4 | 4 | 0 | 1 |
| Fairy Wind (`FAIRY_WIND`) | Fairy | 3 | 3 | 0 | 1 |
| Draining Kiss (`DRAINING_KISS`) | Fairy | 3 | 3 | 0 | 1 |
| Moonblast (`MOONBLAST`) | Fairy | 3 | 3 | 0 | 3 |
| Baby Doll Eyes (`BABY_DOLL_EYES`) | Fairy | 3 | 3 | 0 | 1 |

## 6. Resultados da validação

- 153 registros locais únicos, mais a variante Ghost Marowak vinculada a #105. 241 golpes inventariados, 240 com ensino e 236 com pelo menos três linhagens.
- 50 TMs originais e 17 novas propostas, total de 67. Os números novos são lógicos e exigem o estojo. Duas técnicas novas de tutor e revisão de três já presentes, distribuídas em 48 mapas distintos. 48 golpes distintos na lista de ofertas, incluindo os já presentes na tabela de compatibilidade.
- Acesso proposto antes de Sabrina de 49/67 TMs (73,1%). Verificação de progressão por inspeção, sem execução de eventos.
- Novas atribuições em relação ao checkout, por par espécie e método, contam 536 por nível, 910 por TM/HM e 30 por tutor. As mudanças de TM incluem restauração de flags antigas. Entre atribuições de golpes da expansão, nível: 474, TM: 21, tutor: 30. A participação de nível nesses golpes é 90.3%. A contagem exclui os iniciais já existentes e a variante Ghost Marowak, cujo conjunto é informado separadamente abaixo.
- Ghost Marowak foi conferido separadamente com tipagem Ghost / Ground, 13 golpes por nível, 29 compatibilidades de TM/HM e 15 de tutor. A progressão chega ao nível 54. Os tutores usam as localizações do catálogo.
- O validador leu as tabelas de espécies, evoluções, golpes, TMs e tutores e verificou nomes válidos, unicidade por categoria, referências e cobertura. A proposta não foi montada nem testada em jogo.
- Critérios de revisão de níveis novos incluem distância mínima de quatro níveis entre golpes após o nível 1 e respeito ao nível mínimo da evolução. Intervalos acima de 18, níveis originais abaixo da evolução e menos de dois tipos de golpe são sinalizados abaixo. A presença de dois tipos é um indicador parcial de variedade. Funções e identidade exigem revisão humana.

### Exceções de níveis e variedade

Os casos abaixo incluem dados herdados. Golpes de nível 1 são excluídos do teste de espaçamento. Para evoluções por pedra ou troca, o momento de evolução depende da obtenção do item ou da troca. As famílias iniciais e espécies de um único tipo podem manter variedade funcional dentro de um tipo. Intervalos herdados podem ser mantidos para preservar a identidade.

| Espécie | Níveis próximos | Intervalos longos | Antes da evolução | Tipos no nível | Revisão proposta |
|---|---|---|---|---|---|
| Ivysaur | — | — | 13 Vine Whip | Grass, Normal, Poison | lembrança após evolução |
| Venusaur | 28–30 | — | 22 Poisonpowder, 28 Leaf Blade, 30 Razor Leaf | Grass, Normal, Poison | preservar sequência original ou espaçar em revisão; lembrança após evolução |
| Charmeleon | — | — | 15 Leer | Fire, Normal | lembrança após evolução |
| Charizard | — | — | 24 Rage | Dragon, Fire, Normal | lembrança após evolução |
| Wartortle | — | — | 15 Water Gun | Dark, Normal, Water | lembrança após evolução |
| Blastoise | — | — | 24 Bite, 31 Withdraw | Dark, Normal, Water | lembrança após evolução |
| Metapod | — | — | — | Normal | revisar funções disponíveis por TM/tutor |
| Butterfree | 13–14, 14–15, 15–18, 28–28 | — | — | Bug, Fairy, Ghost, Grass, Normal, Poison, Psychic | preservar sequência original ou espaçar em revisão |
| Kakuna | — | — | — | Normal | revisar funções disponíveis por TM/tutor |
| Pidgeotto | — | — | 12 Quick Attack | Dragon, Flying, Ghost, Normal, Psychic | lembrança após evolução |
| Pidgeot | 28–31 | — | 21 Whirlwind, 28 Aerial Ace, 31 Wing Attack | Dragon, Flying, Ghost, Normal, Psychic | preservar sequência original ou espaçar em revisão; lembrança após evolução |
| Raticate | — | — | 14 Hyper Fang | Dark, Normal | lembrança após evolução |
| Fearow | — | — | 15 Fury Attack | Dark, Flying, Normal, Psychic, Steel | lembrança após evolução |
| Arbok | 27–28 | — | 17 Bite | Dark, Dragon, Normal, Poison | preservar sequência original ou espaçar em revisão; lembrança após evolução |
| Pikachu | 6–8, 8–11 | — | — | Electric, Normal, Psychic | preservar sequência original ou espaçar em revisão |
| Sandslash | 27–28 | — | 17 Slash | Ground, Normal, Poison, Steel | preservar sequência original ou espaçar em revisão; lembrança após evolução |
| Nidorina | — | — | 12 Double Kick | Dark, Fighting, Normal, Poison | lembrança após evolução |
| Nidoqueen | — | 12–32 | 12 Double Kick | Fighting, Normal, Poison | avaliar golpe intermediário; lembrança após evolução |
| Nidorino | — | — | 12 Double Kick | Fighting, Normal, Poison | lembrança após evolução |
| Nidoking | — | — | 12 Double Kick | Fighting, Ground, Normal, Poison | lembrança após evolução |
| Golbat | — | — | 10 Supersonic, 21 Confuse Ray | Bug, Dark, Flying, Ghost, Ice, Normal | lembrança após evolução |
| Oddish | 15–17, 17–19 | — | — | Grass, Poison | preservar sequência original ou espaçar em revisão |
| Gloom | — | — | 19 Sleep Powder | Grass, Poison | lembrança após evolução |
| Vileplume | — | — | 15 Poisonpowder | Grass, Poison | lembrança após evolução |
| Venonat | 19–22, 27–30, 35–38 | — | — | Bug, Grass, Normal, Poison, Psychic | preservar sequência original ou espaçar em revisão |
| Venomoth | 27–28, 28–30 | — | 22 Poisonpowder, 27 Leech Life, 28 Bug Buzz, 30 Stun Spore | Bug, Grass, Normal, Poison, Psychic | preservar sequência original ou espaçar em revisão; lembrança após evolução |
| Dugtrio | — | — | 24 Sand Attack | Ground, Normal | lembrança após evolução |
| Persian | — | — | 17 Pay Day | Dark, Fairy, Ghost, Normal | lembrança após evolução |
| Psyduck | 28–31 | — | — | Ice, Normal, Psychic, Water | preservar sequência original ou espaçar em revisão |
| Golduck | 36–39 | — | 28 Feather Dance | Flying, Normal, Psychic, Water | preservar sequência original ou espaçar em revisão; lembrança após evolução |
| Primeape | 27–28, 45–46 | — | 21 Fury Swipes, 27 Focus Energy | Dark, Fighting, Normal | preservar sequência original ou espaçar em revisão; lembrança após evolução |
| Poliwag | 16–19 | — | — | Fairy, Fighting, Normal, Psychic, Water | preservar sequência original ou espaçar em revisão |
| Bellsprout | 13–15, 15–18 | — | — | Grass, Normal, Poison | preservar sequência original ou espaçar em revisão |
| Weepinbell | 15–18 | — | 15 Poisonpowder, 18 Sleep Powder | Grass, Normal, Poison | preservar sequência original ou espaçar em revisão; lembrança após evolução |
| Victreebel | 13–15 | — | 13 Wrap, 15 Poisonpowder | Grass, Normal, Poison | preservar sequência original ou espaçar em revisão; lembrança após evolução |
| Tentacruel | — | — | 18 Poison Sting, 22 Water Gun, 27 Constrict | Normal, Poison, Psychic, Water | lembrança após evolução |
| Graveler | — | — | 16 Rock Throw, 21 Selfdestruct | Ground, Normal, Rock, Steel | lembrança após evolução |
| Golem | 28–29 | — | 16 Rock Throw, 21 Selfdestruct | Ground, Normal, Rock, Steel | preservar sequência original ou espaçar em revisão; lembrança após evolução |
| Ponyta | 30–32, 32–35 | — | — | Fire, Normal, Psychic | preservar sequência original ou espaçar em revisão |
| Rapidash | — | — | 39 Fire Spin | Fire, Normal, Psychic | lembrança após evolução |
| Slowbro | — | — | 27 Growl, 33 Water Gun | Normal, Psychic, Water | lembrança após evolução |
| Magnemite | 29–32, 32–35 | — | — | Electric, Normal, Steel | preservar sequência original ou espaçar em revisão |
| Magneton | 28–29, 36–36, 36–38 | — | 28 Metal Sound, 29 Supersonic | Electric, Normal, Steel | preservar sequência original ou espaçar em revisão; lembrança após evolução |
| Dodrio | — | — | 30 Drill Peck | Flying, Normal, Psychic | lembrança após evolução |
| Grimer | 30–33 | — | — | Normal, Poison | preservar sequência original ou espaçar em revisão |
| Muk | — | — | 33 Minimize, 37 Sludge | Normal, Poison | lembrança após evolução |
| Gastly | 27–28 | — | — | Dark, Ghost, Poison, Psychic | preservar sequência original ou espaçar em revisão |
| Haunter | 28–29 | — | — | Dark, Ghost, Poison, Psychic | preservar sequência original ou espaçar em revisão |
| Gengar | 28–29 | — | — | Dark, Ghost, Poison, Psychic | preservar sequência original ou espaçar em revisão |
| Onix | 25–28, 33–36 | — | — | Ground, Normal, Rock, Steel | preservar sequência original ou espaçar em revisão |
| Drowzee | 29–32 | — | — | Dark, Ghost, Normal, Poison, Psychic | preservar sequência original ou espaçar em revisão |
| Hypno | — | — | 24 Headbutt | Dark, Ghost, Normal, Poison, Psychic | lembrança após evolução |
| Kingler | — | — | 25 Guillotine | Bug, Normal, Steel, Water | lembrança após evolução |
| Electrode | — | — | 22 Selfdestruct, 29 Light Screen | Electric, Normal, Psychic, Steel | lembrança após evolução |
| Exeggcute | 25–28 | — | — | Grass, Normal, Poison, Psychic | preservar sequência original ou espaçar em revisão |
| Cubone | 10–13, 43–46 | — | — | Ground, Normal | preservar sequência original ou espaçar em revisão |
| Marowak | — | — | 18 Headbutt, 25 Leer | Ground, Normal | lembrança após evolução |
| Lickitung | — | 23–50 | — | Ghost, Normal | avaliar golpe intermediário |
| Koffing | 37–40, 45–48 | — | — | Ice, Normal, Poison, Steel | preservar sequência original ou espaçar em revisão |
| Tangela | 24–27, 27–28, 28–29, 29–32, 36–39, 45–48 | — | — | Grass, Normal, Poison | preservar sequência original ou espaçar em revisão |
| Seadra | — | — | 24 Leer, 30 Water Gun | Normal, Psychic, Water | lembrança após evolução |
| Seaking | — | — | 24 Horn Attack, 30 Fury Attack | Flying, Normal, Psychic, Water | lembrança após evolução |
| Scyther | 17–20, 28–29 | — | — | Bug, Dark, Flying, Ghost, Normal, Psychic, Steel | preservar sequência original ou espaçar em revisão |
| Electabuzz | 34–37 | — | — | Electric, Normal, Psychic | preservar sequência original ou espaçar em revisão |
| Magmar | 36–39, 52–55 | — | — | Fire, Ghost, Normal, Poison | preservar sequência original ou espaçar em revisão |
| Tauros | — | — | — | Normal | revisar funções disponíveis por TM/tutor |
| Magikarp | — | — | — | Normal | revisar funções disponíveis por TM/tutor |
| Ditto | — | — | — | Normal | revisar funções disponíveis por TM/tutor |
| Vaporeon | 42–42 | 8–30 | — | Dark, Ice, Normal, Poison, Water | preservar sequência original ou espaçar em revisão; avaliar golpe intermediário |
| Omastar | — | — | 39 Leer | Normal, Rock, Water | lembrança após evolução |
| Kabutops | — | — | 28 Metal Claw, 39 Slash | Bug, Dark, Grass, Normal, Rock, Steel, Water | lembrança após evolução |
| Dragonair | — | — | 20 Agility | Dragon, Electric, Normal, Psychic | lembrança após evolução |
| Dragonite | — | — | 35 Slam, 45 Dragon Rage | Dragon, Electric, Normal, Psychic | lembrança após evolução |
| Ho-Oh | — | 45–66 | — | Fire, Flying, Normal | avaliar golpe intermediário |
| MissingNo. | 50–52 | — | — | Dark, Normal, Psychic | preservar sequência original ou espaçar em revisão |

### Captura e variedade funcional

5 espécies sinalizadas por mais de três golpes de nível anteriores à captura conhecida, menos de dois tipos no conjunto completo ou ausência de dano/status. Nível 1 é excluído da contagem anterior à captura. Poder zero é tratado como status para este indicador, inclusive golpes de efeito especial. Capturas sem nível confirmado ficam fora do teste temporal.

| Espécie | Nível de obtenção estimado | Golpes anteriores | Tipos | Funções | Revisão |
|---|---:|---|---|---|---|
| Metapod | 4 | — | Normal | status | Preservar identidade de transformação ou sobrevivência; avaliar cobertura por TM |
| Kakuna | 7 | — | Normal | status | Preservar identidade de transformação ou sobrevivência; avaliar cobertura por TM |
| Magikarp | 5 | — | Normal | dano, status | Preservar identidade de transformação ou sobrevivência; avaliar cobertura por TM |
| Ditto | 12 | — | Normal | status | Preservar identidade de transformação ou sobrevivência; avaliar cobertura por TM |
| MissingNo. | 30 | 5 Disable, 12 Confusion, 18 Screech, 24 Psybeam | Dark, Normal, Psychic | dano, status | Preservar os golpes do encontro especial; avaliar aprendizado por nível |

### Auditoria integral da proposta

A checagem automatizada percorreu os 153 registros de espécies, a variante Ghost Marowak, as 241 linhas de cobertura, as 67 TMs e os 48 tutores. Conferiu identificadores e tipos contra `data/moves/moves.asm`, cada TM contra seu número, cada tutor contra o catálogo único, duplicações por categoria, níveis válidos e contagem de linhagens. Os 49 itens marcados antes de Sabrina foram confrontados com os locais propostos. Todos os 50 golpes das TMs originais e todos os golpes de nível presentes no código continuam representados.

A revisão editorial corrigiu a localização da TM67, que agora concorda com a classificação anterior a Sabrina. Também corrigiu a primeira obtenção de Porygon na Route 7, o nível variável de Mew e a ausência de captura definida para Ho-Oh. Foram reduzidos aprendizados redundantes em Meowth, Clefairy, Jigglypuff, Persian e Onix. O maior learnset de uma espécie regular contém agora 16 golpes por nível. As 48 localizações de tutores constam somente no catálogo da seção 2. Os learnsets usam seus IDs.

As exceções de espaçamento e evolução abaixo continuam indicadas para revisão de balanceamento. Os locais de NPC, estojo de TMs e variante Ghost Marowak seguem como decisões de design ainda sem implementação ou teste em jogo.

## 7. Exceções e decisões pendentes

| Golpe | Linhagens | Decisão |
|---|---:|---|
| Struggle (`STRUGGLE`) | 0 | Automático quando não há PP utilizável; excluir de ensino normal. |
| Transform (`TRANSFORM`) | 2 | Identidade de Ditto e Mew; não ampliar sem decisão de design. |
| Soft-Boiled (`SOFTBOILED`) | 2 | Assinatura de Chansey; não ampliar sem decisão de design. |
| Conversion (`CONVERSION`) | 1 | Assinatura de Porygon; não ampliar sem decisão de design. |
| Splash (`SPLASH`) | 1 | Movimento especial de Magikarp e poucos usuários; preservar identidade. |

- Struggle é automático quando não há PP utilizável. As técnicas de assinatura restantes exigem decisão sobre ampliar a identidade além das famílias atuais. A meta de três linhagens fica aberta para esses golpes.
- A distribuição de Ho-Oh é proposta para uso da espécie, mas o checkout só confirma sua presença na equipe de Kavhsao. A obtenção pelo jogador permanece sem local definido. MissingNo. usa o cabeçalho local de tipo Dark, em divergência com a descrição antiga do card que menciona Psychic.
- Os níveis exatos de alguns presentes e prêmios não foram confirmados nesta auditoria. Conferir scripts de entrega antes de implementar. A primeira captura é uma estimativa para rotas com caminhos alternativos e trocas.
- Os níveis herdados anteriores à evolução dependem do Move Relearner. Níveis deslocados estão registrados em cada espécie. Revisar o limite `RELEARNER_CAPACITY` e o custo de menus com os novos golpes. Revisar a compatibilidade anatômica dos candidatos de cobertura e o equilíbrio de golpes tardios.
- O estoque proposto requer eventos de venda, textos e preços. O estojo e a migração do save exigem implementação e verificação próprias. O acesso a 49 TMs é uma propriedade do desenho dos balcões, ainda sem teste em jogo. Validar a progressão com saves antes de Sabrina.
- Ghost Marowak tem tipagem Ghost / Ground e aprendizagem completa nesta proposta. Sua obtenção pelo jogador e a distinção da variante em equipe, PC e save exigem implementação própria. Nenhuma alteração de scripts, dados, ROM ou saves faz parte desta entrega.

## Estado da implementação

Os dados e serviços foram implementados nos tickets #86–#100, com a variante exigida por #81. Consulte [a verificação integrada](learnset-verification.md) para resultados de builds, testes controlados e verificações interativas pendentes. As observações históricas acima registram o estado da auditoria original.
