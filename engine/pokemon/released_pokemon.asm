; Records live in SRAM bank 1. The old Main Data footprint remains intact.
; All public SRAM routines enter and leave with SRAM closed.
ReleasedOpenSRAM:
	ld a, BMODE_ADVANCED
	ld [rBMODE], a
	ld a, RAMG_SRAM_ENABLE
	ld [rRAMG], a
	ld a, BANK("Save Data")
	ld [rRAMB], a
	ret

ReleasedCloseSRAM:
	ld a, BMODE_SIMPLE
	ld [rBMODE], a
	ASSERT RAMG_SRAM_DISABLE == BMODE_SIMPLE
	ld [rRAMG], a
	ret

ReleasedClearWorking:
	call ReleasedOpenSRAM
	ld hl, sReleasedWorkingRecords
	ld bc, RELEASED_RECORD_BYTES + RELEASED_RECORD_COUNT
	xor a
	call FillMemory
	jp ReleasedCloseSRAM

ReleasedInitializeNewGame::
	ld hl, wReleasedSignature
	ld bc, wReleasedStateEnd - wReleasedSignature
	xor a
	call FillMemory
	call ReleasedSetSignature
	jp ReleasedClearWorking

ReleasedSetSignature:
	ld hl, wReleasedSignature
	ld a, $52
	ld [hli], a
	ld a, $45
	ld [hli], a
	ld a, $4c
	ld [hli], a
	ld [hl], 4
	ret

; Advance the tag before Main Data is saved. The snapshot is published last.
ReleasedPrepareSave::
	call ReleasedSetSignature
	ld hl, wReleasedSaveTag
	inc [hl]
	ret nz
	inc hl
	inc [hl]
	ret

; Sum all bytes into DE, including carry. HL and BC are consumed.
ReleasedChecksum:
	ld de, 0
.loop
	ld a, [hli]
	add e
	ld e, a
	jr nc, .noCarry
	inc d
.noCarry
	dec bc
	ld a, b
	or c
	jr nz, .loop
	ret

; Checksum the records and, in version 4, the original species table.
ReleasedFullChecksum:
	ld hl, sReleasedSnapshotRecords
	ld bc, RELEASED_RECORD_BYTES
	call ReleasedChecksum
	push de
	ld hl, sReleasedSnapshotOriginals
	ld bc, RELEASED_RECORD_COUNT
	call ReleasedChecksum
	pop bc
	ld a, e
	add c
	ld e, a
	ld a, d
	adc b
	ld d, a
	ret

ReleasedCommitSnapshot::
	call ReleasedOpenSRAM
	xor a
	ld [sReleasedSnapshotHeader], a ; invalidate before copying
	ld hl, sReleasedWorkingRecords
	ld de, sReleasedSnapshotRecords
	ld bc, RELEASED_RECORD_BYTES
	call CopyData
	ld hl, sReleasedWorkingOriginals
	ld de, sReleasedSnapshotOriginals
	ld bc, RELEASED_RECORD_COUNT
	call CopyData
	call ReleasedFullChecksum
	ld a, e
	ld [sReleasedSnapshotHeader + 8], a
	ld a, d
	ld [sReleasedSnapshotHeader + 9], a
	ld hl, wReleasedSaveTag
	ld de, sReleasedSnapshotHeader + 4
	ld bc, 2
	call CopyData
	ld hl, wPlayerID
	ld de, sReleasedSnapshotHeader + 6
	ld bc, 2
	call CopyData
	ld hl, sReleasedSnapshotHeader + 1
	ld a, $4c
	ld [hli], a
	ld a, $53
	ld [hli], a
	ld [hl], 4
	ld a, $52
	ld [sReleasedSnapshotHeader], a
	jp ReleasedCloseSRAM

; Called after the main checksum succeeds and SRAM has been closed.
ReleasedLoadSnapshot::
	call ReleasedClearBattle
	ld hl, wReleasedSignature
	ld a, [hli]
	cp $52
	jp nz, .old
	ld a, [hli]
	cp $45
	jp nz, .old
	ld a, [hli]
	cp $4c
	jp nz, .old
	ld a, [hl]
	cp 1
	jp z, .legacy
	cp 2
	jp z, .snapshot
	cp 3
	jp z, .snapshot
	cp 4
	jp nz, .old
