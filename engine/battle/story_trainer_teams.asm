; Return carry when a story team has been loaded.
TryLoadStoryTrainer::
	ld a, [wTrainerClass]
	cp GIOVANNI
	jr nz, .checkRival
	ld a, [wCurMap]
	cp VIRIDIAN_GYM
	jr nz, .notStory
	ld a, [wElite4Flags]
	bit BIT_UNUSED_BEAT_ELITE_4, a
	jr nz, .notStory
	ld hl, StoryGiovanniViridian
	jr .load
.notStory
	and a
	ret
.checkRival
	ld a, [wTrainerClass]
	cp RIVAL3
	jr nz, .other
	ld a, [wCurMap]
	cp VIRIDIAN_GYM
	jr z, .blue
	ld a, [wTrainerClass]
.other
	ld c, a
	ld hl, StoryTrainerTeams
.find
	ld a, [hli]
	and a
	ret z
	cp c
	jr z, .found
	inc hl
	inc hl
	inc hl
	inc hl
	jr .find
.found
	ld a, [wElite4Flags]
	bit BIT_UNUSED_BEAT_ELITE_4, a
	jr z, .first
	inc hl
	inc hl
.first
	ld a, [hli]
	ld h, [hl]
	ld l, a
	jr .load
.blue
	ld a, [wRivalStarter]
	dec a
	add a
	ld e, a
	ld d, 0
	ld hl, StoryBlueTeams
	add hl, de
	ld a, [hli]
	ld h, [hl]
	ld l, a
.load
	ld a, [hli]
	ld b, a
.loop
	push bc
	ld a, [hli]
	ld [wCurEnemyLevel], a
	ld a, [hli]
	ld [wCurPartySpecies], a
	ld a, ENEMY_PARTY_DATA
	ld [wMonDataLocation], a
	push hl
	call AddPartyMon
	pop hl
	push hl
	ld a, [wEnemyPartyCount]
	dec a
	ld hl, wEnemyMon1Moves
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	ld d, h
	ld e, l
	pop hl
	ld bc, NUM_MOVES
	call CopyData
	push hl ; next team record
	ld a, [wEnemyPartyCount]
	dec a
	ld hl, wEnemyMon1Moves
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	ld de, wEnemyMon1PP - 1
	push hl
	ld hl, wEnemyMon1Moves
	ld a, [wEnemyPartyCount]
	dec a
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	ld bc, wEnemyMon1PP - wEnemyMon1Moves - 1
	add hl, bc
	ld d, h
	ld e, l
	pop hl
	predef LoadMovePPs
	pop hl
	pop bc
	dec b
	jr nz, .loop
	scf
	ret
