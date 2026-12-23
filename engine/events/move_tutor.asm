; Build the species-compatible moves for the selected Kanto tutor.
; The caller has already validated the party index and species.
; Return carry if the loaded party species can learn wRelearnerTutorMove.
CanLearnTutorMove::
	ld hl, MoveTutorCompatibility
.findSpecies
	ld a, [hli]
	and a
	ret z ; clear carry
	ld b, a
	ld a, [wLoadedMonSpecies]
	cp b
	jr z, .findMove
.skipMoves
	ld a, [hli]
	and a
	jr nz, .skipMoves
	jr .findSpecies
.findMove
	ld a, [hli]
	and a
	ret z
	ld b, a
	ld a, [wRelearnerTutorMove]
	cp b
	jr nz, .findMove
	scf
	ret

BuildMoveTutorCandidates::
	ld hl, MoveTutorCompatibility
.findSpecies
	ld a, [hli]
	and a
	ret z
	ld b, a
	ld a, [wRelearnerSpecies]
	cp b
	jr z, .foundSpecies
.skipMoves
	ld a, [hli]
	and a
	jr nz, .skipMoves
	jr .findSpecies
.foundSpecies
	ld a, [hli]
	and a
	ret z
	ld [wRelearnerScratch], a
	push hl
	call .alreadyKnown
	jr c, .next
	call .alreadyListed
	jr c, .next
	ld a, [wRelearnerCount]
	cp RELEARNER_CAPACITY
	jr nc, .next
	ld c, a
	ld b, 0
	ld hl, wRelearnerCandidates
	add hl, bc
	ld a, [wRelearnerScratch]
	ld [hl], a
	ld hl, wRelearnerCount
	inc [hl]
.next
	pop hl
	jr .foundSpecies

.alreadyKnown
	ld hl, wPartyMon1Moves
	ld bc, PARTYMON_STRUCT_LENGTH
	ld a, [wRelearnerPartyIndex]
	call AddNTimes
	ld b, NUM_MOVES
.knownLoop
	ld a, [wRelearnerScratch]
	cp [hl]
	jr z, .found
	inc hl
	dec b
	jr nz, .knownLoop
	and a
	ret

.alreadyListed
	ld a, [wRelearnerCount]
	and a
	ret z
	ld b, a
	ld hl, wRelearnerCandidates
.listedLoop
	ld a, [wRelearnerScratch]
	cp [hl]
	jr z, .found
	inc hl
	dec b
	jr nz, .listedLoop
	and a
	ret
.found
	scf
	ret
