; Move expansion effects. This section lives in its own ROM bank.
DEF MOVE_WEATHER_NONE EQU 0
DEF MOVE_WEATHER_RAIN EQU 1
DEF MOVE_WEATHER_SAND EQU 2
DEF MOVE_WEATHER_HAIL EQU 3

ExtendedMoveEffect_::
	ldh a, [hWhoseTurn]
	and a
	ld a, [wPlayerMoveEffect]
	jr z, .gotEffect
	ld a, [wEnemyMoveEffect]
.gotEffect
	sub FACADE_EFFECT
	add a
	ld e, a
	ld d, 0
	ld hl, .handlers
	add hl, de
	ld a, [hli]
	ld h, [hl]
	ld l, a
	jp hl
.handlers
	dw .nothing       ; FACADE: handled during damage calculation
	dw EncoreMoveEffect
	dw BrickBreakMoveEffect
	dw .nothing       ; PRIORITY: handled during turn ordering
	dw BulkUpMoveEffect
	dw ToxicSpikesMoveEffect
	dw MudSportMoveEffect
	dw SandstormMoveEffect
	dw QuiverDanceMoveEffect
	dw SpiteMoveEffect
	dw AllStatsUpMoveEffect
	dw RainDanceMoveEffect
	dw HailMoveEffect
	dw ElectricChargeMoveEffect
	dw CalmMindMoveEffect
	dw DragonDanceMoveEffect
	dw DragonTailMoveEffect
	dw .nothing       ; SUCKER_PUNCH: checked before damage calculation
	dw BurnMoveEffect
	dw AttackUpSideMoveEffect
	dw DefenseUpSideMoveEffect
.nothing
	ret

; Apply a standard stat change through the existing battle engine.
; a = effect. The original move effect is restored after each change.
ExpansionRaiseStat:
	ld de, StatModifierUpEffect
	jr ExpansionChangeStat

ExpansionLowerStat:
	ld de, StatModifierDownEffect
ExpansionChangeStat:
	push de
	ldh a, [hWhoseTurn]
	and a
	ld hl, wPlayerMoveEffect
	jr z, .gotPointer
	ld hl, wEnemyMoveEffect
.gotPointer
	pop de
	ld b, [hl]
	push bc
	push hl
	; The requested effect is passed in c by the callers below.
	ld [hl], c
	push de
	pop hl
	ld b, BANK(StatModifierUpEffect)
	call Bankswitch
	pop hl
	pop bc
	ld [hl], b
	ret

BulkUpMoveEffect:
	ld c, ATTACK_UP1_EFFECT
	call ExpansionRaiseStat
	ld c, DEFENSE_UP1_EFFECT
	jp ExpansionRaiseStat

CalmMindMoveEffect:
	; Special represents both Special Attack and Special Defense.
	ld c, SPECIAL_UP1_EFFECT
	jp ExpansionRaiseStat

DragonDanceMoveEffect:
	ld c, ATTACK_UP1_EFFECT
	call ExpansionRaiseStat
	ld c, SPEED_UP1_EFFECT
	jp ExpansionRaiseStat

QuiverDanceMoveEffect:
	ld c, SPECIAL_UP1_EFFECT
	call ExpansionRaiseStat
	ld c, SPEED_UP1_EFFECT
	call ExpansionRaiseStat
	; The Yellow engine combines Special Attack and Special Defense.
	ret

AllStatsUpMoveEffect:
	call ExpansionRandom
	cp 10 percent
	ret nc
	ld c, ATTACK_UP1_EFFECT
	call ExpansionRaiseStat
	ld c, DEFENSE_UP1_EFFECT
	call ExpansionRaiseStat
	ld c, SPECIAL_UP1_EFFECT
	call ExpansionRaiseStat
	ld c, SPEED_UP1_EFFECT
	jp ExpansionRaiseStat

SandstormMoveEffect:
	ld a, MOVE_WEATHER_SAND
	jr SetMoveWeather
RainDanceMoveEffect:
	ld a, MOVE_WEATHER_RAIN
	jr SetMoveWeather
HailMoveEffect:
	ld a, MOVE_WEATHER_HAIL
SetMoveWeather:
	ld b, a
	ld a, [wMoveWeather]
	cp b
	jp z, ExpansionFailed
	ld a, b
	ld [wMoveWeather], a
	ld a, 5
	ld [wMoveWeatherTurns], a
	callfar PlayCurrentMoveAnimation
	ld hl, ExpansionWeatherText
	jp PrintText

