; Evos+moves data structure:
; - Evolution methods:
;    * db EVOLVE_LEVEL, level, species
;    * db EVOLVE_ITEM, used item, min level (1), species
;    * db EVOLVE_TRADE, min level (1), species
; - db 0 ; no more evolutions
; - Learnset (in increasing level order):
;    * db level, move
; - db 0 ; no more level-up moves

EvosMovesPointerTable:
	table_width 2
	dw RhydonEvosMoves
	dw KangaskhanEvosMoves
	dw NidoranMEvosMoves
	dw ClefairyEvosMoves
	dw SpearowEvosMoves
	dw VoltorbEvosMoves
	dw NidokingEvosMoves
	dw SlowbroEvosMoves
	dw IvysaurEvosMoves
	dw ExeggutorEvosMoves
	dw LickitungEvosMoves
	dw ExeggcuteEvosMoves
	dw GrimerEvosMoves
	dw GengarEvosMoves
	dw NidoranFEvosMoves
	dw NidoqueenEvosMoves
	dw CuboneEvosMoves
	dw RhyhornEvosMoves
	dw LaprasEvosMoves
	dw ArcanineEvosMoves
	dw MewEvosMoves
	dw GyaradosEvosMoves
	dw ShellderEvosMoves
	dw TentacoolEvosMoves
	dw GastlyEvosMoves
	dw ScytherEvosMoves
	dw StaryuEvosMoves
	dw BlastoiseEvosMoves
	dw PinsirEvosMoves
	dw TangelaEvosMoves
	dw HoOhEvosMoves
	dw MissingNo20EvosMoves
	dw GrowlitheEvosMoves
	dw OnixEvosMoves
	dw FearowEvosMoves
	dw PidgeyEvosMoves
	dw SlowpokeEvosMoves
	dw KadabraEvosMoves
	dw GravelerEvosMoves
	dw ChanseyEvosMoves
	dw MachokeEvosMoves
	dw MrMimeEvosMoves
	dw HitmonleeEvosMoves
	dw HitmonchanEvosMoves
	dw ArbokEvosMoves
	dw ParasectEvosMoves
	dw PsyduckEvosMoves
	dw DrowzeeEvosMoves
	dw GolemEvosMoves
	dw MissingNo32EvosMoves
	dw MagmarEvosMoves
	dw MissingNo34EvosMoves
	dw ElectabuzzEvosMoves
	dw MagnetonEvosMoves
	dw KoffingEvosMoves
	dw MissingNo38EvosMoves
	dw MankeyEvosMoves
	dw SeelEvosMoves
	dw DiglettEvosMoves
	dw TaurosEvosMoves
	dw MissingNo3DEvosMoves
	dw MissingNo3EEvosMoves
	dw MissingNo3FEvosMoves
	dw FarfetchdEvosMoves
	dw VenonatEvosMoves
	dw DragoniteEvosMoves
	dw MissingNo43EvosMoves
	dw MissingNo44EvosMoves
	dw MissingNo45EvosMoves
	dw DoduoEvosMoves
	dw PoliwagEvosMoves
	dw JynxEvosMoves
	dw MoltresEvosMoves
	dw ArticunoEvosMoves
	dw ZapdosEvosMoves
	dw DittoEvosMoves
	dw MeowthEvosMoves
	dw KrabbyEvosMoves
	dw MissingNo4FEvosMoves
	dw MissingNo50EvosMoves
	dw MissingNo51EvosMoves
	dw VulpixEvosMoves
	dw NinetalesEvosMoves
	dw PikachuEvosMoves
	dw RaichuEvosMoves
	dw MissingNo56EvosMoves
	dw MissingNo57EvosMoves
	dw DratiniEvosMoves
	dw DragonairEvosMoves
	dw KabutoEvosMoves
	dw KabutopsEvosMoves
	dw HorseaEvosMoves
	dw SeadraEvosMoves
	dw MissingNo5EEvosMoves
	dw MissingNo5FEvosMoves
	dw SandshrewEvosMoves
	dw SandslashEvosMoves
	dw OmanyteEvosMoves
	dw OmastarEvosMoves
	dw JigglypuffEvosMoves
	dw WigglytuffEvosMoves
	dw EeveeEvosMoves
	dw FlareonEvosMoves
	dw JolteonEvosMoves
	dw VaporeonEvosMoves
	dw MachopEvosMoves
	dw ZubatEvosMoves
	dw EkansEvosMoves
	dw ParasEvosMoves
	dw PoliwhirlEvosMoves
	dw PoliwrathEvosMoves
	dw WeedleEvosMoves
	dw KakunaEvosMoves
	dw BeedrillEvosMoves
	dw MissingNo73EvosMoves
	dw DodrioEvosMoves
	dw PrimeapeEvosMoves
	dw DugtrioEvosMoves
	dw VenomothEvosMoves
	dw DewgongEvosMoves
	dw MissingNo79EvosMoves
	dw MissingNo7AEvosMoves
	dw CaterpieEvosMoves
	dw MetapodEvosMoves
	dw ButterfreeEvosMoves
	dw MachampEvosMoves
	dw MissingNo7FEvosMoves
	dw GolduckEvosMoves
	dw HypnoEvosMoves
	dw GolbatEvosMoves
	dw MewtwoEvosMoves
	dw SnorlaxEvosMoves
	dw MagikarpEvosMoves
	dw MissingNo86EvosMoves
	dw MissingNo87EvosMoves
	dw MukEvosMoves
	dw MissingNo8AEvosMoves
	dw KinglerEvosMoves
	dw CloysterEvosMoves
	dw MissingNo8CEvosMoves
	dw ElectrodeEvosMoves
	dw ClefableEvosMoves
	dw WeezingEvosMoves
	dw PersianEvosMoves
	dw MarowakEvosMoves
	dw GhostMarowakEvosMoves
	dw HaunterEvosMoves
	dw AbraEvosMoves
	dw AlakazamEvosMoves
	dw PidgeottoEvosMoves
	dw PidgeotEvosMoves
	dw StarmieEvosMoves
	dw BulbasaurEvosMoves
	dw VenusaurEvosMoves
	dw TentacruelEvosMoves
	dw MissingNo9CEvosMoves
	dw GoldeenEvosMoves
	dw SeakingEvosMoves
	dw MissingNo9FEvosMoves
	dw MissingNoA0EvosMoves
	dw MissingNoA1EvosMoves
	dw MissingNoA2EvosMoves
	dw PonytaEvosMoves
	dw RapidashEvosMoves
	dw RattataEvosMoves
	dw RaticateEvosMoves
	dw NidorinoEvosMoves
	dw NidorinaEvosMoves
	dw GeodudeEvosMoves
	dw PorygonEvosMoves
	dw AerodactylEvosMoves
	dw MissingNoACEvosMoves
	dw MagnemiteEvosMoves
	dw MissingNoAEEvosMoves
	dw MissingNoAFEvosMoves
	dw CharmanderEvosMoves
	dw SquirtleEvosMoves
	dw CharmeleonEvosMoves
	dw WartortleEvosMoves
	dw CharizardEvosMoves
	dw MissingNoB5EvosMoves
	dw FossilKabutopsEvosMoves
	dw FossilAerodactylEvosMoves
	dw MonGhostEvosMoves
	dw OddishEvosMoves
	dw GloomEvosMoves
	dw VileplumeEvosMoves
	dw BellsproutEvosMoves
	dw WeepinbellEvosMoves
	dw VictreebelEvosMoves
	assert_table_length NUM_POKEMON_INDEXES

RhydonEvosMoves:
; Evolutions
	db 0
; Learnset
	db 42, IRON_HEAD
	db 48, HORN_DRILL
	db 55, LEER
	db 59, SANDSTORM
	db 64, TAKE_DOWN
	db 68, ROCK_BLAST
	db 72, MUD_SPORT
	db 76, BULLDOZE
	db 80, ROCK_POLISH
	db 84, METEOR_MASH
	db 0

KangaskhanEvosMoves:
; Evolutions
	db 0
; Learnset
	db 26, BITE
	db 31, TAIL_WHIP
	db 36, MEGA_PUNCH
	db 41, LEER
	db 46, DIZZY_PUNCH
	db 0

NidoranMEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 16, NIDORINO
	db 0
