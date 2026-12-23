GetItemPrice::
	ld a, [wCurItem]
	cp EXPANDED_TM_FIRST
	jr c, .ordinary
	cp EXPANDED_TM_END
	jr nc, .ordinary
	sub EXPANDED_TM_FIRST
	ld e, a
	ld d, 0
	ld hl, ExpandedTMPrices
	add hl, de
	add hl, de
	add hl, de
	ld de, hItemPrice
	ld bc, 3
	call CopyData
	ld de, hItemPrice
	ret
.ordinary
	ld a, [wCurItem]
	cp TM01
	jr c, .defaultPrice
	ld a, [wListMenuID]
	cp PRICEDITEMLISTMENU
	jr nz, .defaultPrice
	ldh a, [hHalveItemPrices]
	and a
	jr nz, .defaultPrice
	ld a, [wCurMap]
	ld hl, TMShopPrices
	ld b, 5
.findShop
	cp [hl]
	jr z, .shopPrice
	inc hl
	inc hl
	inc hl
	inc hl
	dec b
	jr nz, .findShop
	jr .defaultPrice
.shopPrice
	inc hl
	ld de, hItemPrice
	ld bc, 3
	call CopyData
	ld de, hItemPrice
	ret
.defaultPrice
; Stores item's price as BCD at hItemPrice (3 bytes)
; Input: [wCurItem] = item id
	ldh a, [hLoadedROMBank]
	push af
	ld a, [wListMenuID]
	cp MOVESLISTMENU
	ld a, BANK(ItemPrices)
	jr nz, .ok
	ld a, $f ; hardcoded Bank
.ok
	call BankswitchCommon
	ld hl, wItemPrices
	ld a, [hli]
	ld h, [hl]
	ld l, a
	ld a, [wCurItem]
	cp HM01
	jr nc, .getTMPrice
	ld bc, $3
.loop
	add hl, bc
	dec a
	jr nz, .loop
	dec hl
	ld a, [hld]
	ldh [hItemPrice + 2], a
	ld a, [hld]
	ldh [hItemPrice + 1], a
	ld a, [hl]
	ldh [hItemPrice], a
	jr .done
.getTMPrice
	ld a, BANK(GetMachinePrice)
	call BankswitchCommon
	call GetMachinePrice
.done
	ld de, hItemPrice
	pop af
	call BankswitchCommon
	ret

; BCD prices, one entry per shop offer, in TM51–TM67 order.
ExpandedTMPrices:
	rept 4
		db $00, $20, $00 ; Pewter
	endr
	rept 4
		db $00, $30, $00 ; Cerulean
	endr
	rept 4
		db $00, $40, $00 ; Vermilion
	endr
	rept 5
		db $00, $50, $00 ; Celadon
	endr
	assert @ - ExpandedTMPrices == EXPANDED_TM_COUNT * 3

; Map and BCD price charged for every TM bought at that counter.
TMShopPrices:
	db PEWTER_MART, $00, $20, $00
	db CERULEAN_MART, $00, $30, $00
	db VERMILION_MART, $00, $40, $00
	db CELADON_MART_2F, $00, $50, $00
	db INDIGO_PLATEAU_LOBBY, $00, $60, $00