ExpansionFailed:
	jpfar PrintButItFailedText_

ExpansionWeatherText:
	text "The weather"
	line "changed!@"
	text_end

ToxicSpikesMoveEffect:
	ldh a, [hWhoseTurn]
	and a
	ld hl, wEnemyToxicSpikes
	jr z, .set
	ld hl, wPlayerToxicSpikes
.set
	ld a, [hl]
	cp 2
	jp z, ExpansionFailed
	inc [hl]
	callfar PlayCurrentMoveAnimation
	ld hl, ExpansionSpikesText
	jp PrintText

ExpansionSpikesText:
	text "Poison spikes"
	line "scattered!@"
	text_end

MudSportMoveEffect:
	ld a, [wMudSportTurns]
	and a
	jp nz, ExpansionFailed
	ld a, 5
	ld [wMudSportTurns], a
	callfar PlayCurrentMoveAnimation
	ld hl, ExpansionMudText
	jp PrintText

ExpansionMudText:
	text "Electric power"
	line "was weakened!@"
	text_end

ElectricChargeMoveEffect:
	ldh a, [hWhoseTurn]
	and a
	ld hl, wPlayerCharged
	jr z, .set
	ld hl, wEnemyCharged
.set
	ld [hl], 1
	ld c, SPECIAL_UP1_EFFECT
	jp ExpansionRaiseStat

AttackUpSideMoveEffect:
	ldh a, [hWhoseTurn]
	and a
	ld a, [wPlayerMoveNum]
	jr z, .gotMove
	ld a, [wEnemyMoveNum]
.gotMove
	cp METEOR_MASH
	ld b, 10 percent + 1
	jr nz, .roll
	ld b, 20 percent + 1
.roll
	call ExpansionRandom
	cp b
	ret nc
	ld c, ATTACK_UP1_EFFECT
	jp ExpansionRaiseStat

DefenseUpSideMoveEffect:
	call ExpansionRandom
	cp 10 percent
	ret nc
	ld c, DEFENSE_UP1_EFFECT
	jp ExpansionRaiseStat

; Burn is a status move and therefore performs its own hit test.
BurnMoveEffect:
	call ExpansionTargetHit
	ret nz
	ldh a, [hWhoseTurn]
	and a
	ld hl, wEnemyMonStatus
	jr z, .target
	ld hl, wBattleMonStatus
.target
	ld a, [hl]
	and a
	jp nz, ExpansionFailed
	inc hl
	ld a, [hli]
	cp FIRE
	jp z, ExpansionFailed
	ld a, [hld]
	cp FIRE
	jp z, ExpansionFailed
	dec hl
	ld [hl], 1 << BRN
	callfar HalveAttackDueToBurn
	callfar PlayCurrentMoveAnimation
	ld hl, BurnedText
	jp PrintText

; Returns Z when the target can be hit.
ExpansionTargetHit:
	callfar CheckTargetSubstitute
	jr nz, .failed
	callfar MoveHitTest
	ld a, [wMoveMissed]
	and a
	ret z
.failed
	ld a, 1
	and a
	ret

; Brick Break removes both screens from the opposing side.
BrickBreakMoveEffect:
	ldh a, [hWhoseTurn]
	and a
	ld hl, wEnemyBattleStatus3
	jr z, .clear
	ld hl, wPlayerBattleStatus3
.clear
	res HAS_LIGHT_SCREEN_UP, [hl]
	res HAS_REFLECT_UP, [hl]
	ret

; Dragon Tail cannot displace the player without a replacement menu.
; Wild targets flee; trainer targets are handled by the switching hook.
DragonTailMoveEffect:
	jpfar ExpansionForceSwitch_

; Encore and Spite act on the target's last executed move.
EncoreMoveEffect:
	call ExpansionTargetHit
	ret nz
	ldh a, [hWhoseTurn]
	and a
	ld a, [wEnemyUsedMove]
	ld hl, wEnemyEncoreMove
	ld de, wEnemyEncoreTurns
	jr z, .target
	ld a, [wPlayerUsedMove]
	ld hl, wPlayerEncoreMove
	ld de, wPlayerEncoreTurns