; Learnset
	db 8, HORN_ATTACK
	db 12, DOUBLE_KICK
	db 17, POISON_STING
	db 23, FOCUS_ENERGY
	db 30, FURY_ATTACK
	db 34, POISON_JAB
	db 38, HORN_DRILL
	db 0

ClefairyEvosMoves:
; Evolutions
	db EVOLVE_ITEM, MOON_STONE, 1, CLEFABLE
	db 0
; Learnset
	db 9, ENCORE
	db 13, SING
	db 18, DOUBLESLAP
	db 24, MINIMIZE
	db 31, METRONOME
	db 39, DEFENSE_CURL
	db 43, PLAY_ROUGH
	db 48, LIGHT_SCREEN
	db 52, DAZZLING_GLEAM
	db 56, CHARM
	db 60, FAIRY_WIND
	db 64, DRAINING_KISS
	db 70, MOONBLAST
	db 74, BABY_DOLL_EYES
	db 0

SpearowEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 20, FEAROW
	db 0
; Learnset
	db 9, LEER
	db 15, FURY_ATTACK
	db 22, MIRROR_MOVE
	db 29, DRILL_PECK
	db 36, AGILITY
	db 40, FACADE
	db 44, AIR_CUTTER
	db 48, FEATHER_DANCE
	db 52, STEEL_WING
	db 0

VoltorbEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 30, ELECTRODE
	db 0
; Learnset
	db 17, SONICBOOM
	db 22, SELFDESTRUCT
	db 29, LIGHT_SCREEN
	db 36, SWIFT
	db 43, EXPLOSION
	db 47, THUNDER_FANG
	db 51, METAL_SOUND
	db 0

NidokingEvosMoves:
; Evolutions
	db 0
; Learnset
	db 12, DOUBLE_KICK
	db 28, POISON_JAB
	db 32, BULLDOZE
	db 0

SlowbroEvosMoves:
; Evolutions
	db 0
; Learnset
	db 27, GROWL
	db 33, WATER_GUN
	db 37, WITHDRAW
	db 44, AMNESIA
	db 48, CALM_MIND
	db 55, PSYCHIC_M
	db 59, AQUA_TAIL
	db 0

IvysaurEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 32, VENUSAUR
	db 0
; Learnset
	db 13, VINE_WHIP
	db 22, POISONPOWDER
	db 26, LEAF_BLADE
	db 30, RAZOR_LEAF
	db 34, SLUDGE_BOMB
	db 38, GROWTH
	db 42, ENERGY_BALL
	db 46, SLEEP_POWDER
	db 54, SOLARBEAM
	db 0

ExeggutorEvosMoves:
; Evolutions
	db 0
; Learnset
	db 24, COTTON_SPORE
	db 28, STOMP
	db 32, LEAF_BLADE
	db 36, ENERGY_BALL
	db 0

LickitungEvosMoves:
; Evolutions
	db 0
; Learnset
	db 7, STOMP
	db 15, DISABLE
	db 23, DEFENSE_CURL
	db 50, LICK
	db 54, SLAM
	db 58, SCREECH
	db 0

ExeggcuteEvosMoves:
; Evolutions
	db EVOLVE_ITEM, LEAF_STONE, 1, EXEGGUTOR
	db 0
; Learnset
	db 20, COTTON_SPORE
	db 25, REFLECT
	db 28, LEECH_SEED
	db 32, STUN_SPORE
	db 37, POISONPOWDER
	db 42, SOLARBEAM
	db 48, SLEEP_POWDER
	db 52, ENERGY_BALL
	db 56, LEAF_BLADE
	db 0

GrimerEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 38, MUK
	db 0
; Learnset
	db 23, TOXIC_SPIKES
	db 30, POISON_GAS
	db 33, MINIMIZE
	db 37, SLUDGE
	db 42, HARDEN
	db 48, SCREECH
	db 55, ACID_ARMOR
	db 0

GengarEvosMoves:
; Evolutions
	db 0
; Learnset
	db 28, SHADOW_BALL
	db 29, HYPNOSIS
	db 33, SUCKER_PUNCH
	db 38, DREAM_EATER
	db 42, DARK_PULSE
	db 46, SHADOW_SNEAK
	db 50, SHADOW_CLAW
	db 54, TOXIC_SPIKES
	db 58, SPITE
	db 62, OMINOUS_WIND
	db 66, NASTY_PLOT
	db 0

NidoranFEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 16, NIDORINA
	db 0
; Learnset
	db 8, SCRATCH
	db 12, DOUBLE_KICK
	db 17, POISON_STING
	db 23, TAIL_WHIP
	db 30, BITE
	db 34, SLUDGE_BOMB
	db 38, FURY_SWIPES
	db 0

NidoqueenEvosMoves:
; Evolutions
	db 0
; Learnset
	db 12, DOUBLE_KICK
	db 32, SLUDGE_BOMB
	db 0

CuboneEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 28, MAROWAK
	db 0
; Learnset
	db 10, BONE_CLUB
	db 13, TAIL_WHIP
	db 18, HEADBUTT
	db 25, LEER
	db 31, FOCUS_ENERGY
	db 38, THRASH
	db 43, BONEMERANG
	db 46, RAGE
	db 50, EARTH_POWER
	db 54, MUD_SPORT
	db 66, BARRAGE
	db 0

RhyhornEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 42, RHYDON
	db 0
; Learnset
	db 22, ROCK_POLISH
	db 26, SANDSTORM
	db 30, STOMP
	db 35, TAIL_WHIP
	db 40, FURY_ATTACK
	db 45, HORN_DRILL
	db 50, LEER
	db 55, TAKE_DOWN
	db 59, IRON_HEAD
	db 63, METEOR_MASH
	db 67, ROCK_THROW
	db 71, ROCK_BLAST
	db 75, BONE_CLUB
	db 79, MUD_SPORT
	db 83, BULLDOZE
	db 0

LaprasEvosMoves:
; Evolutions
	db 0
; Learnset
	db 16, SING
	db 20, MIST
	db 25, BODY_SLAM
	db 31, CONFUSE_RAY
	db 38, ICE_BEAM
	db 42, ICY_WIND
	db 46, HYDRO_PUMP
	db 50, HAIL
	db 54, RAIN_DANCE
	db 58, SCALD
	db 0

ArcanineEvosMoves:
; Evolutions
	db 0
; Learnset
	db 28, FIRE_FANG
	db 32, WILL_O_WISP
	db 0

MewEvosMoves:
; Evolutions
	db 0
; Learnset
	db 10, TRANSFORM
	db 16, EXTRASENSORY
	db 20, MEGA_PUNCH
	db 24, ZEN_HEADBUTT
	db 30, METRONOME
	db 40, PSYCHIC_M
	db 0

GyaradosEvosMoves:
; Evolutions
	db 0
; Learnset
	db 20, BITE
	db 25, DRAGON_RAGE
	db 32, LEER
	db 36, DRAGON_DANCE
	db 41, HYDRO_PUMP
	db 45, DRAGON_PULSE
	db 52, HYPER_BEAM
	db 56, DRAGON_CLAW
	db 60, SCALD
	db 64, RAIN_DANCE
	db 68, DRAGON_BREATH
	db 72, TWISTER
	db 76, OUTRAGE
	db 80, DRAGON_TAIL
	db 84, CRUNCH
	db 0

ShellderEvosMoves:
; Evolutions
	db EVOLVE_ITEM, WATER_STONE, 1, CLOYSTER
	db 0
; Learnset
	db 18, SUPERSONIC
	db 23, CLAMP
	db 30, AURORA_BEAM
	db 34, IRON_DEFENSE
	db 39, LEER
	db 50, ICE_BEAM
	db 0

TentacoolEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 30, TENTACRUEL
	db 0
; Learnset
	db 7, SUPERSONIC
	db 13, WRAP
	db 18, POISON_STING
	db 22, WATER_GUN
	db 27, CONSTRICT
	db 33, BARRIER
	db 40, SCREECH
	db 44, TOXIC_SPIKES
	db 48, HYDRO_PUMP
	db 52, RAIN_DANCE
	db 0

GastlyEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 25, HAUNTER
	db 0