.snapshot
	call ReleasedOpenSRAM
	ld hl, sReleasedSnapshotHeader
	ld a, [hli]
	cp $52
	jp nz, .invalid
	ld a, [hli]
	cp $4c
	jp nz, .invalid
	ld a, [hli]
	cp $53
	jp nz, .invalid
	ld a, [hli]
	ld b, a
	ld a, [wReleasedSignature + 3]
	cp b
	jp nz, .invalid
	ld de, wReleasedSaveTag
	ld b, 2
.tag
	ld a, [de]
	inc de
	cp [hl]
	jp nz, .invalid
	inc hl
	dec b
	jr nz, .tag
	ld de, wPlayerID
	ld b, 2
.id
	ld a, [de]
	inc de
	cp [hl]
	jp nz, .invalid
	inc hl
	dec b
	jr nz, .id
	ld a, [wReleasedSignature + 3]
	cp 4
	jr z, .fullChecksum
	ld hl, sReleasedSnapshotRecords
	ld bc, RELEASED_RECORD_BYTES
	call ReleasedChecksum
	jr .check
.fullChecksum
	call ReleasedFullChecksum
.check
	ld a, [sReleasedSnapshotHeader + 8]
	cp e
	jp nz, .invalid
	ld a, [sReleasedSnapshotHeader + 9]
	cp d
	jp nz, .invalid
	ld hl, sReleasedSnapshotRecords
	ld de, sReleasedWorkingRecords
	ld bc, RELEASED_RECORD_BYTES
	call CopyData
	ld a, [wReleasedSignature + 3]
	cp 4
	jr nz, .olderSnapshot
	ld hl, sReleasedSnapshotOriginals
	ld de, sReleasedWorkingOriginals
	ld bc, RELEASED_RECORD_COUNT
	call CopyData
	call ReleasedCloseSRAM
	jr .validate
.olderSnapshot
	call ReleasedCloseSRAM
	call ReleasedInitializeOriginals
	ld a, [wReleasedSignature + 3]
	cp 2
	jr nz, .upgrade
	call ReleasedInferNicknames
.upgrade
	call ReleasedSetSignature
.validate
	jp ReleasedValidateRecords
.invalid
	call ReleasedCloseSRAM
	jp ReleasedClearWorking
.legacy
	call ReleasedOpenSRAM
	ld hl, sReleasedWorkingRecords
	ld bc, RELEASED_RECORD_BYTES
	xor a
	call FillMemory
	ld hl, wReleasedLegacyRecords
	ld de, sReleasedWorkingRecords
	ld bc, 3 * RELEASED_RECORD_SIZE
	call CopyData
	call ReleasedCloseSRAM
	ld hl, wReleasedSaveTag
	xor a
	ld [hli], a
	ld [hl], a
	call ReleasedInferNicknames
	call ReleasedInitializeOriginals
	call ReleasedSetSignature
	jp ReleasedValidateRecords
.old
	jp ReleasedInitializeNewGame

; Older saves only contain the final species. Use it as the fallback.
ReleasedInitializeOriginals:
	call ReleasedOpenSRAM
	ld hl, sReleasedWorkingRecords
	ld de, sReleasedWorkingOriginals
	ld b, RELEASED_RECORD_COUNT
.loop
	inc hl
	ld a, [hl]
	ld [de], a
	inc de
	ld a, RELEASED_RECORD_SIZE - 1
	add l
	ld l, a
	jr nc, .next
	inc h
.next
	dec b
	jr nz, .loop
	jp ReleasedCloseSRAM

; A is a zero-based record index. SRAM must be open in bank 1.
; Preserve BC and DE.
ReleasedRecordAddress::
	push bc
	ld hl, sReleasedWorkingRecords
	ld bc, RELEASED_RECORD_SIZE
	and a
	jr z, .done
