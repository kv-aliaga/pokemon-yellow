; Copy between two SRAM banks through A, keeping the window explicit.
MACRO copy_bag_banks
	ld hl, \1
	ld de, \2
	ld bc, BAG_ITEM_CAPACITY * 2 + 2
.loop\@
	ld a, \3
	ld [rRAMB], a
	ld a, [hli]
	push af
	ld a, \4
	ld [rRAMB], a
	pop af
	ld [de], a
	inc de
	dec bc
	ld a, b
	or c
	jr nz, .loop\@
ENDM

; The count at wNumBagItems is a mirror and a handle for the shared menus.
; Entries are stored in SRAM. OpenSRAM and CloseSRAM preserve AF.
BagInitialize::
	ld a, BANK("Sprite Buffers")
	call OpenSRAM
	ld hl, sBagWorking
	ld bc, BAG_ITEM_CAPACITY * 2 + 2
	xor a
	call FillMemory
	xor a
	ld [sBagWorking], a
	dec a
	ld [sBagWorking + 1], a
	jp CloseSRAM

; Copy the working list to the saved extension only on a game save.
BagSave::
	ld a, BANK("Save Data")
	call OpenSRAM
	xor a
	ld [sBagSaveHeader], a ; publish the signature after the copy
	copy_bag_banks sBagWorking, sBagSaved, BANK("Sprite Buffers"), BANK("Save Data")
	ld a, 1
	ld [sBagSaveHeader + 2], a
	ld hl, sBagSaved
	call BagChecksum
	ld [sBagSaveHeader + 3], a
	ld a, $47
	ld [sBagSaveHeader + 1], a
	ld a, $42
	ld [sBagSaveHeader], a
	jp CloseSRAM

; Carry means the extension is invalid. SRAM is closed on both exits.
BagLoad::
	ld a, BANK("Save Data")
	call OpenSRAM
	ld a, [sBagSaveHeader]
	cp $42
	jr nz, .invalid
	ld a, [sBagSaveHeader + 1]
	cp $47
	jr nz, .invalid
	ld a, [sBagSaveHeader + 2]
	cp 1
	jr nz, .invalid
	ld hl, sBagSaved
	call BagChecksum
	ld hl, sBagSaveHeader + 3
	cp [hl]
	jr nz, .invalid
	ld a, [sBagSaved]
	cp BAG_ITEM_CAPACITY + 1
	jr nc, .invalid
	ld b, a
	ld hl, sBagSaved + 1
.validate
	ld a, b
	and a
	jr z, .terminator
	ld a, [hli]
	and a
	jr z, .invalid
	cp NUM_ITEMS + 1
	jr c, .validID
	cp HM01
	jr c, .invalid
	cp TM01 + NUM_TMS
	jr nc, .invalid
.validID
	ld a, [hli]
	and a
	jr z, .invalid
	cp 100
	jr nc, .invalid
	dec b
	jr .validate
.terminator
	ld a, [hl]
	cp $ff
	jr nz, .invalid
	ld a, [sBagSaved]
	ld [wNumBagItems], a
	copy_bag_banks sBagSaved, sBagWorking, BANK("Save Data"), BANK("Sprite Buffers")
	call CloseSRAM
	and a
	ret
.invalid
	; An erased extension can belong to a valid older save. The main save
	; checksum was verified before BagLoad, and its legacy list is in WRAM.
	ld hl, sBagSaveHeader
	ld b, 4
.checkErased
	ld a, [hli]
	cp $ff
	jr nz, .reject
	dec b
	jr nz, .checkErased
	ld a, [wNumBagItems]
	cp 21
	jr nc, .reject
	add a
	ld e, a
	ld d, 0
	ld hl, wNumBagItems + 1
	add hl, de
	ld a, [hl]
	cp $ff
	jr nz, .reject
	ld a, BANK("Sprite Buffers")
	ld [rRAMB], a
	ld hl, sBagWorking
	ld bc, BAG_ITEM_CAPACITY * 2 + 2
	xor a
	call FillMemory
	; Drop invalid legacy entries such as glitch IDs. The saved data stays
	; untouched until the player explicitly saves.
	ld a, [wNumBagItems]
	ld c, a
	ld b, 0
	ld de, wNumBagItems + 1
	ld hl, sBagWorking + 1
	ld a, c
	and a
	jr z, .legacyDone
.legacyNext
	ld a, [de]
	inc de
	and a
	jr z, .skipLegacyID
	cp NUM_ITEMS + 1
	jr c, .legacyID
	cp HM01
	jr c, .skipLegacyID
	cp TM01 + NUM_TMS
	jr nc, .skipLegacyID