; Learnset
	db 18, TOXIC_SPIKES
	db 22, SHADOW_CLAW
	db 27, HYPNOSIS
	db 28, SPITE
	db 35, DREAM_EATER
	db 39, OMINOUS_WIND
	db 43, DARK_PULSE
	db 47, NASTY_PLOT
	db 51, SUCKER_PUNCH
	db 55, SHADOW_SNEAK
	db 59, SHADOW_BALL
	db 0

ScytherEvosMoves:
; Evolutions
	db 0
; Learnset
	db 17, LEER
	db 20, FOCUS_ENERGY
	db 24, DOUBLE_TEAM
	db 28, STEEL_WING
	db 29, SLASH
	db 35, SWORDS_DANCE
	db 42, AGILITY
	db 46, BUG_BITE
	db 50, WING_ATTACK
	db 54, SHADOW_CLAW
	db 58, METAL_CLAW
	db 62, NIGHT_SLASH
	db 66, GUILLOTINE
	db 70, X_SCISSOR
	db 74, AERIAL_ACE
	db 0

StaryuEvosMoves:
; Evolutions
	db EVOLVE_ITEM, WATER_STONE, 1, STARMIE
	db 0
; Learnset
	db 13, FLASH_CANNON
	db 17, WATER_GUN
	db 22, HARDEN
	db 27, RECOVER
	db 32, SWIFT
	db 37, MINIMIZE
	db 42, LIGHT_SCREEN
	db 47, HYDRO_PUMP
	db 0

BlastoiseEvosMoves:
; Evolutions
	db 0
; Learnset
	db 24, BITE
	db 31, WITHDRAW
	db 36, AQUA_TAIL
	db 42, SKULL_BASH
	db 52, HYDRO_PUMP
	db 0

PinsirEvosMoves:
; Evolutions
	db 0
; Learnset
	db 17, X_SCISSOR
	db 21, BIND
	db 25, SEISMIC_TOSS
	db 30, GUILLOTINE
	db 36, FOCUS_ENERGY
	db 43, HARDEN
	db 49, SLASH
	db 54, SWORDS_DANCE
	db 58, BUG_BITE
	db 0

TangelaEvosMoves:
; Evolutions
	db 0
; Learnset
	db 24, BIND
	db 27, ABSORB
	db 28, COTTON_SPORE
	db 29, VINE_WHIP
	db 32, POISONPOWDER
	db 36, STUN_SPORE
	db 39, SLEEP_POWDER
	db 45, SLAM
	db 48, GROWTH
	db 52, ENERGY_BALL
	db 56, LEAF_BLADE
	db 0

HoOhEvosMoves:
; Evolutions
	db 0
; Learnset
	db 18, HEAT_WAVE
	db 22, WING_ATTACK
	db 33, RECOVER
	db 45, FLAMETHROWER
	db 66, FIRE_BLAST
	db 77, SKY_ATTACK
	db 0

MissingNo20EvosMoves:
	db 0
; Learnset
	db 5, DISABLE
	db 12, CONFUSION
	db 18, SCREECH
	db 24, PSYBEAM
	db 30, MIMIC
	db 34, FEINT_ATTACK
	db 38, FAKE_TEARS
	db 42, PSYCHIC_M
	db 46, NIGHT_SLASH
	db 50, METRONOME
	db 52, CRUNCH
	db 58, SUCKER_PUNCH
	db 64, NASTY_PLOT
	db 70, DARK_PULSE
	db 0

GrowlitheEvosMoves:
; Evolutions
	db EVOLVE_ITEM, FIRE_STONE, 1, ARCANINE
	db 0
; Learnset
	db 18, EMBER
	db 23, LEER
	db 30, TAKE_DOWN
	db 34, WILL_O_WISP
	db 39, AGILITY
	db 43, FIRE_FANG
	db 50, FLAMETHROWER
	db 0

OnixEvosMoves:
; Evolutions
	db 0
; Learnset
	db 15, BIND
	db 19, ROCK_THROW
	db 25, RAGE
	db 28, SANDSTORM
	db 33, SLAM
	db 36, IRON_DEFENSE
	db 43, HARDEN
	db 47, BULLDOZE
	db 51, MUD_SPORT
	db 55, POWER_GEM
	db 59, ROCK_POLISH
	db 63, ROCK_BLAST
	db 70, STONE_EDGE
	db 86, GLARE
	db 0

FearowEvosMoves:
; Evolutions
	db 0
; Learnset
	db 15, FURY_ATTACK
	db 25, MIRROR_MOVE
	db 30, FACADE
	db 34, DRILL_PECK
	db 38, AIR_CUTTER
	db 43, AGILITY
	db 47, STEEL_WING
	db 51, FEINT_ATTACK
	db 55, FEATHER_DANCE
	db 0

PidgeyEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 18, PIDGEOTTO
	db 0
; Learnset
	db 5, SAND_ATTACK
	db 12, QUICK_ATTACK
	db 19, WHIRLWIND
	db 23, FACADE
	db 28, WING_ATTACK
	db 32, AERIAL_ACE
	db 36, AGILITY
	db 40, FEATHER_DANCE
	db 44, MIRROR_MOVE
	db 48, OMINOUS_WIND
	db 52, TWISTER
	db 0

SlowpokeEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 37, SLOWBRO
	db 0
; Learnset
	db 18, DISABLE
	db 22, HEADBUTT
	db 27, GROWL
	db 33, WATER_GUN
	db 40, AMNESIA
	db 44, CALM_MIND
	db 48, PSYCHIC_M
	db 52, AQUA_TAIL
	db 0

KadabraEvosMoves:
; Evolutions
	db EVOLVE_TRADE, 1, ALAKAZAM
	db 0
; Learnset
	db 16, CONFUSION
	db 20, DISABLE
	db 27, PSYBEAM
	db 31, RECOVER
	db 38, PSYCHIC_M
	db 42, REFLECT
	db 46, FEINT_ATTACK
	db 50, ENCORE
	db 54, DARK_PULSE
	db 58, NASTY_PLOT
	db 0

GravelerEvosMoves:
; Evolutions
	db EVOLVE_TRADE, 1, GOLEM
	db 0
; Learnset
	db 16, ROCK_THROW
	db 21, SELFDESTRUCT
	db 25, EARTH_POWER
	db 29, HARDEN
	db 36, EARTHQUAKE
	db 43, EXPLOSION
	db 47, ROCK_TOMB
	db 51, ROCK_BLAST
	db 55, IRON_HEAD
	db 59, METEOR_MASH
	db 0

ChanseyEvosMoves:
; Evolutions
	db 0
; Learnset
	db 12, DOUBLESLAP
	db 24, SING
	db 30, GROWL
	db 38, MINIMIZE
	db 44, DEFENSE_CURL
	db 48, LIGHT_SCREEN
	db 54, DOUBLE_EDGE
	db 0

MachokeEvosMoves:
; Evolutions
	db EVOLVE_TRADE, 1, MACHAMP
	db 0
; Learnset
	db 28, BULK_UP
	db 32, BRICK_BREAK
	db 36, FOCUS_ENERGY
	db 40, MACH_PUNCH
	db 44, SEISMIC_TOSS
	db 52, SUBMISSION
	db 0

MrMimeEvosMoves:
; Evolutions
	db 0
; Learnset
	db 11, ZEN_HEADBUTT
	db 19, EXTRASENSORY
	db 23, LIGHT_SCREEN
	db 27, CALM_MIND
	db 31, DOUBLESLAP
	db 35, PLAY_ROUGH
	db 39, MEDITATE
	db 43, DAZZLING_GLEAM
	db 47, SUBSTITUTE
	db 51, DRAINING_KISS
	db 55, KINESIS
	db 0

HitmonleeEvosMoves:
; Evolutions
	db 0
; Learnset
	db 33, ROLLING_KICK
	db 38, JUMP_KICK
	db 43, FOCUS_ENERGY
	db 48, HI_JUMP_KICK
	db 53, MEGA_KICK
	db 57, BULK_UP
	db 61, BRICK_BREAK
	db 65, LOW_KICK
	db 0

HitmonchanEvosMoves:
; Evolutions
	db 0
; Learnset
	db 28, MACH_PUNCH
	db 33, FIRE_PUNCH
	db 38, ICE_PUNCH
	db 43, THUNDERPUNCH
	db 48, MEGA_PUNCH
	db 53, COUNTER
	db 57, DIZZY_PUNCH
	db 61, BULK_UP
	db 65, KARATE_CHOP
	db 0