.loop
	add hl, bc
	dec a
	jr nz, .loop
.done
	pop bc
	ret

; Resolve the current center or the last outdoor map to a route.
; Returns carry when the PC cannot be associated with a route.
ReleasedFindRoute::
	ld a, [wCurMap]
	ld hl, ReleasedCenterRoutes
	call .lookup
	ret nc
	ld a, [wCurMap]
	ld hl, ReleasedOutdoorRoutes
	call .lookup
	ret nc
	ld a, [wLastMap]
	ld hl, ReleasedOutdoorRoutes
.lookup
	ld b, a
.loop
	ld a, [hli]
	cp $ff
	jr z, .missing
	cp b
	jr z, .found
	inc hl
	jr .loop
.found
	ld a, [hl]
	and a
	ret
.missing
	scf
	ret

; Called after confirmation and before removing a box mon.
; Carry means the release must be cancelled. Preserve wWhichPokemon.
ReleasedRegister::
	xor a
	ld [wReleasedRoute], a
	call ReleasedFindRoute
	ret c
	ld [wReleasedRoute], a
	call ReleasedOpenSRAM
	xor a
	ld [wReleasedSlot], a
	ld hl, sReleasedWorkingRecords
	ld de, RELEASED_RECORD_SIZE
.findSlot
	ld a, [hl]
	and a
	jr z, .slotFound
	ld a, [wReleasedSlot]
	inc a
	ld [wReleasedSlot], a
	cp RELEASED_RECORD_COUNT
	jr nc, .full
	add hl, de
	jr .findSlot
.full
	call ReleasedCloseSRAM
	scf
	ret
.slotFound
	call ReleasedCloseSRAM
	ld a, [wWhichPokemon]
	ld hl, wBoxSpecies
	ld c, a
	ld b, 0
	add hl, bc
	ld a, [hl]
	ld [wReleasedSpecies], a
	ld [wReleasedOriginalSpecies], a
	ld a, [wWhichPokemon]
	ld hl, wBoxMonNicks
	call SkipFixedLengthTextEntries
	ld a, [wReleasedSpecies]
	call ReleasedIsNickname
	ld a, 0
	jr nc, .nameReady
	inc a
.nameReady
	ld [wReleasedHasNickname], a
	ld a, [wWhichPokemon]
	ld hl, wBoxMons + MON_BOX_LEVEL
	ld bc, BOXMON_STRUCT_LENGTH
	call AddNTimes
	ld a, [hl]
	ld [wReleasedLevel], a
	; Uniform 0..5, rejecting the two unused values.
.rollLevel
	call Random
	and 7
	cp 6
	jr nc, .rollLevel
	ld b, a
	ld a, [wReleasedLevel]
	add b
	cp 101
	jr c, .levelReady
	ld a, 100
.levelReady
	ld [wReleasedCount], a ; final level
	call ReleasedEvolve
	call ReleasedOpenSRAM
	ld a, [wReleasedSlot]
	call ReleasedRecordAddress
	ld a, [wReleasedRoute]
	ld [hli], a
	ld a, [wReleasedSpecies]
	ld [hli], a
	ld a, [wReleasedCount]
	ld b, a
	ld a, [wReleasedHasNickname]
	and a
	ld a, b
	jr z, .storeLevel
	set 7, a
.storeLevel
	ld [hli], a
	push hl
	ld a, [wWhichPokemon]
	ld hl, wBoxMonNicks
	call SkipFixedLengthTextEntries
	pop de
	ld bc, NAME_LENGTH
	call CopyData
	ld a, [wReleasedSlot]
	ld e, a
	ld d, 0
	ld hl, sReleasedWorkingOriginals
	add hl, de
	ld a, [wReleasedOriginalSpecies]
	ld [hl], a
	call ReleasedCloseSRAM
	and a
	ret

; A is the original species and HL points to its nickname.
; Carry means the nickname differs from the default species name.
ReleasedIsNickname:
	ld b, a
	ld a, [wNamedObjectIndex]
	push af
	ld a, b
	ld [wNamedObjectIndex], a
	call GetMonName
	ld de, wNameBuffer
	ld b, NAME_LENGTH
