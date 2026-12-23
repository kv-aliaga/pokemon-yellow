IsStarterPikachuAliveInOurParty::
	farjp CheckStarterAlive

IsThisBoxMonStarterPikachu::
	farjp CheckStarterBox

IsThisPartyMonStarterPikachu::
	farjp CheckStarterParty

UpdatePikachuMoodAfterBattle::
; because d is always $82 at this function, it serves to
; ensure Pikachu's mood is at least 130 after battle
	push de
	call IsStarterPikachuAliveInOurParty
	pop de
	ret nc
	ld a, d
	cp 128
	ld a, [wPikachuMood]
	jr c, .d_less_than_128 ; we never jump
	cp d
	jr c, .load_d_into_mood
	ret

.d_less_than_128
	cp d
	ret c
.load_d_into_mood
	ld a, d
	ld [wPikachuMood], a
	ret

CheckPikachuStatusCondition::
; set carry flag if Starter Pikachu has a status condition
; also return d = 0 if fainted, but no function uses it
	xor a
	ld [wWhichPokemon], a
	ld hl, wPartyCount
.loop
	inc hl
	ld a, [hl]
	cp $ff
	jr z, .noAilment
	push hl
	call IsThisPartyMonStarterPikachu
	pop hl
	jr nc, .next
	ld a, [wWhichPokemon]
	ld hl, wPartyMon1HP
	ld bc, wPartyMon2 - wPartyMon1
	call AddNTimes
	ld a, [hli]
	or [hl]
	ld d, a
	inc hl
	inc hl
	ld a, [hl] ; status
	and a
	jr nz, .hasAilment
	jr .noAilment

.next
	ld a, [wWhichPokemon]
	inc a
	ld [wWhichPokemon], a
	jr .loop

.hasAilment
	scf
	ret

.noAilment
	and a
	ret

IsSurfingStarterPikachuInParty::
	farjp IsSurfingStarterPikachu