ArbokEvosMoves:
; Evolutions
	db 0
; Learnset
	db 17, BITE
	db 23, SUCKER_PUNCH
	db 27, GLARE
	db 28, SLUDGE_BOMB
	db 32, DRAGON_TAIL
	db 36, SCREECH
	db 40, CRUNCH
	db 47, ACID
	db 51, HYPER_FANG
	db 0

ParasectEvosMoves:
; Evolutions
	db 0
; Learnset
	db 26, BUG_BITE
	db 30, SPORE
	db 34, BUG_BUZZ
	db 39, SLASH
	db 44, QUIVER_DANCE
	db 48, GROWTH
	db 52, COTTON_SPORE
	db 0

PsyduckEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 33, GOLDUCK
	db 0
; Learnset
	db 18, AQUA_TAIL
	db 24, ICE_PUNCH
	db 28, TAIL_WHIP
	db 31, DISABLE
	db 36, CONFUSION
	db 43, FURY_SWIPES
	db 47, RAIN_DANCE
	db 52, HYDRO_PUMP
	db 0

DrowzeeEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 26, HYPNO
	db 0
; Learnset
	db 12, DISABLE
	db 17, CONFUSION
	db 24, HEADBUTT
	db 29, POISON_GAS
	db 32, PSYCHIC_M
	db 37, MEDITATE
	db 41, CALM_MIND
	db 45, DARK_PULSE
	db 49, NASTY_PLOT
	db 53, NIGHT_SHADE
	db 57, KINESIS
	db 61, SHADOW_BALL
	db 65, SPITE
	db 0

GolemEvosMoves:
; Evolutions
	db 0
; Learnset
	db 16, ROCK_THROW
	db 21, SELFDESTRUCT
	db 28, ROCK_POLISH
	db 29, HARDEN
	db 36, EARTHQUAKE
	db 43, EXPLOSION
	db 47, EARTH_POWER
	db 51, ROCK_TOMB
	db 55, ROCK_BLAST
	db 59, IRON_HEAD
	db 63, METEOR_MASH
	db 0

MissingNo32EvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MagmarEvosMoves:
; Evolutions
	db 0
; Learnset
	db 27, WILL_O_WISP
	db 31, HEAT_WAVE
	db 36, LEER
	db 39, CONFUSE_RAY
	db 43, FIRE_PUNCH
	db 48, SMOKESCREEN
	db 52, SMOG
	db 55, FLAMETHROWER
	db 0

MissingNo34EvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

ElectabuzzEvosMoves:
; Evolutions
	db 0
; Learnset
	db 18, THUNDER_FANG
	db 22, CHARGE
	db 26, DISCHARGE
	db 34, THUNDERSHOCK
	db 37, SCREECH
	db 42, THUNDERPUNCH
	db 49, LIGHT_SCREEN
	db 54, THUNDER
	db 0

MagnetonEvosMoves:
; Evolutions
	db 0
; Learnset
	db 28, METAL_SOUND
	db 29, SUPERSONIC
	db 36, VICEGRIP
	db 36, CHARGE
	db 38, THUNDER_WAVE
	db 42, FLASH_CANNON
	db 46, SWIFT
	db 50, IRON_HEAD
	db 54, SCREECH
	db 58, IRON_DEFENSE
	db 62, METEOR_MASH
	db 0

KoffingEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 35, WEEZING
	db 0
; Learnset
	db 22, METAL_SOUND
	db 26, POISON_GAS
	db 32, SLUDGE
	db 37, SMOKESCREEN
	db 40, SELFDESTRUCT
	db 45, HAZE
	db 48, EXPLOSION
	db 52, ACID_ARMOR
	db 56, FLASH_CANNON
	db 60, TOXIC_SPIKES
	db 0

MissingNo38EvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MankeyEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 28, PRIMEAPE
	db 0
; Learnset
	db 9, LOW_KICK
	db 15, KARATE_CHOP
	db 21, FURY_SWIPES
	db 27, FOCUS_ENERGY
	db 33, SEISMIC_TOSS
	db 39, THRASH
	db 45, SCREECH
	db 49, BRICK_BREAK
	db 53, MACH_PUNCH
	db 57, BULK_UP
	db 61, SUCKER_PUNCH
	db 65, JUMP_KICK
	db 69, ROLLING_KICK
	db 75, HI_JUMP_KICK
	db 0

SeelEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 34, DEWGONG
	db 0
; Learnset
	db 22, AQUA_TAIL
	db 30, GROWL
	db 35, AURORA_BEAM
	db 40, REST
	db 45, TAKE_DOWN
	db 50, ICE_BEAM
	db 0

DiglettEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 26, DUGTRIO
	db 0
; Learnset
	db 15, GROWL
	db 19, DIG
	db 24, SAND_ATTACK
	db 31, SLASH
	db 35, MUD_SPORT
	db 40, EARTHQUAKE
	db 44, EARTH_POWER
	db 0

TaurosEvosMoves:
; Evolutions
	db 0
; Learnset
	db 21, STOMP
	db 28, TAIL_WHIP
	db 35, LEER
	db 44, RAGE
	db 51, TAKE_DOWN
	db 0

MissingNo3DEvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MissingNo3EEvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MissingNo3FEvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

FarfetchdEvosMoves:
; Evolutions
	db 0
; Learnset
	db 7, LEER
	db 15, FURY_ATTACK
	db 23, SWORDS_DANCE
	db 27, FEATHER_DANCE
	db 31, AGILITY
	db 35, STEEL_WING
	db 39, SLASH
	db 43, MIRROR_MOVE
	db 47, AERIAL_ACE
	db 51, AIR_CUTTER
	db 0

VenonatEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 31, VENOMOTH
	db 0
; Learnset
	db 11, SUPERSONIC
	db 19, CONFUSION
	db 22, POISONPOWDER
	db 27, LEECH_LIFE
	db 30, STUN_SPORE
	db 35, PSYBEAM
	db 38, SLEEP_POWDER
	db 43, PSYCHIC_M
	db 47, BUG_BUZZ
	db 51, POISON_JAB
	db 0

DragoniteEvosMoves:
; Evolutions
	db 0
; Learnset
	db 35, SLAM
	db 45, DRAGON_RAGE
	db 55, DRAGON_BREATH
	db 60, HYPER_BEAM
	db 64, DRAGON_PULSE
	db 68, DRAGON_CLAW
	db 72, DRAGON_DANCE
	db 76, TWISTER
	db 80, OUTRAGE
	db 84, DRAGON_TAIL
	db 0

MissingNo43EvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MissingNo44EvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MissingNo45EvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

DoduoEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 31, DODRIO
	db 0
; Learnset
	db 20, GROWL
	db 24, FURY_ATTACK
	db 30, DRILL_PECK
	db 36, RAGE
	db 40, TRI_ATTACK
	db 44, AGILITY
	db 48, FEATHER_DANCE
	db 0

PoliwagEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 25, POLIWHIRL
	db 0
; Learnset
	db 12, BRICK_BREAK
	db 16, HYPNOSIS
	db 19, WATER_GUN
	db 25, DOUBLESLAP
	db 31, BODY_SLAM
	db 38, AMNESIA
	db 45, HYDRO_PUMP
	db 49, ROLLING_KICK
	db 53, MACH_PUNCH
	db 0

JynxEvosMoves:
; Evolutions
	db 0
; Learnset
	db 18, LICK
	db 23, DOUBLESLAP
	db 27, ICE_SHARD
	db 31, ICE_PUNCH
	db 35, HAIL
	db 39, BODY_SLAM
	db 43, ZEN_HEADBUTT
	db 47, THRASH
	db 51, EXTRASENSORY
	db 58, BLIZZARD
	db 0

MoltresEvosMoves:
; Evolutions
	db 0
; Learnset
	db 51, LEER
	db 55, AGILITY
	db 60, SKY_ATTACK
	db 64, WILL_O_WISP
	db 68, HEAT_WAVE
	db 0

ArticunoEvosMoves:
; Evolutions
	db 0
; Learnset
	db 51, BLIZZARD
	db 55, AGILITY
	db 60, MIST
	db 64, ICY_WIND
	db 68, ICE_SHARD
	db 72, HAIL
	db 0