.compare
	ld a, [de]
	cp [hl]
	jr nz, .different
	cp '@'
	jr z, .same
	inc de
	inc hl
	dec b
	jr nz, .compare
.same
	and a
	jr .restore
.different
	scf
.restore
	pop bc
	ld a, b
	ld [wNamedObjectIndex], a
	ret

; Older formats stored plain levels. Infer their nickname flags once.
ReleasedInferNicknames:
	call ReleasedOpenSRAM
	ld hl, sReleasedWorkingRecords
	ld b, RELEASED_RECORD_COUNT
.loop
	push bc
	push hl
	ld a, [hli]
	and a
	jr z, .next
	ld a, [hli]
	and a
	jr z, .next
	cp NUM_POKEMON_INDEXES + 1
	jr nc, .next
	inc hl
	call ReleasedIsNickname
	pop hl
	push hl
	inc hl
	inc hl
	res 7, [hl]
	jr nc, .next
	set 7, [hl]
.next
	pop hl
	ld de, RELEASED_RECORD_SIZE
	add hl, de
	pop bc
	dec b
	jr nz, .loop
	jp ReleasedCloseSRAM

; Read the Yellow evolution table without invoking party UI.
; Only level thresholds crossed since release qualify.
ReleasedEvolve::
.loop
	ld a, [wReleasedSpecies]
	dec a
	ld l, a
	ld h, 0
	add hl, hl
	ld de, EvosMovesPointerTable
	add hl, de
	ld a, BANK(EvosMovesPointerTable)
	call GetFarByte
	ld e, a
	inc hl
	ld a, BANK(EvosMovesPointerTable)
	call GetFarByte
	ld h, a
	ld l, e
.entry
	ld a, BANK(EvosMovesPointerTable)
	call GetFarByte
	and a
	ret z
	cp EVOLVE_ITEM
	jr z, .skipItem
	cp EVOLVE_TRADE
	jr z, .trade
	cp EVOLVE_LEVEL
	ret nz
	inc hl
	ld a, BANK(EvosMovesPointerTable)
	call GetFarByte
	ld b, a
	ld a, [wReleasedLevel]
	cp b
	jr nc, .skipLevel
	ld a, [wReleasedCount]
	cp b
	jr c, .skipLevel
	ld a, b
	ld [wReleasedLevel], a
	jr .evolve
.trade
	inc hl
	ld a, BANK(EvosMovesPointerTable)
	call GetFarByte
	ld b, a
	ld a, [wReleasedCount]
	cp b
	jr c, .skipLevel
	call Random
	cp 64 ; 25% per eligible trade evolution
	jr nc, .skipLevel
.evolve
	inc hl
	ld a, BANK(EvosMovesPointerTable)
	call GetFarByte
	ld [wReleasedSpecies], a
	; Continue checking the evolved species for later thresholds.
	jr .loop
.skipItem
	inc hl
	inc hl
.skipLevel
	inc hl
	inc hl
	jr .entry

; Clear the transient marker at the start of every battle.
ReleasedClearBattle::
	xor a
	ld [wReleasedBattleIndex], a
	ret

; Called after the normal walking/Surf slot was selected.
; A 10% chance per eligible encounter selects a local record uniformly.
ReleasedSelectEncounter::
	ld a, [wCurMap]
	cp ROUTE_1
	ret c
	cp ROUTE_25 + 1
	ret nc
	ld [wReleasedRoute], a
	call ReleasedOpenSRAM
	ld hl, sReleasedWorkingRecords
	ld de, RELEASED_RECORD_SIZE
	xor a
	ld [wReleasedCount], a
	ld b, RELEASED_RECORD_COUNT
.countLoop
	ld a, [wReleasedRoute]
	cp [hl]
	jr nz, .countNext
	ld a, [wReleasedCount]
	inc a
	ld [wReleasedCount], a