.target
	and a
	jp z, ExpansionFailed
	cp STRUGGLE
	jp z, ExpansionFailed
	cp ENCORE
	jp z, ExpansionFailed
	ld [hl], a
	ld a, 3
	ld [de], a
	callfar PlayCurrentMoveAnimation
	ld hl, ExpansionEncoreText
	jp PrintText

ExpansionEncoreText:
	text "The target must"
	line "repeat its move!@"
	text_end

SpiteMoveEffect:
	call ExpansionTargetHit
	ret nz
	ldh a, [hWhoseTurn]
	and a
	ld a, [wEnemyUsedMove]
	ld hl, wEnemyMonMoves
	ld de, wEnemyMonPP
	jr z, .find
	ld a, [wPlayerUsedMove]
	ld hl, wBattleMonMoves
	ld de, wBattleMonPP
.find
	and a
	jp z, ExpansionFailed
	ld b, a
	ld c, NUM_MOVES
.loop
	ld a, [hli]
	cp b
	jr z, .found
	inc de
	dec c
	jr nz, .loop
	jp ExpansionFailed
.found
	ld a, [de]
	ld b, a
	and PP_MASK
	jp z, ExpansionFailed
	cp 4
	jr c, .empty
	sub 4
.empty
	ld c, a
	ld a, b
	and ~PP_MASK
	or c
	ld [de], a
	; Keep the player's party PP in sync unless the battler is transformed.
	ldh a, [hWhoseTurn]
	and a
	jr z, .text
	ld a, [wPlayerBattleStatus3]
	bit TRANSFORMED, a
	jr nz, .text
	ld a, e
	sub LOW(wBattleMonPP)
	ld c, a
	ld b, 0
	push bc
	ld hl, wPartyMon1PP
	ld a, [wPlayerMonNumber]
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	pop bc
	add hl, bc
	ld a, [de]
	ld [hl], a
.text
	callfar PlayCurrentMoveAnimation
	ld hl, ExpansionSpiteText
	jp PrintText

ExpansionSpiteText:
	text "The move lost"
	line "PP!@"
	text_end

; Set d to the effective base power without modifying the move data.
ExpansionMovePower_::
	ldh a, [hWhoseTurn]
	and a
	jr nz, .enemy
	ld a, [wPlayerMovePower]
	ld d, a
	ld a, [wPlayerMoveNum]
	cp TWISTER
	jr nz, .playerEffect
	ld a, [wEnemyMoveNum]
	cp FLY
	jr nz, .playerEffect
	ld a, [wEnemyBattleStatus1]
	bit INVULNERABLE, a
	jr nz, .double
.playerEffect
	ld a, [wPlayerMoveEffect]
	cp FACADE_EFFECT
	jr nz, .playerCharge
	ld a, [wBattleMonStatus]
	and (1 << PSN) | (1 << BRN) | (1 << PAR)
	jr nz, .double
.playerCharge
	ld a, [wPlayerMoveType]
	cp ELECTRIC
	ret nz
	ld a, [wPlayerCharged]
	and a
	ret z
	xor a
	ld [wPlayerCharged], a
	jr .double
.enemy
	ld a, [wEnemyMovePower]
	ld d, a
	ld a, [wEnemyMoveNum]
	cp TWISTER
	jr nz, .enemyEffect
	ld a, [wPlayerMoveNum]
	cp FLY
	jr nz, .enemyEffect
	ld a, [wPlayerBattleStatus1]
	bit INVULNERABLE, a
	jr nz, .double
.enemyEffect
	ld a, [wEnemyMoveEffect]
	cp FACADE_EFFECT
	jr nz, .enemyCharge
	ld a, [wEnemyMonStatus]
	and (1 << PSN) | (1 << BRN) | (1 << PAR)
	jr nz, .double
.enemyCharge
	ld a, [wEnemyMoveType]
	cp ELECTRIC
	ret nz
	ld a, [wEnemyCharged]
	and a
	ret z
	xor a
	ld [wEnemyCharged], a
.double
	sla d
	ret

; Apply weather and Mud Sport to the already type-adjusted damage.
ExpansionWeatherDamage_::
	ld hl, wDamage
	ld a, [hli]
	or [hl]
	ret z
	ldh a, [hWhoseTurn]
	and a
	ld a, [wPlayerMoveType]
	jr z, .gotType
	ld a, [wEnemyMoveType]
.gotType
	ld c, a
	ld a, [wMudSportTurns]
	and a
	jr z, .weather
	ld a, c
	cp ELECTRIC
	jr z, .third