ZapdosEvosMoves:
; Evolutions
	db 0
; Learnset
	db 51, THUNDER
	db 55, AGILITY
	db 60, LIGHT_SCREEN
	db 64, DISCHARGE
	db 68, THUNDER_FANG
	db 72, CHARGE
	db 0

DittoEvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MeowthEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 28, PERSIAN
	db 0
; Learnset
	db 12, BITE
	db 17, PAY_DAY
	db 24, SCREECH
	db 28, SHADOW_CLAW
	db 33, FURY_SWIPES
	db 37, SPITE
	db 44, SLASH
	db 48, SHADOW_SNEAK
	db 52, CRUNCH
	db 56, DARK_PULSE
	db 60, NASTY_PLOT
	db 64, FEINT_ATTACK
	db 86, HYPER_FANG
	db 90, SUPER_FANG
	db 0

KrabbyEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 28, KINGLER
	db 0
; Learnset
	db 16, CRUSH_CLAW
	db 20, VICEGRIP
	db 25, GUILLOTINE
	db 30, STOMP
	db 35, CRABHAMMER
	db 40, HARDEN
	db 44, CLAMP
	db 48, X_SCISSOR
	db 0

MissingNo4FEvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MissingNo50EvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MissingNo51EvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

VulpixEvosMoves:
; Evolutions
	db EVOLVE_ITEM, FIRE_STONE, 1, NINETALES
	db 0
; Learnset
	db 16, QUICK_ATTACK
	db 21, ROAR
	db 28, CONFUSE_RAY
	db 35, FLAMETHROWER
	db 42, FIRE_SPIN
	db 46, DAZZLING_GLEAM
	db 50, CHARM
	db 54, MOONBLAST
	db 58, BABY_DOLL_EYES
	db 62, FAKE_TEARS
	db 66, FIRE_FANG
	db 0

NinetalesEvosMoves:
; Evolutions
	db 0
; Learnset
	db 20, BABY_DOLL_EYES
	db 24, DAZZLING_GLEAM
	db 28, WILL_O_WISP
	db 32, FIRE_FANG
	db 36, FAKE_TEARS
	db 40, CHARM
	db 44, MOONBLAST
	db 0

PikachuEvosMoves:
; Evolutions
	db EVOLVE_ITEM, THUNDER_STONE, 1, RAICHU
	db EVOLVE_ITEM, SPECIAL_STONE, 1, RAICHU
	db 0
; Learnset
	db 6, TAIL_WHIP
	db 8, THUNDER_WAVE
	db 11, QUICK_ATTACK
	db 15, DOUBLE_TEAM
	db 20, SLAM
	db 26, THUNDERBOLT
	db 33, AGILITY
	db 37, THUNDER_FANG
	db 41, THUNDER
	db 45, DISCHARGE
	db 50, LIGHT_SCREEN
	db 54, CHARGE
	db 0

RaichuEvosMoves:
; Evolutions
	db 0
; Learnset
	db 28, THUNDER_FANG
	db 32, DISCHARGE
	db 36, CHARGE
	db 40, THUNDERPUNCH
	db 0

MissingNo56EvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MissingNo57EvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

DratiniEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 30, DRAGONAIR
	db 0
; Learnset
	db 10, THUNDER_WAVE
	db 16, DRAGON_CLAW
	db 20, AGILITY
	db 24, DRAGON_PULSE
	db 30, SLAM
	db 34, DRAGON_DANCE
	db 40, DRAGON_RAGE
	db 44, DRAGON_BREATH
	db 50, HYPER_BEAM
	db 54, TWISTER
	db 58, OUTRAGE
	db 62, DRAGON_TAIL
	db 66, GLARE
	db 0

DragonairEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 55, DRAGONITE
	db 0
; Learnset
	db 20, AGILITY
	db 30, DRAGON_BREATH
	db 35, SLAM
	db 39, DRAGON_PULSE
	db 45, DRAGON_RAGE
	db 49, DRAGON_CLAW
	db 55, HYPER_BEAM
	db 59, DRAGON_DANCE
	db 63, TWISTER
	db 67, OUTRAGE
	db 71, DRAGON_TAIL
	db 0

KabutoEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 40, KABUTOPS
	db 0
; Learnset
	db 30, IRON_DEFENSE
	db 34, ABSORB
	db 39, SLASH
	db 44, LEER
	db 49, HYDRO_PUMP
	db 53, METAL_CLAW
	db 57, NIGHT_SLASH
	db 61, CRABHAMMER
	db 65, BONEMERANG
	db 69, STONE_EDGE
	db 73, POWER_GEM
	db 77, ROCK_TOMB
	db 81, ROCK_POLISH
	db 85, X_SCISSOR
	db 0

KabutopsEvosMoves:
; Evolutions
	db 0
; Learnset
	db 28, METAL_CLAW
	db 39, SLASH
	db 46, LEER
	db 53, HYDRO_PUMP
	db 57, X_SCISSOR
	db 61, STONE_EDGE
	db 65, ROCK_POLISH
	db 69, POWER_GEM
	db 73, ROCK_TOMB
	db 77, IRON_DEFENSE
	db 81, NIGHT_SLASH
	db 85, SHARPEN
	db 0

HorseaEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 32, SEADRA
	db 0
; Learnset
	db 11, PIN_MISSILE
	db 15, SCALD
	db 19, SMOKESCREEN
	db 24, LEER
	db 30, WATER_GUN
	db 37, AGILITY
	db 41, WATERFALL
	db 45, HYDRO_PUMP
	db 49, BARRAGE
	db 0

SeadraEvosMoves:
; Evolutions
	db 0
; Learnset
	db 24, LEER
	db 30, WATER_GUN
	db 34, SCALD
	db 41, AGILITY
	db 45, SPIKE_CANNON
	db 52, HYDRO_PUMP
	db 56, CRABHAMMER
	db 0

MissingNo5EEvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MissingNo5FEvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

SandshrewEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 22, SANDSLASH
	db 0
; Learnset
	db 10, SAND_ATTACK
	db 17, SLASH
	db 24, POISON_STING
	db 31, SWIFT
	db 38, FURY_SWIPES
	db 42, CRUSH_CLAW
	db 46, BULLDOZE
	db 50, METAL_CLAW
	db 54, BONE_CLUB
	db 58, BONEMERANG
	db 62, SHARPEN
	db 0

SandslashEvosMoves:
; Evolutions
	db 0
; Learnset
	db 17, SLASH
	db 23, METAL_CLAW
	db 27, POISON_STING
	db 28, MUD_SPORT
	db 32, CRUSH_CLAW
	db 36, SWIFT
	db 40, BULLDOZE
	db 47, FURY_SWIPES
	db 0

OmanyteEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 40, OMASTAR
	db 0
; Learnset
	db 30, CLAMP
	db 34, HORN_ATTACK
	db 39, LEER
	db 46, SPIKE_CANNON
	db 53, HYDRO_PUMP
	db 57, STONE_EDGE
	db 61, POWER_GEM
	db 65, ROCK_TOMB
	db 69, ROCK_POLISH
	db 73, SANDSTORM
	db 0

OmastarEvosMoves:
; Evolutions
	db 0
; Learnset
	db 39, LEER
	db 44, SPIKE_CANNON
	db 49, HYDRO_PUMP
	db 53, SANDSTORM
	db 57, STONE_EDGE
	db 61, ROCK_POLISH
	db 65, POWER_GEM
	db 69, ROCK_TOMB
	db 0

JigglypuffEvosMoves:
; Evolutions
	db EVOLVE_ITEM, MOON_STONE, 1, WIGGLYTUFF
	db 0
; Learnset
	db 9, POUND
	db 14, DISABLE
	db 19, DEFENSE_CURL
	db 24, DOUBLESLAP
	db 29, REST
	db 34, BODY_SLAM
	db 39, DOUBLE_EDGE
	db 47, ENCORE
	db 51, PLAY_ROUGH
	db 55, DAZZLING_GLEAM
	db 59, CHARM
	db 63, FAIRY_WIND
	db 70, DRAINING_KISS
	db 74, MOONBLAST
	db 78, BABY_DOLL_EYES
	db 0

WigglytuffEvosMoves:
; Evolutions
	db 0
