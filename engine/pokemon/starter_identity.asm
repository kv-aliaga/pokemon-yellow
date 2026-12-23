DEF STARTER_ABSENT EQU 0
DEF STARTER_PARTY EQU 1
DEF STARTER_BOX EQU 2
DEF STARTER_DAYCARE EQU 3
DEF STARTER_SAVE_MAGIC EQU $a7
DEF STARTER_SAVE_VERSION EQU 1

InitializeStarterIdentity::
	ld a, STARTER_PARTY
	ld [wStarterLocation], a
	xor a
	ld [wStarterIndex], a
	ld [wStarterBox], a
	ret

; Called after a successful MoveMon, before removal from the source.
MoveStarterIdentity::
	ld a, [wMoveMonType]
	cp BOX_TO_PARTY
	jr z, .fromBox
	cp DAYCARE_TO_PARTY
	jr z, .fromDaycare
	ld a, [wStarterLocation]
	cp STARTER_PARTY
	ret nz
	ld a, [wWhichPokemon]
	ld b, a
	ld a, [wStarterIndex]
	cp b
	ret nz
	ld a, [wMoveMonType]
	cp PARTY_TO_DAYCARE
	jr z, .toDaycare
	ld a, STARTER_BOX
	ld [wStarterLocation], a
	ld a, [wCurrentBoxNum]
	and BOX_NUM_MASK
	ld [wStarterBox], a
	ld a, [wBoxCount]
	jr .storeLast
.toDaycare
	ld a, STARTER_DAYCARE
	ld [wStarterLocation], a
	xor a
	ld [wStarterIndex], a
	ret
.fromBox
	ld a, [wStarterLocation]
	cp STARTER_BOX
	ret nz
	ld a, [wCurrentBoxNum]
	and BOX_NUM_MASK
	ld b, a
	ld a, [wStarterBox]
	cp b
	ret nz
	ld a, [wWhichPokemon]
	ld b, a
	ld a, [wStarterIndex]
	cp b
	ret nz
	jr .toParty
.fromDaycare
	ld a, [wStarterLocation]
	cp STARTER_DAYCARE
	ret nz
.toParty
	ld a, STARTER_PARTY
	ld [wStarterLocation], a
	ld a, [wPartyCount]
.storeLast
	dec a
	ld [wStarterIndex], a
	ret

; Removing a mon also compacts all subsequent slots.
RemoveStarterIdentity::
	ld a, [wStarterLocation]
	cp STARTER_PARTY
	jr z, .party
	cp STARTER_BOX
	ret nz
	ld a, [wRemoveMonFromBox]
	and a
	ret z
	ld a, [wCurrentBoxNum]
	and BOX_NUM_MASK
	ld b, a
	ld a, [wStarterBox]
	cp b
	ret nz
	jr .compare
.party
	ld a, [wRemoveMonFromBox]
	and a
	ret nz
.compare
	ld a, [wWhichPokemon]
	ld b, a
	ld a, [wStarterIndex]
	cp b
	ret c
	jr z, .clear
	dec a
	ld [wStarterIndex], a
	ret
.clear
	xor a
	ld [wStarterLocation], a
	ret

SwapStarterIdentity::
	ld a, [wStarterLocation]
	cp STARTER_PARTY
	ret nz
	ld a, [wMenuItemToSwap]
	dec a
	ld b, a
	ld a, [wCurrentMenuItem]
	ld c, a
	ld a, [wStarterIndex]
	cp b
	jr z, .toCurrent
	cp c
	ret nz
	ld a, b
	jr .store
.toCurrent
	ld a, c
.store
	ld [wStarterIndex], a
	ret

CheckStarterParty::
	ld a, [wStarterLocation]
	cp STARTER_PARTY
	jp nz, StarterNotFound
	ld a, [wWhichPokemon]
	ld b, a
	ld a, [wStarterIndex]
	cp b
	jp nz, StarterNotFound
	ld hl, wPartySpecies
	jr CheckStarterSpecies

CheckStarterBox::
	ld a, [wStarterLocation]
	cp STARTER_BOX
	jp nz, StarterNotFound
	ld a, [wCurrentBoxNum]
	and BOX_NUM_MASK
	ld b, a
	ld a, [wStarterBox]
	cp b
	jp nz, StarterNotFound
	ld a, [wWhichPokemon]
	ld b, a
	ld a, [wStarterIndex]
	cp b
	jp nz, StarterNotFound
	ld hl, wBoxSpecies
CheckStarterSpecies:
	ld a, [wStarterIndex]
	ld c, a
	ld b, 0
	add hl, bc
	ld a, [hl]
	cp PIKACHU
	jr z, StarterFound
	cp RAICHU
	jp nz, StarterNotFound
StarterFound:
	scf
	ret
StarterNotFound:
	and a
	ret