.weather
	ld a, [wMoveWeather]
	cp MOVE_WEATHER_RAIN
	ret nz
	ld a, c
	cp FIRE
	jr z, .half
	cp WATER
	ret nz
	; Rain boosts Water damage by 50%.
	ld hl, wDamage
	ld a, [hli]
	ld b, a
	ld c, [hl]
	srl b
	rr c
	ld a, [hl]
	add c
	ld [hld], a
	ld a, [hl]
	adc b
	ld [hl], a
	ret nc
	ld a, $ff
	ld [hli], a
	ld [hl], a
	ret
.half
	ld hl, wDamage
	srl [hl]
	inc hl
	rr [hl]
	jr .minimum
.third
	xor a
	ldh [hDividend], a
	ldh [hDividend + 1], a
	ld hl, wDamage
	ld a, [hli]
	ldh [hDividend + 2], a
	ld a, [hl]
	ldh [hDividend + 3], a
	ld a, 3
	ldh [hDivisor], a
	ld b, 4
	call Divide
	ldh a, [hQuotient + 2]
	ld [wDamage], a
	ldh a, [hQuotient + 3]
	ld [wDamage + 1], a
	ld hl, wDamage + 1
.minimum
	ld a, [wDamage]
	or [hl]
	ret nz
	inc [hl]
	ret

; Called once after both actions.
ExpansionEndTurn_::
	ld hl, wMoveWeatherTurns
	ld a, [hl]
	and a
	jr z, .mud
	dec [hl]
	jr nz, .mud
	xor a
	ld [wMoveWeather], a
.mud
	ld hl, wMudSportTurns
	ld a, [hl]
	and a
	jr z, .encore
	dec [hl]
.encore
	ld hl, wPlayerEncoreTurns
	ld a, [hl]
	and a
	jr z, .enemyEncore
	dec [hl]
.enemyEncore
	ld hl, wEnemyEncoreTurns
	ld a, [hl]
	and a
	ret z
	dec [hl]
	ret

; Called with hl pointing to the current battler's HP.
ExpansionWeatherResidual_::
	ld a, [wMoveWeather]
	cp MOVE_WEATHER_SAND
	jr z, .sand
	cp MOVE_WEATHER_HAIL
	ret nz
	ld bc, wBattleMonType1
	ld de, wPlayerBattleStatus3
	ldh a, [hWhoseTurn]
	and a
	jr z, .hailTypes
	ld bc, wEnemyMonType1
	ld de, wEnemyBattleStatus3
.hailTypes
	ld a, [bc]
	cp ICE
	ret z
	inc bc
	ld a, [bc]
	cp ICE
	ret z
	jr .damage
.sand
	ld bc, wBattleMonType1
	ld de, wPlayerBattleStatus3
	ldh a, [hWhoseTurn]
	and a
	jr z, .sandTypes
	ld bc, wEnemyMonType1
	ld de, wEnemyBattleStatus3
.sandTypes
	ld a, [bc]
	call .sandImmune
	ret z
	inc bc
	ld a, [bc]
	call .sandImmune
	ret z
.damage
	; Weather damage is independent of the escalating Toxic multiplier.
	push hl
	ld a, [de]
	push af
	res BADLY_POISONED, a
	ld [de], a
	ld hl, ExpansionWeatherHurtText
	call PrintText
	pop af
	pop hl
	push af
	callfar ApplyExpansionWeatherDamage
	pop af
	ld b, a
	ld hl, wPlayerBattleStatus3
	ldh a, [hWhoseTurn]
	and a
	jr z, .restoreStatus
	ld hl, wEnemyBattleStatus3
.restoreStatus
	ld [hl], b
	ret
.sandImmune
	cp ROCK
	ret z
	cp GROUND
	ret z
	cp STEEL
	ret

ExpansionWeatherHurtText:
	text "The weather"
	line "hurts the target!@"
	text_end

; Carry means Sucker Punch can hit. The target must still be waiting to
; execute a damaging move.
ExpansionCanSuckerPunch_::
	ldh a, [hWhoseTurn]
	and a
	ld a, [wExpansionMoved]
	jr z, .player
	bit 0, a
	jr nz, .fail
	ld a, [wPlayerSelectedMove]
	ld c, a
	ld a, [wActionResultOrTookBattleTurn]
	and a
	jr nz, .fail
	jr .check