; Learnset
	db 16, BABY_DOLL_EYES
	db 20, FAIRY_WIND
	db 24, DAZZLING_GLEAM
	db 28, ENCORE
	db 32, FACADE
	db 36, PLAY_ROUGH
	db 40, CHARM
	db 44, DRAINING_KISS
	db 48, MOONBLAST
	db 52, LOVELY_KISS
	db 0

EeveeEvosMoves:
; Evolutions
	db EVOLVE_ITEM, FIRE_STONE, 1, FLAREON
	db EVOLVE_ITEM, THUNDER_STONE, 1, JOLTEON
	db EVOLVE_ITEM, WATER_STONE, 1, VAPOREON
	db 0
; Learnset
	db 8, SAND_ATTACK
	db 16, GROWL
	db 23, QUICK_ATTACK
	db 30, BITE
	db 36, FOCUS_ENERGY
	db 42, TAKE_DOWN
	db 0

FlareonEvosMoves:
; Evolutions
	db 0
; Learnset
	db 8, SAND_ATTACK
	db 12, HEAT_WAVE
	db 30, BITE
	db 36, FIRE_SPIN
	db 42, SMOG
	db 47, LEER
	db 52, FLAMETHROWER
	db 56, WILL_O_WISP
	db 0

JolteonEvosMoves:
; Evolutions
	db 0
; Learnset
	db 8, SAND_ATTACK
	db 12, DISCHARGE
	db 30, DOUBLE_KICK
	db 36, PIN_MISSILE
	db 42, THUNDER_WAVE
	db 47, AGILITY
	db 52, THUNDER
	db 56, CHARGE
	db 0

VaporeonEvosMoves:
; Evolutions
	db 0
; Learnset
	db 8, SAND_ATTACK
	db 30, BITE
	db 36, AURORA_BEAM
	db 42, HAZE
	db 42, MIST
	db 47, ACID_ARMOR
	db 52, HYDRO_PUMP
	db 0

MachopEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 28, MACHOKE
	db 0
; Learnset
	db 16, BRICK_BREAK
	db 20, LOW_KICK
	db 25, LEER
	db 32, FOCUS_ENERGY
	db 39, SEISMIC_TOSS
	db 46, SUBMISSION
	db 50, COMET_PUNCH
	db 54, DIZZY_PUNCH
	db 58, BULK_UP
	db 62, MACH_PUNCH
	db 0

ZubatEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 22, GOLBAT
	db 0
; Learnset
	db 10, SUPERSONIC
	db 15, BITE
	db 21, CONFUSE_RAY
	db 28, WING_ATTACK
	db 32, CRUSH_CLAW
	db 36, HAZE
	db 40, AIR_CUTTER
	db 44, GUST
	db 48, SHADOW_SNEAK
	db 0

EkansEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 22, ARBOK
	db 0
; Learnset
	db 10, POISON_STING
	db 17, BITE
	db 24, GLARE
	db 31, SCREECH
	db 38, ACID
	db 42, SLUDGE_BOMB
	db 46, DRAGON_TAIL
	db 50, CRUNCH
	db 54, SUCKER_PUNCH
	db 58, SLUDGE
	db 62, CONSTRICT
	db 66, SUPER_FANG
	db 0

ParasEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 24, PARASECT
	db 0
; Learnset
	db 9, BUG_BUZZ
	db 13, STUN_SPORE
	db 20, LEECH_LIFE
	db 27, SPORE
	db 34, SLASH
	db 41, GROWTH
	db 45, BUG_BITE
	db 49, COTTON_SPORE
	db 53, TWINEEDLE
	db 57, STRING_SHOT
	db 0

PoliwhirlEvosMoves:
; Evolutions
	db EVOLVE_ITEM, WATER_STONE, 1, POLIWRATH
	db 0
; Learnset
	db 26, DOUBLESLAP
	db 33, BODY_SLAM
	db 37, BRICK_BREAK
	db 41, AMNESIA
	db 45, MACH_PUNCH
	db 49, HYDRO_PUMP
	db 0

PoliwrathEvosMoves:
; Evolutions
	db 0
; Learnset
	db 28, MACH_PUNCH
	db 32, BRICK_BREAK
	db 38, JUMP_KICK
	db 42, HI_JUMP_KICK
	db 0

WeedleEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 7, KAKUNA
	db 0
; Learnset
	db 14, BUG_BUZZ
	db 18, SLUDGE_BOMB
	db 25, SPORE
	db 0

KakunaEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 10, BEEDRILL
	db 0
; Learnset
	db 0

BeedrillEvosMoves:
; Evolutions
	db 0
; Learnset
	db 16, FOCUS_ENERGY
	db 20, TWINEEDLE
	db 25, RAGE
	db 30, PIN_MISSILE
	db 35, AGILITY
	db 39, SLUDGE_BOMB
	db 43, BUG_BUZZ
	db 47, QUIVER_DANCE
	db 0

MissingNo73EvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

DodrioEvosMoves:
; Evolutions
	db 0
; Learnset
	db 30, DRILL_PECK
	db 34, FEATHER_DANCE
	db 39, RAGE
	db 45, TRI_ATTACK
	db 51, AGILITY
	db 0

PrimeapeEvosMoves:
; Evolutions
	db 0
; Learnset
	db 21, FURY_SWIPES
	db 27, FOCUS_ENERGY
	db 28, RAGE
	db 32, BRICK_BREAK
	db 37, SEISMIC_TOSS
	db 41, MACH_PUNCH
	db 45, SCREECH
	db 46, THRASH
	db 50, BULK_UP
	db 54, SUCKER_PUNCH
	db 0

DugtrioEvosMoves:
; Evolutions
	db 0
; Learnset
	db 24, SAND_ATTACK
	db 31, EARTH_POWER
	db 35, SLASH
	db 39, MUD_SPORT
	db 47, EARTHQUAKE
	db 0

VenomothEvosMoves:
; Evolutions
	db 0
; Learnset
	db 22, POISONPOWDER
	db 27, LEECH_LIFE
	db 28, BUG_BUZZ
	db 30, STUN_SPORE
	db 34, POISON_JAB
	db 38, PSYBEAM
	db 43, SLEEP_POWDER
	db 50, PSYCHIC_M
	db 54, QUIVER_DANCE
	db 0

DewgongEvosMoves:
; Evolutions
	db 0
; Learnset
	db 34, HAIL
	db 38, ICY_WIND
	db 44, REST
	db 50, TAKE_DOWN
	db 56, ICE_BEAM
	db 60, AQUA_TAIL
	db 64, ICE_SHARD
	db 0

MissingNo79EvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MissingNo7AEvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

CaterpieEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 7, METAPOD
	db 0
; Learnset
	db 14, BUG_BITE
	db 18, BUG_BUZZ
	db 25, TWINEEDLE
	db 29, SPORE
	db 0

MetapodEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 10, BUTTERFREE
	db 0
; Learnset
	db 0

ButterfreeEvosMoves:
; Evolutions
	db 0
; Learnset
	db 13, POISONPOWDER
	db 14, STUN_SPORE
	db 15, SLEEP_POWDER
	db 18, SUPERSONIC
	db 23, WHIRLWIND
	db 28, GUST
	db 28, QUIVER_DANCE
	db 34, PSYBEAM
	db 38, BUG_BUZZ
	db 42, BUG_BITE
	db 46, OMINOUS_WIND
	db 50, FAIRY_WIND
	db 0

MachampEvosMoves:
; Evolutions
	db 0
; Learnset
	db 28, BULK_UP
	db 32, BRICK_BREAK
	db 36, FOCUS_ENERGY
	db 40, MACH_PUNCH
	db 44, SEISMIC_TOSS
	db 52, SUBMISSION
	db 0

MissingNo7FEvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

GolduckEvosMoves:
; Evolutions
	db 0
; Learnset
	db 28, FEATHER_DANCE
	db 36, RAIN_DANCE
	db 39, CONFUSION
	db 43, AQUA_TAIL
	db 48, FURY_SWIPES
	db 59, HYDRO_PUMP
	db 0

HypnoEvosMoves:
; Evolutions
	db 0