CheckStarterAlive::
	ld a, [wStarterLocation]
	cp STARTER_PARTY
	jp nz, StarterNotFound
	ld a, [wStarterIndex]
	ld c, a
	ld b, 0
	ld hl, wPartySpecies
	add hl, bc
	ld a, [hl]
	cp PIKACHU
	jr z, .checkHP
	cp RAICHU
	jp nz, StarterNotFound
.checkHP
	ld a, [wStarterIndex]
	ld hl, wPartyMon1HP
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	ld a, [hli]
	or [hl]
	jr z, StarterNotFound
	jr StarterFound

IsStarterRaichuInParty::
	ld a, [wStarterLocation]
	cp STARTER_PARTY
	jp nz, StarterNotFound
	ld a, [wStarterIndex]
	ld c, a
	ld b, 0
	ld hl, wPartySpecies
	add hl, bc
	ld a, [hl]
	cp RAICHU
	jp nz, StarterNotFound
	scf
	ret

SaveStarterIdentity::
	ld a, BANK(sStarterIdentitySave)
	call OpenSRAM
	ld hl, sStarterIdentitySave
	ld a, STARTER_SAVE_MAGIC
	ld [hli], a
	ld a, STARTER_SAVE_VERSION
	ld [hli], a
	ld a, [wStarterLocation]
	ld [hli], a
	ld b, a
	ld a, [wStarterIndex]
	ld [hli], a
	xor b
	ld b, a
	ld a, [wStarterBox]
	ld [hli], a
	xor b
	xor STARTER_SAVE_MAGIC ^ STARTER_SAVE_VERSION
	ld [hl], a
	jp CloseSRAM

LoadStarterIdentity::
	ld a, BANK(sStarterIdentitySave)
	call OpenSRAM
	ld hl, sStarterIdentitySave
	ld a, [hli]
	cp STARTER_SAVE_MAGIC
	jr nz, .legacy
	ld a, [hli]
	cp STARTER_SAVE_VERSION
	jr nz, .legacy
	ld a, [hli]
	ld b, a
	ld a, [hli]
	xor b
	ld b, a
	ld a, [hli]
	xor b
	xor STARTER_SAVE_MAGIC ^ STARTER_SAVE_VERSION
	cp [hl]
	jr nz, .legacy
	dec hl
	ld a, [hld]
	ld [wStarterBox], a
	ld a, [hld]
	ld [wStarterIndex], a
	ld a, [hl]
	cp STARTER_DAYCARE + 1
	jr nc, .legacy
	push af
	ld a, [wStarterBox]
	cp NUM_BOXES
	jr nc, .invalid
	ld a, [wStarterIndex]
	ld b, a
	pop af
	cp STARTER_PARTY
	jr nz, .notParty
	ld a, b
	cp PARTY_LENGTH
	jr nc, .legacy
	ld a, STARTER_PARTY
	jr .valid
.notParty
	cp STARTER_BOX
	jr nz, .valid
	ld a, b
	cp MONS_PER_BOX
	jr nc, .legacy
	ld a, STARTER_BOX
.valid
	ld [wStarterLocation], a
	jp CloseSRAM
.invalid
	pop af
.legacy
	xor a
	ld [wStarterLocation], a
	ld [wStarterIndex], a
	ld [wStarterBox], a
	call CloseSRAM
	jp RecoverStarterIdentity

; Old saves have no marker. Recover only if exactly one matching individual
; exists across the party, active box, stored boxes and daycare.
RecoverStarterIdentity:
	CheckEvent EVENT_GOT_STARTER
	ret z
	xor a
	ld [wStarterMatches], a
	ld [wStarterScanBox], a
	ld a, STARTER_PARTY
	ld [wStarterScanKind], a
	ld a, [wPartyCount]
	ld [wStarterScanCount], a
	ld hl, wPartyMons
	ld de, wPartyMonOT
	call ScanStarterList
	ld a, STARTER_BOX
	ld [wStarterScanKind], a
	ld a, [wCurrentBoxNum]
	and BOX_NUM_MASK
	ld [wStarterScanBox], a
	ld a, [wBoxCount]
	ld [wStarterScanCount], a
	ld hl, wBoxMons
	ld de, wBoxMonOT
	call ScanStarterList
	ld a, STARTER_DAYCARE
	ld [wStarterScanKind], a
	ld a, [wDayCareInUse]
	and a
	jr z, .storedBoxes
	ld a, 1
	ld [wStarterScanCount], a
	ld hl, wDayCareMon
	ld de, wDayCareMonOT
	call ScanStarterList
.storedBoxes
	ld a, [wCurrentBoxNum]
	bit BIT_HAS_CHANGED_BOXES, a
	jr z, .finish
	ld a, STARTER_BOX
	ld [wStarterScanKind], a
	xor a
	ld [wStarterScanBox], a
.boxLoop
	ld a, [wCurrentBoxNum]
	and BOX_NUM_MASK
	ld b, a
	ld a, [wStarterScanBox]
	cp b
	jr z, .nextBox
	ld c, a
	ld b, 0
	ld hl, StarterBoxPointers
	add hl, bc
	add hl, bc
	ld a, [hli]
	ld h, [hl]
	ld l, a
	ld a, [wStarterScanBox]
	cp NUM_BOXES / 2
	ld a, BANK(sBox1)
	jr c, .bank
	ld a, BANK(sBox7)