.player
	bit 1, a
	jr nz, .fail
	ld a, [wEnemySelectedMove]
	ld c, a
.check
	ld a, c
	and a
	jr z, .fail
	cp $ff
	jr z, .fail
	dec a
	ld hl, Moves + MOVE_POWER
	ld bc, MOVE_LENGTH
	call AddNTimes
	ld a, BANK(Moves)
	call GetFarByte
	and a
	ret z
	scf
	ret
.fail
	and a
	ret

; Force a replacement after a successful Dragon Tail.
ExpansionForceSwitch_::
	ldh a, [hWhoseTurn]
	and a
	jr nz, .playerTarget
	ld a, [wIsInBattle]
	cp WILD_BATTLE
	jr z, .wildTarget
	ld a, [wLinkState]
	cp LINK_STATE_BATTLING
	jp z, ExpansionFailed
	ld a, [wEnemyPartyCount]
	ld b, a
	ld a, [wEnemyMonPartyPos]
	ld d, a
	ld hl, wEnemyMon1HP
	call .choose
	jp nc, ExpansionFailed
	ld [wWhichPokemon], a
	; Save the outgoing enemy's HP and status to its party slot.
	ld a, [wEnemyMonPartyPos]
	ld hl, wEnemyMon1HP
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	ld d, h
	ld e, l
	ld hl, wEnemyMonHP
	ld bc, MON_STATUS + 1 - MON_HP
	call CopyData
	ld a, 1
	ld [wExpansionForcedEnemy], a
	jpfar EnemySendOut
.wildTarget
	ld a, 1
	ld [wEscapedFromBattle], a
	ld hl, WasBlownAwayText
	jp PrintText
.playerTarget
	ld a, [wLinkState]
	cp LINK_STATE_BATTLING
	jp z, ExpansionFailed
	ld a, [wPartyCount]
	ld b, a
	ld a, [wPlayerMonNumber]
	ld d, a
	ld hl, wPartyMon1HP
	call .choose
	jp nc, ExpansionFailed
	ld [wWhichPokemon], a
	callfar ReadPlayerMonCurHPAndStatus
	jpfar SwitchPlayerMon

; Select uniformly from living, inactive party members.
; B = count, D = active index, HL = first HP. Carry indicates success.
.choose
	push de
	push hl
	ld c, 0
	ld e, 0
.scan
	ld a, e
	cp d
	jr z, .skip
	ld a, [hli]
	or [hl]
	dec hl
	jr z, .skip
	inc c
.skip
	push de
	ld de, PARTYMON_STRUCT_LENGTH
	add hl, de
	pop de
	inc e
	dec b
	jr nz, .scan
	ld a, c
	and a
	jr z, .none
	ld b, a
.roll
	call ExpansionRandom
	and 7
	cp b
	jr nc, .roll
	ld c, a
	pop hl
	pop de
	ld e, 0
.find
	ld a, e
	cp d
	jr z, .advance
	ld a, [hli]
	or [hl]
	dec hl
	jr z, .advance
	ld a, c
	and a
	jr z, .found
	dec c
.advance
	push de
	ld de, PARTYMON_STRUCT_LENGTH
	add hl, de
	pop de
	inc e
	jr .find
.found
	ld a, e
	scf
	ret
.none
	pop hl
	pop de
	and a
	ret

; Entry hazards run after the incoming Pokémon's data and graphics load.
ExpansionPlayerEntry_::
	ld a, [wPlayerToxicSpikes]
	and a
	ret z
	ld hl, wBattleMonType1
	ld de, wBattleMonStatus
	jr ExpansionEntry
ExpansionEnemyEntry_::
	ld a, [wEnemyToxicSpikes]
	and a
	ret z
	ld hl, wEnemyMonType1
	ld de, wEnemyMonStatus
ExpansionEntry:
	push af
	ld a, [hli]
	cp FLYING
	jr z, .immune
	cp POISON
	jr z, .absorb
	cp STEEL
	jr z, .immune
	ld a, [hl]
	cp FLYING
	jr z, .immune
	cp POISON
	jr z, .absorb
	cp STEEL
	jr z, .immune
	ld a, [de]
	and a
	jr nz, .immune
	pop af
	ld b, a
	ld a, 1 << PSN
	ld [de], a
	ld a, b
	cp 2
	jr nz, .text
	ld hl, wPlayerBattleStatus3
	ld a, e
	cp LOW(wBattleMonStatus)
	jr z, .toxic
	ld hl, wEnemyBattleStatus3
