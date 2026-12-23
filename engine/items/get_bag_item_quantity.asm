GetQuantityOfItemInBag:
; In: b = item ID
; Out: b = how many of that item are in the bag
	call GetPredefRegisters
	ld a, b
	cp TM01
	jr c, .bag
	cp TM01 + NUM_TMS
	jr nc, .bag
	sub TM01
	ld e, a
	ld d, 0
	ld a, BANK("Sprite Buffers")
	call OpenSRAM
	ld hl, sOriginalTMWorking
	add hl, de
	ld b, [hl]
	jp CloseSRAM
.bag
	ld a, BANK("Sprite Buffers")
	call OpenSRAM
	ld hl, sBagWorking
.loop
	inc hl
	ld a, [hli]
	cp $ff
	jr z, .notInBag
	cp b
	jr nz, .loop
	ld a, [hl]
	ld b, a
	jp CloseSRAM
.notInBag
	ld b, 0
	jp CloseSRAM