.bank
	call OpenSRAM
	ld a, [hli]
	cp MONS_PER_BOX + 1
	jr nc, .nextBox
	ld [wStarterScanCount], a
	dec hl
	push hl
	ld bc, wBoxMonOT - wBoxDataStart
	add hl, bc
	ld d, h
	ld e, l
	pop hl
	ld bc, wBoxMons - wBoxDataStart
	add hl, bc
	call ScanStarterList
.nextBox
	ld a, [wStarterScanBox]
	inc a
	ld [wStarterScanBox], a
	cp NUM_BOXES
	jr c, .boxLoop
	call CloseSRAM
.finish
	ld a, [wStarterMatches]
	cp 1
	ret nz
	ld a, [wStarterCandidateLocation]
	ld [wStarterLocation], a
	ld a, [wStarterCandidateIndex]
	ld [wStarterIndex], a
	ld a, [wStarterCandidateBox]
	ld [wStarterBox], a
	ret

StarterBoxPointers:
	dw sBox1, sBox2, sBox3, sBox4, sBox5, sBox6
	dw sBox7, sBox8, sBox9, sBox10, sBox11, sBox12

; HL points to the first struct and DE to its OT name.
ScanStarterList:
	xor a
	ld [wStarterScanIndex], a
.loop
	ld a, [wStarterScanCount]
	and a
	ret z
	push hl
	push de
	ld a, [hl]
	cp PIKACHU
	jr z, .checkID
	cp RAICHU
	jr nz, .skip
.checkID
	ld bc, wPartyMon1OTID - wPartyMon1
	add hl, bc
	ld a, [wPlayerID]
	cp [hl]
	jr nz, .skip
	inc hl
	ld a, [wPlayerID + 1]
	cp [hl]
	jr nz, .skip
	ld hl, wPlayerName
	ld b, NAME_LENGTH
.name
	ld a, [de]
	cp [hl]
	jr nz, .skip
	cp '@'
	jr z, .match
	inc de
	inc hl
	dec b
	jr nz, .name
.match
	ld a, [wStarterMatches]
	cp 2
	jr nc, .skip
	inc a
	ld [wStarterMatches], a
	ld a, [wStarterScanKind]
	ld [wStarterCandidateLocation], a
	ld a, [wStarterScanIndex]
	ld [wStarterCandidateIndex], a
	ld a, [wStarterScanBox]
	ld [wStarterCandidateBox], a
.skip
	pop de
	pop hl
	ld a, [wStarterScanKind]
	cp STARTER_PARTY
	ld bc, BOXMON_STRUCT_LENGTH
	jr nz, .advance
	ld bc, PARTYMON_STRUCT_LENGTH
.advance
	add hl, bc
	push hl
	ld hl, NAME_LENGTH
	add hl, de
	ld d, h
	ld e, l
	pop hl
	ld a, [wStarterScanIndex]
	inc a
	ld [wStarterScanIndex], a
	ld a, [wStarterScanCount]
	dec a
	ld [wStarterScanCount], a
	jr .loop

; Preserve Pikachu's sampled reactions and use Raichu's species cry after evolution.
PlayStarterReactionSound::
	ld a, e
	cp $ff
	ret z
	push de
	call IsStarterRaichuInParty
	pop de
	jr c, .raichu
	callfar PlayPikachuSoundClip
	ret
.raichu
	ld a, RAICHU
	jp PlayCry

; Carry if the marked, living starter is a Raichu with Surf.
IsStarterRaichuSurfing::
	call IsStarterRaichuInParty
	ret nc
	call CheckStarterAlive
	ret nc
	jr CheckStarterSurfMove

; The surfing minigame still requires the original species.
IsSurfingStarterPikachu::
	ld a, [wStarterLocation]
	cp STARTER_PARTY
	jp nz, StarterNotFound
	ld a, [wStarterIndex]
	ld c, a
	ld b, 0
	ld hl, wPartySpecies
	add hl, bc
	ld a, [hl]
	cp PIKACHU
	jp nz, StarterNotFound
	call CheckStarterAlive
	ret nc
	; fall through
CheckStarterSurfMove:
	ld a, [wStarterIndex]
	ld hl, wPartyMon1Moves
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	ld b, NUM_MOVES
.loop
	ld a, [hli]
	cp SURF
	jr z, .found
	dec b
	jr nz, .loop
	jp StarterNotFound
.found
	scf
	ret

; Preserve the follower availability result while updating the surfing flag.
CheckStarterAliveAndSurf::
	call CheckStarterAlive
	ret nc
	call IsStarterRaichuSurfing
	jr nc, .alive
	ld a, [wPikachuSpawnStateFlags]
	set BIT_PIKACHU_SPAWN_SURFING, a
	ld [wPikachuSpawnStateFlags], a
.alive
	scf
	ret