.toxic
	set BADLY_POISONED, [hl]
.text
	ld hl, ExpansionSpikesHurtText
	jp PrintText
.absorb
	ld hl, wPlayerToxicSpikes
	ld a, e
	cp LOW(wBattleMonStatus)
	jr z, .clear
	ld hl, wEnemyToxicSpikes
.clear
	xor a
	ld [hl], a
.immune
	pop af
	ret

ExpansionSpikesHurtText:
	text "Poison spikes"
	line "hurt the target!@"
	text_end

; Select an encored enemy move if it still has PP and is not disabled.
; Carry indicates that the selection has been made.
ExpansionSelectEnemyEncore_::
	ld a, [wEnemyEncoreTurns]
	and a
	ret z
	ld a, [wEnemyEncoreMove]
	ld c, a
	ld hl, wEnemyMonMoves
	ld de, wEnemyMonPP
	ld b, 0
.loop
	ld a, [hli]
	cp c
	jr z, .found
	inc de
	inc b
	ld a, b
	cp NUM_MOVES
	jr c, .loop
	jr .expired
.found
	ld a, [de]
	and PP_MASK
	jr z, .expired
	ld a, [wEnemyDisabledMove]
	and a
	jr z, .select
	swap a
	and $f
	dec a
	cp b
	jr z, .expired
.select
	ld a, b
	ld [wEnemyMoveListIndex], a
	ld a, c
	ld [wEnemySelectedMove], a
	scf
	ret
.expired
	xor a
	ld [wEnemyEncoreTurns], a
	ret

ExpansionCriticalHitTest_::
	xor a
	ld [wCriticalHitOrOHKO], a
	ldh a, [hWhoseTurn]
	and a
	ld a, [wEnemyMonSpecies]
	jr nz, .handleEnemy
	ld a, [wBattleMonSpecies]
.handleEnemy
	ld [wCurSpecies], a
	call GetMonHeader
	ld a, [wMonHBaseSpeed]
	ld b, a
	srl b                        ; (effective (base speed/2))
	ldh a, [hWhoseTurn]
	and a
	ld hl, wPlayerMovePower
	ld de, wPlayerBattleStatus2
	jr z, .calcCriticalHitProbability
	ld hl, wEnemyMovePower
	ld de, wEnemyBattleStatus2
.calcCriticalHitProbability
	ld a, [hld]                  ; read base power from RAM
	and a
	ret z                        ; do nothing if zero
	dec hl
	ld c, [hl]                   ; read move id
	ld a, [de]
	bit GETTING_PUMPED, a        ; test for focus energy
	jr nz, .focusEnergyUsed      ; bug: using focus energy causes a shift to the right instead of left,
	                             ; resulting in 1/4 the usual crit chance
	sla b                        ; (effective (base speed/2)*2)
	jr nc, .noFocusEnergyUsed
	ld b, $ff                    ; cap at 255/256
	jr .noFocusEnergyUsed
.focusEnergyUsed
	srl b
.noFocusEnergyUsed
	ld hl, HighCriticalMoves     ; table of high critical hit moves
.Loop
	ld a, [hli]                  ; read move from move table
	cp c                         ; does it match the move about to be used?
	jr z, .HighCritical          ; if so, the move about to be used is a high critical hit ratio move
	inc a                        ; move on to the next move, FF terminates loop
	jr nz, .Loop                 ; check the next move in HighCriticalMoves
	srl b                        ; /2 for regular move (effective (base speed / 2))
	jr .SkipHighCritical         ; continue as a normal move
.HighCritical
	sla b                        ; *2 for high critical hit moves
	jr nc, .noCarry
	ld b, $ff                    ; cap at 255/256
.noCarry
	sla b                        ; *4 for high critical move (effective (base speed/2)*8))
	jr nc, .SkipHighCritical
	ld b, $ff
.SkipHighCritical
	call ExpansionRandom            ; generates a random value, in "a"
	rlc a
	rlc a
	rlc a
	cp b                         ; check a against calculated crit rate
	ret nc                       ; no critical hit if no borrow
	ld a, $1
	ld [wCriticalHitOrOHKO], a   ; set critical hit flag
	ret

INCLUDE "data/battle/critical_hit_moves.asm"