.countNext
	add hl, de
	dec b
	jr nz, .countLoop
	ld a, [wReleasedCount]
	and a
	jr z, .none
.chance
	call Random
	cp 250
	jr nc, .chance
	cp 25
	jr nc, .none
	; Build a mask covering count - 1, then reject out-of-range draws.
	ld a, [wReleasedCount]
	ld b, a
	ld a, b
	dec a
	ld c, a
	REPT 7
		srl a
		or c
		ld c, a
	ENDR
.pick
	call Random
	and c
	cp b
	jr nc, .pick
	ld [wReleasedCount], a
	xor a
	ld [wReleasedSlot], a
	ld hl, sReleasedWorkingRecords
	ld de, RELEASED_RECORD_SIZE
.find
	ld a, [wReleasedRoute]
	cp [hl]
	jr nz, .next
	ld a, [wReleasedCount]
	and a
	jr z, .selected
	dec a
	ld [wReleasedCount], a
.next
	ld a, [wReleasedSlot]
	inc a
	ld [wReleasedSlot], a
	add hl, de
	jr .find
.selected
	inc hl
	ld a, [hli]
	ld [wCurPartySpecies], a
	ld [wEnemyMonSpecies2], a
	ld a, [hl]
	and $7f
	ld [wCurEnemyLevel], a
	ld a, [wReleasedSlot]
	inc a
	ld [wReleasedBattleIndex], a
.none
	jp ReleasedCloseSRAM

; Store the species at release for the battle introduction.
ReleasedGetOriginalSpecies::
	ld a, [wReleasedBattleIndex]
	and a
	ret z
	dec a
	ld e, a
	ld d, 0
	call ReleasedOpenSRAM
	ld hl, sReleasedWorkingOriginals
	add hl, de
	ld a, [hl]
	and a
	jr z, .fallback
	cp NUM_POKEMON_INDEXES + 1
	jr c, .store
.fallback
	ld a, [wEnemyMonSpecies2] ; fallback for incomplete records
.store
	ld [wReleasedOriginalSpecies], a
	jp ReleasedCloseSRAM

; Z means the encounter uses the default species name.
ReleasedEncounterHasNickname::
	ld a, [wReleasedBattleIndex]
	and a
	ret z
	dec a
	push af
	call ReleasedOpenSRAM
	pop af
	call ReleasedRecordAddress
	inc hl
	inc hl
	bit 7, [hl]
	jp ReleasedCloseSRAM

; Copy the recorded nickname to DE. Carry indicates a released encounter.
ReleasedCopyNickname::
	ld a, [wReleasedBattleIndex]
	and a
	ret z
	dec a
	push af
	call ReleasedOpenSRAM
	pop af
	call ReleasedRecordAddress
	inc hl
	inc hl
	inc hl
	ld bc, NAME_LENGTH
	call CopyData
	call ReleasedCloseSRAM
	scf
	ret

; Apply the capture penalty after each enemy data reload.
ReleasedApplyCatchRate::
	ld a, [wReleasedBattleIndex]
	and a
	ret z
	ld hl, wEnemyMonActualCatchRate
	ld a, [hl]
	srl a
	jr nz, .store
	inc a
.store
	ld [hl], a
	ret

; Remove only after the capture has been stored successfully.
ReleasedConsumeRecord::
	ld a, [wReleasedBattleIndex]
	and a
	ret z
	dec a
	push af
	call ReleasedOpenSRAM
	pop af
	call ReleasedRecordAddress
	xor a
	ld b, RELEASED_RECORD_SIZE
.clear
	ld [hli], a
	dec b
	jr nz, .clear
	ld a, [wReleasedBattleIndex]
	dec a
	ld e, a
	ld d, 0
	ld hl, sReleasedWorkingOriginals
	add hl, de
	ld [hl], 0
	call ReleasedCloseSRAM
	xor a
	ld [wReleasedBattleIndex], a
	ret

; Validate loaded records without moving slots.
ReleasedValidateRecords::
	call ReleasedOpenSRAM
	ld hl, sReleasedWorkingRecords
	ld b, RELEASED_RECORD_COUNT