.legacyID
	ld [hli], a
	ld a, [de]
	inc de
	and a
	jr z, .skipLegacyQuantity
	cp 100
	jr nc, .skipLegacyQuantity
	ld [hli], a
	inc b
	jr .legacyAdvance
.skipLegacyQuantity
	dec hl
	jr .legacyAdvance
.skipLegacyID
	inc de
.legacyAdvance
	dec c
	jr nz, .legacyNext
.legacyDone
	ld a, $ff
	ld [hl], a
	ld a, b
	ld [sBagWorking], a
	ld [wNumBagItems], a
	call CloseSRAM
	and a
	ret
.reject
	call CloseSRAM
	scf
	ret

BagChecksum:
	ld bc, BAG_ITEM_CAPACITY * 2 + 2
	xor a
.loop
	add [hl]
	inc hl
	dec bc
	ld d, a
	ld a, b
	or c
	ld a, d
	jr nz, .loop
	ret

; DE points into the virtual list. Return its byte in A, preserving BC/DE/HL.
BagReadListByte::
	push hl
	push de
	push bc
	ld a, [wListPointer]
	cp LOW(wNumBagItems)
	jr nz, .ordinary
	ld a, [wListPointer + 1]
	cp HIGH(wNumBagItems)
	jr nz, .ordinary
	ld a, e
	sub LOW(wNumBagItems)
	ld l, a
	ld a, d
	sbc HIGH(wNumBagItems)
	ld h, a
	ld de, sBagWorking
	add hl, de
	ld a, BANK("Sprite Buffers")
	call OpenSRAM
	ld a, [hl]
	call CloseSRAM
	jr .done
.ordinary
	ld a, d
	cp $40
	jr c, .direct
	cp $80
	jr nc, .direct
	call ReadListByteFromROM
	jr .done
.direct
	ld a, [de]
.done
	pop bc
	pop de
	pop hl
	ret

; Far-call adapter returns the byte in E because Bankswitch uses A.
BagReadListByteFar::
	call BagReadListByte
	ld e, a
	ret

; D = item ID. E = first matching index or $ff.
FindBagItem::
	ld a, BANK("Sprite Buffers")
	call OpenSRAM
	ld hl, sBagWorking + 1
	ld e, 0
.loop
	ld a, [hli]
	cp $ff
	jr z, .missing
	cp d
	jr z, .done
	inc hl
	inc e
	jr .loop
.missing
	ld e, $ff
.done
	jp CloseSRAM

; Handle SELECT in the Bag. Other lists retain the original swap routine.
BagHandleSwap::
	ld a, [wCurrentMenuItem]
	ld b, a
	ld a, [wListScrollOffset]
	add b
	ld b, a ; selected zero-based index
	ld a, [wNumBagItems]
	cp b
	ret z
	ret c
	ld a, [wMenuItemToSwap]
	and a
	jr nz, .second
	ld a, b
	inc a
	ld [wMenuItemToSwap], a
	ret
.second
	dec a
	cp b
	ret z
	ld c, a ; first index
	ld a, BANK("Sprite Buffers")
	call OpenSRAM
	ld a, b
	call .slot
	push hl ; second slot
	ld a, c
	call .slot ; first slot
	pop de
	ld a, [de]
	cp [hl]
	jr z, .same
	; Exchange ID and quantity.
	ld b, a
	ld a, [hl]
	ld [de], a
	ld a, b
	ld [hli], a
	inc de
	ld a, [de]
	ld b, a
	ld a, [hl]
	ld [de], a
	ld [hl], b
	jr .finish
.same
	inc hl
	inc de
	ld a, [de]
	add [hl]
	cp 100
	jr c, .combine
	sub 99
	ld [hl], a
	ld a, 99
	ld [de], a
	jr .finish
.combine
	ld [de], a
	; Remove the first slot, which now has been merged into the second.
	dec hl ; first ID
	ld d, h
	ld e, l
	inc hl
	inc hl
.shift
	ld a, [hli]
	ld [de], a
	inc de
	cp $ff
	jr nz, .shift
	ld hl, sBagWorking
	dec [hl]
	ld a, [hl]
	ld [wNumBagItems], a
	ld [wListCount], a
	xor a
	ld [wListScrollOffset], a
	ld [wCurrentMenuItem], a
.finish
	call CloseSRAM
	xor a
	ld [wMenuItemToSwap], a
	ret

.slot
	add a
	ld l, a
	ld h, 0
	ld de, sBagWorking + 1
	add hl, de
	ret
