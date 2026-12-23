; function to add an item (in varying quantities) to the player's bag or PC box
; INPUT:
; hl = address of inventory (either wNumBagItems or wNumBoxItems)
; [wCurItem] = item ID
; [wItemQuantity] = item quantity
; sets carry flag if successful, unsets carry flag if unsuccessful
AddItemToInventory_::
	ld a, h
	cp HIGH(wNumBagItems)
	jr nz, .ordinary
	ld a, l
	cp LOW(wNumBagItems)
	jr nz, .ordinary
	ld a, [wCurItem]
	cp TM01
	jr c, .bag
	cp TM01 + NUM_TMS
	jr nc, .bag
	farcall AddOriginalTM
	ret
.bag
	push hl
	ld a, BANK("Sprite Buffers")
	call OpenSRAM
	ld hl, sBagWorking
	call .ordinary
	push af
	ld a, [sBagWorking]
	ld [wNumBagItems], a
	call CloseSRAM
	pop af
	pop hl
	ret
.ordinary
	call .canAdd
	ret nc
	push bc
	push de
	push hl
	ld a, [hli]
	ld c, a
	ld a, [wItemQuantity]
	ld d, a
.scan
	ld a, c
	and a
	jr z, .append
	ld a, [hli]
	ld b, a
	ld a, [wCurItem]
	cp b
	jr nz, .next
	ld a, 99
	sub [hl]
	cp d
	jr nc, .finishStack
	ld b, a
	ld a, d
	sub b
	ld d, a
	ld [hl], 99
.next
	inc hl
	dec c
	jr .scan
.finishStack
	ld a, [hl]
	add d
	ld [hl], a
	jr .success
.append
	ld a, [wCurItem]
	ld [hli], a
	ld a, d
	ld [hli], a
	ld [hl], $ff
	pop hl
	inc [hl]
	push hl
.success
	pop hl
	pop de
	pop bc
	scf
	ret

; Check capacity before changing any stack. The requested quantity is 1–99.
.canAdd
	push hl
	push bc
	push de
	ld d, PC_ITEM_CAPACITY
	ld a, h
	cp HIGH(sBagWorking)
	jr nz, .capacityReady
	ld a, l
	cp LOW(sBagWorking)
	jr nz, .capacityReady
	ld d, BAG_ITEM_CAPACITY
.capacityReady
	ld a, [hli]
	cp d
	jr c, .fits
	ld c, a
	ld a, [wItemQuantity]
	ld d, a
.capacityScan
	ld a, [hli]
	ld b, a
	ld a, [wCurItem]
	cp b
	jr nz, .capacityNext
	ld a, 99
	sub [hl]
	cp d
	jr nc, .fits
	ld e, a
	ld a, d
	sub e
	ld d, a
.capacityNext
	inc hl
	dec c
	jr nz, .capacityScan
	and a
	jr .checked
.fits
	scf
.checked
	pop de
	pop bc
	pop hl
	ret

; function to remove an item (in varying quantities) from the player's bag or PC box
; INPUT:
; hl = address of inventory (either wNumBagItems or wNumBoxItems)
; [wWhichPokemon] = index (within the inventory) of the item to remove
; [wItemQuantity] = quantity to remove
RemoveItemFromInventory_::
	ld a, h
	cp HIGH(wNumBagItems)
	jr nz, .ordinary
	ld a, l
	cp LOW(wNumBagItems)
	jr nz, .ordinary
	push hl
	ld a, BANK("Sprite Buffers")
	call OpenSRAM
	ld hl, sBagWorking
	call .ordinary
	ld a, [sBagWorking]
	ld [wNumBagItems], a
	call CloseSRAM
	pop hl
	ret
.ordinary
	push hl
	inc hl
	ld a, [wWhichPokemon] ; index (within the inventory) of the item being removed
	add a
	add l
	ld l, a
	jr nc, .noCarry
	inc h
.noCarry
	inc hl
	ld a, [wItemQuantity] ; quantity being removed
	ld e, a
	ld a, [hl] ; a = current quantity
	sub e
	ld [hld], a ; store new quantity
	ld [wMaxItemQuantity], a
	and a
	jr nz, .skipMovingUpSlots
; if the remaining quantity is 0,
; remove the emptied item slot and move up all the following item slots
	ld e, l
	ld d, h
	inc de
	inc de ; de = address of the slot following the emptied one
.loop ; loop to move up the following slots
	ld a, [de]
	inc de
	ld [hli], a
	cp $ff
	jr nz, .loop
; update menu info
	xor a
	ld [wListScrollOffset], a
	ld [wCurrentMenuItem], a
	ld [wBagSavedMenuItem], a
	ld [wSavedListScrollOffset], a
	pop hl
	ld a, [hl] ; a = number of items in inventory
	dec a ; decrement the number of items
	ld [hl], a ; store new number of items
	ld [wListCount], a
	cp 2
	jr c, .done
	ld [wMaxMenuItem], a
	jr .done
.skipMovingUpSlots
	pop hl
.done
	ret
