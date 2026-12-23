; Copy between two SRAM banks through A, keeping the window explicit.
MACRO copy_bag_banks
	ld hl, \1
	ld de, \2
	ld bc, \5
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
	ld hl, sOriginalTMWorking
	ld bc, NUM_TMS
	xor a
	call FillMemory
	ld a, 1
	ld [sBagWorking], a
	ld [wNumBagItems], a
	ld a, TM_CASE
	ld [sBagWorking + 1], a
	ld a, 1
	ld [sBagWorking + 2], a
	ld a, $ff
	ld [sBagWorking + 3], a
	jp CloseSRAM

; Copy the working list to the saved extension only on a game save.
BagSave::
	ld a, BANK("Save Data")
	call OpenSRAM
	xor a
	ld [sBagSaveHeader], a ; publish the signature after the copy
	copy_bag_banks sBagWorking, sBagSaved, BANK("Sprite Buffers"), BANK("Save Data"), BAG_ITEM_CAPACITY * 2 + 2
	ld a, 2
	ld [sBagSaveHeader + 2], a
	ld hl, sBagSaved
	call BagChecksum
	ld [sBagSaveHeader + 3], a
	ld a, $47
	ld [sBagSaveHeader + 1], a
	ld a, $42
	ld [sBagSaveHeader], a
	call SaveOriginalTMs
	jp CloseSRAM

; Carry means the extension is invalid. SRAM is closed on both exits.
BagLoad::
	ld a, BANK("Save Data")
	call OpenSRAM
	ld a, [sBagSaveHeader]
	cp $42
	jp nz, .invalid
	ld a, [sBagSaveHeader + 1]
	cp $47
	jp nz, .invalid
	ld a, [sBagSaveHeader + 2]
	cp 1
	jp z, .version1
	cp 2
	jp nz, .invalid
	ld hl, sBagSaved
	jp .checksum
.version1
	ld hl, sBagSavedLegacy
	ld bc, 100 * 2 + 2
	call BagChecksumBytes
	jp .checkSum
.checksum
	call BagChecksum
.checkSum
	ld hl, sBagSaveHeader + 3
	cp [hl]
	jp nz, .invalid
	ld a, [sBagSaveHeader + 2]
	cp 1
	ld hl, sBagSavedLegacy
	ld c, 101
	jp z, .validateList
	ld hl, sBagSaved
	ld c, BAG_ITEM_CAPACITY + 1
.validateList
	ld a, [hli]
	cp c
	jp nc, .invalid
	ld b, a
.validate
	ld a, b
	and a
	jp z, .terminator
	ld a, [hli]
	and a
	jp z, .invalid
	cp NUM_ITEMS + 1
	jp c, .validID
	cp HM01
	jp c, .invalid
	cp TM01 + NUM_TMS
	jp nc, .invalid
.validID
	ld a, [hli]
	and a
	jp z, .invalid
	cp 100
	jp nc, .invalid
	dec b
	jp .validate
.terminator
	ld a, [hl]
	cp $ff
	jp nz, .invalid
	ld a, [sBagSaveHeader + 2]
	cp 1
	jp z, .loadV1
	ld a, [sBagSaved]
	ld [wNumBagItems], a
	copy_bag_banks sBagSaved, sBagWorking, BANK("Save Data"), BANK("Sprite Buffers"), BAG_ITEM_CAPACITY * 2 + 2
	call CloseSRAM
	jp EnsureTMCase
.loadV1
	ld a, [sBagSavedLegacy]
	ld [wNumBagItems], a
	copy_bag_banks sBagSavedLegacy, sBagWorking, BANK("Save Data"), BANK("Sprite Buffers"), 100 * 2 + 2
	call CloseSRAM
	jp EnsureTMCase
.invalid
	; An erased extension can belong to a valid older save. The main save
	; checksum was verified before BagLoad, and its legacy list is in WRAM.
	ld hl, sBagSaveHeader
	ld b, 4
.checkErased
	ld a, [hli]
	cp $ff
	jp nz, .reject
	dec b
	jp nz, .checkErased
	ld a, [wNumBagItems]
	cp 21
	jp nc, .reject
	add a
	ld e, a
	ld d, 0
	ld hl, wNumBagItems + 1
	add hl, de
	ld a, [hl]
	cp $ff
	jp nz, .reject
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
	jp z, .legacyDone
.legacyNext
	ld a, [de]
	inc de
	and a
	jp z, .skipLegacyID
	cp NUM_ITEMS + 1
	jp c, .legacyID
	cp HM01
	jp c, .skipLegacyID
	cp TM01 + NUM_TMS
	jp nc, .skipLegacyID
.legacyID
	ld [hli], a
	ld a, [de]
	inc de
	and a
	jp z, .skipLegacyQuantity
	cp 100
	jp nc, .skipLegacyQuantity
	ld [hli], a
	inc b
	jp .legacyAdvance
.skipLegacyQuantity
	dec hl
	jp .legacyAdvance
.skipLegacyID
	inc de
.legacyAdvance
	dec c
	jp nz, .legacyNext
.legacyDone
	ld a, $ff
	ld [hl], a
	ld a, b
	ld [sBagWorking], a
	ld [wNumBagItems], a
	call CloseSRAM
	jp EnsureTMCase
.reject
	call CloseSRAM
	scf
	ret

; Add the starting key item to older saves without removing other items.
EnsureTMCase::
	call LoadOriginalTMs
	call ExtractOriginalTMs
	ld d, TM_CASE
	call FindBagItem
	ld a, e
	cp $ff
	jr nz, .done
	ld a, TM_CASE
	ld [wCurItem], a
	ld a, 1
	ld [wItemQuantity], a
	ld hl, wNumBagItems
	call AddItemToInventory