; Learnset
	db 24, HEADBUTT
	db 29, SPITE
	db 33, POISON_GAS
	db 37, PSYCHIC_M
	db 43, MEDITATE
	db 47, CALM_MIND
	db 51, DARK_PULSE
	db 55, NASTY_PLOT
	db 0

GolbatEvosMoves:
; Evolutions
	db 0
; Learnset
	db 10, SUPERSONIC
	db 21, CONFUSE_RAY
	db 28, CRUSH_CLAW
	db 32, WING_ATTACK
	db 36, AIR_CUTTER
	db 43, HAZE
	db 47, SHADOW_SNEAK
	db 0

MewtwoEvosMoves:
; Evolutions
	db 0
; Learnset
	db 63, BARRIER
	db 70, RECOVER
	db 75, MIST
	db 81, AMNESIA
	db 85, ZEN_HEADBUTT
	db 89, EXTRASENSORY
	db 0

SnorlaxEvosMoves:
; Evolutions
	db 0
; Learnset
	db 35, BODY_SLAM
	db 41, HARDEN
	db 48, DOUBLE_EDGE
	db 56, HYPER_BEAM
	db 0

MagikarpEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 20, GYARADOS
	db 0
; Learnset
	db 15, TACKLE
	db 0

MissingNo86EvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MissingNo87EvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MukEvosMoves:
; Evolutions
	db 0
; Learnset
	db 33, MINIMIZE
	db 37, SLUDGE
	db 41, TOXIC_SPIKES
	db 45, HARDEN
	db 53, SCREECH
	db 60, ACID_ARMOR
	db 0

MissingNo8AEvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

KinglerEvosMoves:
; Evolutions
	db 0
; Learnset
	db 25, GUILLOTINE
	db 30, CRUSH_CLAW
	db 34, STOMP
	db 38, X_SCISSOR
	db 42, CRABHAMMER
	db 49, HARDEN
	db 0

CloysterEvosMoves:
; Evolutions
	db 0
; Learnset
	db 28, ICE_SHARD
	db 32, IRON_DEFENSE
	db 36, ICY_WIND
	db 50, SPIKE_CANNON
	db 0

MissingNo8CEvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

ElectrodeEvosMoves:
; Evolutions
	db 0
; Learnset
	db 22, SELFDESTRUCT
	db 29, LIGHT_SCREEN
	db 34, METAL_SOUND
	db 40, SWIFT
	db 44, THUNDER_FANG
	db 50, EXPLOSION
	db 0

ClefableEvosMoves:
; Evolutions
	db 0
; Learnset
	db 12, BABY_DOLL_EYES
	db 16, DRAINING_KISS
	db 20, CHARM
	db 24, PLAY_ROUGH
	db 28, ENCORE
	db 32, FAKE_TEARS
	db 36, METEOR_MASH
	db 40, DAZZLING_GLEAM
	db 44, FAIRY_WIND
	db 48, MOONBLAST
	db 52, LOVELY_KISS
	db 0

WeezingEvosMoves:
; Evolutions
	db 0
; Learnset
	db 35, METAL_SOUND
	db 39, SMOKESCREEN
	db 43, SELFDESTRUCT
	db 49, HAZE
	db 53, EXPLOSION
	db 57, FLASH_CANNON
	db 61, TOXIC_SPIKES
	db 65, SONICBOOM
	db 0

PersianEvosMoves:
; Evolutions
	db 0
; Learnset
	db 17, PAY_DAY
	db 37, FURY_SWIPES
	db 41, CRUSH_CLAW
	db 51, SLASH
	db 55, SHADOW_SNEAK
	db 59, CRUNCH
	db 63, NASTY_PLOT
	db 67, FEINT_ATTACK
	db 71, NIGHT_SLASH
	db 75, SUCKER_PUNCH
	db 79, FAKE_TEARS
	db 83, CHARM
	db 0

MarowakEvosMoves:
; Evolutions
	db 0
; Learnset
	db 18, HEADBUTT
	db 25, LEER
	db 29, EARTH_POWER
	db 33, FOCUS_ENERGY
	db 37, MUD_SPORT
	db 41, THRASH
	db 48, BONEMERANG
	db 55, RAGE
	db 0

GhostMarowakEvosMoves:
; No evolutions
	db 0
; Learnset
	db 6, SPITE
	db 10, CONFUSE_RAY
	db 14, NIGHT_SHADE
	db 18, SHADOW_SNEAK
	db 22, SHADOW_CLAW
	db 26, BONEMERANG
	db 30, OMINOUS_WIND
	db 36, SHADOW_BALL
	db 42, BULLDOZE
	db 48, EARTH_POWER
	db 54, EARTHQUAKE
	db 0

HaunterEvosMoves:
; Evolutions
	db EVOLVE_TRADE, 1, GENGAR
	db 0
; Learnset
	db 28, SHADOW_SNEAK
	db 29, HYPNOSIS
	db 33, SUCKER_PUNCH
	db 38, DREAM_EATER
	db 42, DARK_PULSE
	db 46, SPITE
	db 50, SHADOW_BALL
	db 54, TOXIC_SPIKES
	db 58, SHADOW_CLAW
	db 62, OMINOUS_WIND
	db 66, NASTY_PLOT
	db 0

AbraEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 16, KADABRA
	db 0
; Learnset
	db 14, DARK_PULSE
	db 18, ENCORE
	db 22, FEINT_ATTACK
	db 26, NIGHT_SHADE
	db 30, NASTY_PLOT
	db 34, SHADOW_BALL
	db 0

AlakazamEvosMoves:
; Evolutions
	db 0
; Learnset
	db 16, CONFUSION
	db 20, DISABLE
	db 27, PSYBEAM
	db 31, RECOVER
	db 38, PSYCHIC_M
	db 42, REFLECT
	db 46, FEINT_ATTACK
	db 50, ENCORE
	db 54, DARK_PULSE
	db 58, NASTY_PLOT
	db 0

PidgeottoEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 36, PIDGEOT
	db 0
; Learnset
	db 12, QUICK_ATTACK
	db 21, WHIRLWIND
	db 25, OMINOUS_WIND
	db 31, WING_ATTACK
	db 35, AERIAL_ACE
	db 40, AGILITY
	db 44, FACADE
	db 49, MIRROR_MOVE
	db 53, FEATHER_DANCE
	db 57, TWISTER
	db 0

PidgeotEvosMoves:
; Evolutions
	db 0
; Learnset
	db 21, WHIRLWIND
	db 28, AERIAL_ACE
	db 31, WING_ATTACK
	db 36, OMINOUS_WIND
	db 40, FACADE
	db 44, AGILITY
	db 48, FEATHER_DANCE
	db 54, MIRROR_MOVE
	db 58, TWISTER
	db 0

StarmieEvosMoves:
; Evolutions
	db 0
; Learnset
	db 28, POWER_GEM
	db 32, FLASH_CANNON
	db 36, CALM_MIND
	db 0

BulbasaurEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 16, IVYSAUR
	db 0
; Learnset
	db 7, LEECH_SEED
	db 13, VINE_WHIP
	db 20, POISONPOWDER
	db 27, RAZOR_LEAF
	db 34, GROWTH
	db 41, SLEEP_POWDER
	db 48, SOLARBEAM
	db 52, SLUDGE_BOMB
	db 56, LEAF_BLADE
	db 60, ENERGY_BALL
	db 64, PETAL_DANCE
	db 0

VenusaurEvosMoves:
; Evolutions
	db 0
; Learnset
	db 22, POISONPOWDER
	db 28, LEAF_BLADE
	db 30, RAZOR_LEAF
	db 34, SLUDGE_BOMB
	db 38, ENERGY_BALL
	db 43, GROWTH
	db 55, SLEEP_POWDER
	db 65, SOLARBEAM
	db 0

TentacruelEvosMoves:
; Evolutions
	db 0
; Learnset
	db 18, POISON_STING
	db 22, WATER_GUN
	db 27, CONSTRICT
	db 31, TOXIC_SPIKES
	db 35, BARRIER
	db 39, RAIN_DANCE
	db 43, SCREECH
	db 50, HYDRO_PUMP
	db 0

MissingNo9CEvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

GoldeenEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 33, SEAKING
	db 0
; Learnset
	db 15, SCALD
	db 19, SUPERSONIC
	db 24, HORN_ATTACK
	db 30, FURY_ATTACK
	db 37, WATERFALL
	db 45, HORN_DRILL
	db 54, AGILITY
	db 0