ExpansionRecordCounterDamage_::
	ldh a, [hWhoseTurn]
	and a
	ld hl, wPlayerMoveNum
	jr z, .checkMove
	ld hl, wEnemyMoveNum
.checkMove
	ld a, [hli]
	cp COUNTER
	ret z
	inc hl ; move power
	ld a, [hli]
	and a
	ret z
	ld a, [hl] ; move type
	and a
	jr z, .eligible
	cp FIGHTING
	ret nz
.eligible
	ld hl, wDamage
	ld a, [hli]
	ld b, a
	ld a, [hl]
	or b
	ret z
	ld a, b
	ld [wCounterDamage], a
	ld a, [hl]
	ld [wCounterDamage + 1], a
	ldh a, [hWhoseTurn]
	inc a
	ld [wCounterDamageSource], a
	ret

; Return NZ for a non-Counter move. For Counter, wMoveMissed records the
; result and Z skips normal damage calculation.
ExpansionHandleCounterMove_::
	ldh a, [hWhoseTurn]
	and a
	ld a, [wPlayerMoveNum]
	jr z, .checkCounter
	ld a, [wEnemyMoveNum]
.checkCounter
	cp COUNTER
	ret nz
	ld a, 1
	ld [wMoveMissed], a
	ldh a, [hWhoseTurn]
	ld b, a
	ld a, 2
	sub b ; expected opposing user
	ld b, a
	ld a, [wCounterDamageSource]
	cp b
	jr nz, .miss
	ld hl, wCounterDamage
	ld a, [hli]
	ld b, a
	ld a, [hl]
	or b
	jr z, .miss
; Double the recorded damage, saturating at $ffff.
	ld a, [hl]
	add a
	ld [wDamage + 1], a
	ld a, b
	adc a
	ld [wDamage], a
	jr nc, .hit
	ld a, $ff
	ld [wDamage], a
	ld [wDamage + 1], a
.hit
	xor a
	ld [wMoveMissed], a
	callfar MoveHitTest
	xor a
	ret
.miss
	xor a
	ret


ExpansionCombinedTypeDispatch_::
	ld a, [wExpansionArgs + 1]
	ld b, a
	ld a, [wExpansionArgs + 2]
	ld c, a
	ld a, [wExpansionArgs]
	call ExpansionCombinedTypeEffectiveness_
	ld [wExpansionResult], a
	ret

ExpansionCombinedTypeEffectiveness_::
	ld d, a
	ld e, EFFECTIVE
	ld hl, TypeEffects
.loop
	ld a, [hli]
	cp $ff
	jr z, .done
	cp d
	jr nz, .skipPair
	ld a, [hli]
	cp b
	jr z, .match
	cp c
	jr z, .match
	inc hl
	jr .loop
.skipPair
	inc hl
	inc hl
	jr .loop
.match
	ld a, [hli]
	and a
	ret z
	cp NOT_VERY_EFFECTIVE
	ld a, e
	jr z, .half
	add a
	ld e, a
	jr .loop
.half
	srl a
	ld e, a
	jr .loop
.done
	ld a, e
	ret


INCLUDE "data/types/type_matchups.asm"

ExpansionRandomizeDamage_::
	ld hl, wDamage
	ld a, [hli]
	and a
	jr nz, .DamageGreaterThanOne
	ld a, [hl]
	cp 2
	ret c ; return if damage is equal to 0 or 1
.DamageGreaterThanOne
	xor a
	ldh [hMultiplicand], a
	dec hl
	ld a, [hli]
	ldh [hMultiplicand + 1], a
	ld a, [hl]
	ldh [hMultiplicand + 2], a
; loop until a random number greater than or equal to 217 is generated
.loop
	call ExpansionRandom
	rrca
	cp 85 percent + 1
	jr c, .loop
	ldh [hMultiplier], a
	call Multiply ; multiply damage by the random number, which is in the range [217, 255]
	ld a, 255
	ldh [hDivisor], a
	ld b, $4
	call Divide ; divide the result by 255
; store the modified damage
	ldh a, [hQuotient + 2]
	ld hl, wDamage
	ld [hli], a
	ldh a, [hQuotient + 3]
	ld [hl], a
	ret


; Preserve the caller's registers and return the shared battle random byte.
ExpansionRandom:
	push bc
	push hl
	callfar ExpansionBattleRandom_
	pop hl
	pop bc
	ld a, [wExpansionResult]
	ret