.loop
	push hl
	ld a, [hli]
	and a
	jr z, .next
	cp ROUTE_1
	jr c, .invalid
	cp ROUTE_25 + 1
	jr nc, .invalid
	ld a, [hli]
	and a
	jr z, .invalid
	cp NUM_POKEMON_INDEXES + 1
	jr nc, .invalid
	ld a, [hl]
	and $7f
	jr z, .invalid
	cp 101
	jr c, .next
.invalid
	pop hl
	push hl
	xor a
	ld c, RELEASED_RECORD_SIZE
.clear
	ld [hli], a
	dec c
	jr nz, .clear
.next
	pop hl
	ld de, RELEASED_RECORD_SIZE
	add hl, de
	dec b
	jr nz, .loop
	jp ReleasedCloseSRAM

ReleasedCenterRoutes:
	db VIRIDIAN_POKECENTER, ROUTE_1
	db PEWTER_POKECENTER, ROUTE_2
	db CERULEAN_POKECENTER, ROUTE_24
	db MT_MOON_POKECENTER, ROUTE_4
	db ROCK_TUNNEL_POKECENTER, ROUTE_10
	db VERMILION_POKECENTER, ROUTE_11
	db CELADON_POKECENTER, ROUTE_7
	db LAVENDER_POKECENTER, ROUTE_8
	db FUCHSIA_POKECENTER, ROUTE_15
	db CINNABAR_POKECENTER, ROUTE_21
	db SAFFRON_POKECENTER, ROUTE_5
	db $ff

; For other PCs, associate the outdoor map with a nearby center's route.
; Indoor maps use wLastMap, the last outdoor map entered from.
ReleasedOutdoorRoutes:
	db PALLET_TOWN, ROUTE_1
	db VIRIDIAN_CITY, ROUTE_1
	db PEWTER_CITY, ROUTE_2
	db CERULEAN_CITY, ROUTE_24
	db LAVENDER_TOWN, ROUTE_8
	db VERMILION_CITY, ROUTE_11
	db CELADON_CITY, ROUTE_7
	db FUCHSIA_CITY, ROUTE_15
	db CINNABAR_ISLAND, ROUTE_21
	db SAFARI_ZONE_CENTER, ROUTE_15
	db SAFARI_ZONE_EAST, ROUTE_15
	db SAFARI_ZONE_WEST, ROUTE_15
	db SAFARI_ZONE_NORTH, ROUTE_15
	db INDIGO_PLATEAU, ROUTE_23
	db SAFFRON_CITY, ROUTE_5
	db ROUTE_1, ROUTE_1
	db ROUTE_2, ROUTE_2
	db ROUTE_3, ROUTE_2
	db ROUTE_4, ROUTE_4
	db ROUTE_5, ROUTE_5
	db ROUTE_6, ROUTE_11
	db ROUTE_7, ROUTE_7
	db ROUTE_8, ROUTE_8
	db ROUTE_9, ROUTE_10
	db ROUTE_10, ROUTE_10
	db ROUTE_11, ROUTE_11
	db ROUTE_12, ROUTE_8
	db ROUTE_13, ROUTE_15
	db ROUTE_14, ROUTE_15
	db ROUTE_15, ROUTE_15
	db ROUTE_16, ROUTE_15
	db ROUTE_17, ROUTE_15
	db ROUTE_18, ROUTE_15
	db ROUTE_19, ROUTE_15
	db ROUTE_20, ROUTE_21
	db ROUTE_21, ROUTE_21
	db ROUTE_22, ROUTE_1
	db ROUTE_23, ROUTE_23
	db ROUTE_24, ROUTE_24
	db ROUTE_25, ROUTE_24
	db $ff

; Reloads during battle and capture must retain the encounter's identity.
ReleasedApplyBattleData::
	ld a, [wReleasedBattleIndex]
	and a
	ret z
	ld de, wEnemyMonNick
	call ReleasedCopyNickname
	jp ReleasedApplyCatchRate