SeakingEvosMoves:
; Evolutions
	db 0
; Learnset
	db 24, HORN_ATTACK
	db 30, FURY_ATTACK
	db 34, SCALD
	db 39, WATERFALL
	db 48, HORN_DRILL
	db 54, AGILITY
	db 0

MissingNo9FEvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MissingNoA0EvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MissingNoA1EvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MissingNoA2EvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

PonytaEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 40, RAPIDASH
	db 0
; Learnset
	db 30, TAIL_WHIP
	db 32, STOMP
	db 35, GROWL
	db 39, FIRE_SPIN
	db 43, TAKE_DOWN
	db 48, AGILITY
	db 52, FIRE_FANG
	db 0

RapidashEvosMoves:
; Evolutions
	db 0
; Learnset
	db 39, FIRE_SPIN
	db 43, FIRE_FANG
	db 47, TAKE_DOWN
	db 55, AGILITY
	db 0

RattataEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 20, RATICATE
	db 0
; Learnset
	db 7, QUICK_ATTACK
	db 14, HYPER_FANG
	db 18, FACADE
	db 23, FOCUS_ENERGY
	db 27, CRUNCH
	db 34, SUPER_FANG
	db 0

RaticateEvosMoves:
; Evolutions
	db 0
; Learnset
	db 14, HYPER_FANG
	db 27, FOCUS_ENERGY
	db 32, FACADE
	db 36, CRUNCH
	db 41, SUPER_FANG
	db 0

NidorinoEvosMoves:
; Evolutions
	db EVOLVE_ITEM, MOON_STONE, 1, NIDOKING
	db 0
; Learnset
	db 12, DOUBLE_KICK
	db 19, POISON_STING
	db 27, FOCUS_ENERGY
	db 32, POISON_JAB
	db 36, FURY_ATTACK
	db 46, HORN_DRILL
	db 0

NidorinaEvosMoves:
; Evolutions
	db EVOLVE_ITEM, MOON_STONE, 1, NIDOQUEEN
	db 0
; Learnset
	db 12, DOUBLE_KICK
	db 19, POISON_STING
	db 27, TAIL_WHIP
	db 32, SLUDGE_BOMB
	db 36, BITE
	db 46, FURY_SWIPES
	db 0

GeodudeEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 25, GRAVELER
	db 0
; Learnset
	db 11, DEFENSE_CURL
	db 16, ROCK_THROW
	db 21, SELFDESTRUCT
	db 26, HARDEN
	db 31, EARTHQUAKE
	db 36, EXPLOSION
	db 40, EARTH_POWER
	db 44, ROCK_TOMB
	db 48, ROCK_BLAST
	db 52, IRON_HEAD
	db 56, METEOR_MASH
	db 0

PorygonEvosMoves:
; Evolutions
	db 0
; Learnset
	db 23, PSYBEAM
	db 28, RECOVER
	db 35, AGILITY
	db 42, TRI_ATTACK
	db 0

AerodactylEvosMoves:
; Evolutions
	db 0
; Learnset
	db 28, STONE_EDGE
	db 33, SUPERSONIC
	db 38, BITE
	db 45, TAKE_DOWN
	db 49, ROCK_BLAST
	db 54, HYPER_BEAM
	db 58, SANDSTORM
	db 62, STEEL_WING
	db 66, POWER_GEM
	db 70, DRAGON_CLAW
	db 74, AERIAL_ACE
	db 78, AIR_CUTTER
	db 82, ROCK_TOMB
	db 0

MissingNoACEvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MagnemiteEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 30, MAGNETON
	db 0
; Learnset
	db 17, IRON_HEAD
	db 21, SONICBOOM
	db 25, THUNDERSHOCK
	db 29, SUPERSONIC
	db 32, VICEGRIP
	db 35, THUNDER_WAVE
	db 41, SWIFT
	db 47, SCREECH
	db 51, METEOR_MASH
	db 55, METAL_SOUND
	db 59, IRON_DEFENSE
	db 63, FLASH_CANNON
	db 0

MissingNoAEEvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MissingNoAFEvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

CharmanderEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 16, CHARMELEON
	db 0
; Learnset
	db 9, EMBER
	db 15, LEER
	db 22, RAGE
	db 26, FIRE_FANG
	db 30, SLASH
	db 34, FIRE_PUNCH
	db 38, FLAMETHROWER
	db 42, ROAR
	db 46, FIRE_SPIN
	db 0

SquirtleEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 16, WARTORTLE
	db 0
; Learnset
	db 8, BUBBLE
	db 15, WATER_GUN
	db 22, BITE
	db 28, WITHDRAW
	db 35, SKULL_BASH
	db 42, HYDRO_PUMP
	db 46, AQUA_TAIL
	db 50, WATERFALL
	db 0

CharmeleonEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 36, CHARIZARD
	db 0
; Learnset
	db 15, LEER
	db 24, RAGE
	db 29, FIRE_FANG
	db 33, SLASH
	db 42, FLAMETHROWER
	db 56, FIRE_SPIN
	db 0

WartortleEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 36, BLASTOISE
	db 0
; Learnset
	db 15, WATER_GUN
	db 24, BITE
	db 31, WITHDRAW
	db 35, AQUA_TAIL
	db 39, SKULL_BASH
	db 47, HYDRO_PUMP
	db 0

CharizardEvosMoves:
; Evolutions
	db 0
; Learnset
	db 24, RAGE
	db 36, SLASH
	db 40, DRAGON_DANCE
	db 46, FLAMETHROWER
	db 50, DRAGON_CLAW
	db 55, FIRE_SPIN
	db 59, FIRE_FANG
	db 63, DRAGON_PULSE
	db 67, DRAGON_BREATH
	db 71, TWISTER
	db 75, OUTRAGE
	db 0

MissingNoB5EvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

FossilKabutopsEvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

FossilAerodactylEvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

MonGhostEvosMoves:
; Evolutions
	db 0
; Learnset
	db 0

OddishEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 21, GLOOM
	db 0
; Learnset
	db 15, POISONPOWDER
	db 17, STUN_SPORE
	db 19, SLEEP_POWDER
	db 28, LEAF_BLADE
	db 33, PETAL_DANCE
	db 37, LEECH_SEED
	db 41, POISON_JAB
	db 46, SOLARBEAM
	db 50, ACID
	db 0

GloomEvosMoves:
; Evolutions
	db EVOLVE_ITEM, LEAF_STONE, 1, VILEPLUME
	db 0
; Learnset
	db 19, SLEEP_POWDER
	db 28, ACID
	db 32, POISON_JAB
	db 38, PETAL_DANCE
	db 42, LEAF_BLADE
	db 52, SOLARBEAM
	db 0

VileplumeEvosMoves:
; Evolutions
	db 0
; Learnset
	db 15, POISONPOWDER
	db 28, LEAF_BLADE
	db 32, POISON_JAB
	db 38, RAZOR_LEAF
	db 0

BellsproutEvosMoves:
; Evolutions
	db EVOLVE_LEVEL, 21, WEEPINBELL
	db 0
; Learnset
	db 13, WRAP
	db 15, POISONPOWDER
	db 18, SLEEP_POWDER
	db 26, ACID
	db 33, RAZOR_LEAF
	db 37, ENERGY_BALL
	db 42, SLAM
	db 46, COTTON_SPORE
	db 50, POISON_JAB
	db 54, STUN_SPORE
	db 0

WeepinbellEvosMoves:
; Evolutions
	db EVOLVE_ITEM, LEAF_STONE, 1, VICTREEBEL
	db 0
; Learnset
	db 15, POISONPOWDER
	db 18, SLEEP_POWDER
	db 23, STUN_SPORE
	db 29, ACID
	db 33, POISON_JAB
	db 38, RAZOR_LEAF
	db 42, ENERGY_BALL
	db 49, SLAM
	db 53, COTTON_SPORE
	db 0

VictreebelEvosMoves:
; Evolutions
	db 0
; Learnset
	db 13, WRAP
	db 15, POISONPOWDER
	db 28, ENERGY_BALL
	db 32, POISON_JAB
	db 36, COTTON_SPORE
	db 40, PETAL_DANCE
	db 0