.done
	and a
	ret

; TM01–TM50 live in the case. Preserve the original reusable teaching behavior.
AddOriginalTM::
	ld a, [wCurItem]
	sub TM01
	ld e, a
	ld d, 0
	ld a, BANK("Sprite Buffers")
	call OpenSRAM
	ld hl, sOriginalTMWorking
	add hl, de
	ld a, [wItemQuantity]
	add [hl]
	jr c, .full
	cp 100
	jr nc, .full
	ld [hl], a
	scf
	jp CloseSRAM
.full
	and a
	jp CloseSRAM

SaveOriginalTMs:
	xor a
	ld [sOriginalTMHeader], a
	copy_bag_banks sOriginalTMWorking, sOriginalTMSaved, BANK("Sprite Buffers"), BANK("Save Data"), NUM_TMS
	ld hl, sOriginalTMSaved
	call OriginalTMChecksum
	ld [sOriginalTMHeader + 2], a
	ld a, $54
	ld [sOriginalTMHeader + 1], a
	ld a, $4f
	ld [sOriginalTMHeader], a
	ret

LoadOriginalTMs:
	ld a, BANK("Sprite Buffers")
	call OpenSRAM
	ld hl, sOriginalTMWorking
	ld bc, NUM_TMS
	xor a
	call FillMemory
	ld a, BANK("Save Data")
	ld [rRAMB], a
	ld a, [sOriginalTMHeader]
	cp $4f
	jr nz, .done
	ld a, [sOriginalTMHeader + 1]
	cp $54
	jr nz, .done
	ld hl, sOriginalTMSaved
	call OriginalTMChecksum
	ld hl, sOriginalTMHeader + 2
	cp [hl]
	jr nz, .done
	ld hl, sOriginalTMSaved
	ld b, NUM_TMS
.validate
	ld a, [hli]
	cp 100
	jr nc, .done
	dec b
	jr nz, .validate
	copy_bag_banks sOriginalTMSaved, sOriginalTMWorking, BANK("Save Data"), BANK("Sprite Buffers"), NUM_TMS
.done
	jp CloseSRAM

OriginalTMChecksum:
	ld b, NUM_TMS
	xor a
.loop
	add [hl]
	inc hl
	dec b
	jr nz, .loop
	ret

; Remove legacy physical TM entries from the bag after transferring them.
ExtractOriginalTMs:
	ld a, BANK("Sprite Buffers")
	call OpenSRAM
	ld a, [sBagWorking]
	ld b, a ; remaining entries
	ld c, 0 ; retained entries
	ld hl, sBagWorking + 1
	ld de, sBagWorking + 1
.next
	ld a, b
	and a
	jr z, .done
	ld a, [hli]
	cp TM01
	jr c, .retain
	cp TM01 + NUM_TMS
	jr nc, .retain
	push bc
	push de
	push hl
	sub TM01
	ld e, a
	ld d, 0
	ld hl, sOriginalTMWorking
	add hl, de
	pop de ; source quantity
	ld a, [de]
	add [hl]
	jr c, .clamp
	cp 100
	jr c, .store
.clamp
	ld a, 99
.store
	ld [hl], a
	inc de
	push de
	pop hl ; next source entry
	pop de ; destination
	pop bc
	jr .advance
.retain
	ld [de], a
	inc de
	ld a, [hli]
	ld [de], a
	inc de
	inc c
.advance
	dec b
	jr .next
.done
	ld a, $ff
	ld [de], a
	ld a, c
	ld [sBagWorking], a
	ld [wNumBagItems], a
	jp CloseSRAM

BagChecksum:
	ld bc, BAG_ITEM_CAPACITY * 2 + 2
BagChecksumBytes:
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
	jr nz, .checkCase
	ld a, [wListPointer + 1]
	cp HIGH(wNumBagItems)
	jr z, .bag
.checkCase
	ld a, [wListPointer]
	cp LOW(sTMCaseList)
	jr nz, .ordinary
	ld a, [wListPointer + 1]
	cp HIGH(sTMCaseList)
	jr nz, .ordinary
	ld a, BANK("Sprite Buffers")
	call OpenSRAM
	ld a, [de]
	call CloseSRAM
	jr .done
.bag
	ld a, [wBagTabActive]
	and a
	jr z, .physical
	ld a, e
	sub LOW(wNumBagItems)
	jr z, .viewCount
	dec a
	srl a
	ld c, a ; visible slot
	ld a, e
	sub LOW(wNumBagItems) + 1
	and 1
	ld b, a ; quantity byte
	ld a, BANK("Sprite Buffers")
	call OpenSRAM
	ld a, [sBagViewCount]
	cp c
	jr z, .viewEnd
	ld a, c
	ld l, a
	ld h, 0
	ld de, sBagViewIndices
	add hl, de
	ld a, [hl]
	add a
	add b
	ld l, a
	ld h, 0
	ld de, sBagWorking + 1
	add hl, de
	ld a, [hl]
	call CloseSRAM
	jr .done
.viewEnd
	ld a, $ff
	call CloseSRAM
	jr .done
.viewCount
	ld a, BANK("Sprite Buffers")
	call OpenSRAM
	ld a, [sBagViewCount]
	call CloseSRAM
	jr .done
.physical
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
	ld a, [wBagTabActive]
	and a
	ld a, [wNumBagItems]
	jr z, .checkCount
	ld a, [wListCount]
.checkCount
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
	ld c, a ; first visible index
	ld a, [wBagTabActive]
	and a
	jr z, .physicalIndices
	ld a, b
	call MapBagTabIndex
	ld b, a
	ld a, c
	call MapBagTabIndex
	ld c, a
.physicalIndices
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
	ld a, [wBagTabActive]
	and a
	call nz, BuildBagTab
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
