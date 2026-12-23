; Test the selected species against the independently stored 72-bit matrix.
; wMoveNum is the move being taught; c is nonzero when compatible.
CanLearnTM:
	ld a, [wCurPartySpecies]
	ld [wCurSpecies], a
	call GetMonHeader ; callers also use the loaded species header
	ld hl, TechnicalMachines
	ld a, [wMoveNum]
	ld b, a
	ld c, 0
.find
	ld a, [hli]
	cp -1
	jr z, .no
	cp b
	jr z, .found
	inc c
	jr .find
.found
	push bc
	ld a, [wCurPartySpecies]
IF DEF(GHOST_MAROWAK)
	cp GHOST_MAROWAK
	jr z, .ghost
ENDC
	cp MISSINGNO
	jr z, .missingno
	ld [wPokedexNum], a
	predef IndexToPokedex
	ld a, [wPokedexNum]
	and a
	jr z, .invalid
	cp 154
	jr nc, .invalid
	dec a
	jr .row
.missingno
	ld a, 152
.row
	ld bc, 9
	ld hl, TMCompatibility
	call AddNTimes
	jr .test
IF DEF(GHOST_MAROWAK)
.ghost
	ld hl, GhostMarowakTMCompatibility
ENDC
.test
	pop bc
	ld a, c
	and 7
	ld b, a
	ld a, c
	srl a
	srl a
	srl a
	ld e, a
	ld d, 0
	add hl, de
	ld a, [hl]
.bit
	inc b
.shift
	dec b
	jr z, .result
	srl a
	jr .shift
.result
	and 1
	ld c, a
	ret
.invalid
	pop bc
.no
	ld c, 0
	ret

; Convert physical TM/HM number in wTempTMHM to a move.
TMToMove:
	ld a, [wTempTMHM]
	dec a
	ld hl, TechnicalMachines
	ld b, 0
	ld c, a
	add hl, bc
	ld a, [hl]
	ld [wTempTMHM], a
	ret

INCLUDE "data/moves/tmhm_moves.asm"
INCLUDE "data/moves/tm_compatibility.asm"

; The saved extension is independent of the original save checksum.
ExpandedTMInitialize::
	ld hl, wExpandedTMCounts
	ld bc, EXPANDED_TM_COUNT
	xor a
	jp FillMemory

; Build a sorted list of owned TMs in the SRAM case workspace.
BuildTMCaseList::
	ld a, BANK("Sprite Buffers")
	call OpenSRAM
	ld hl, sTMCaseList
	ld [hl], 0
	inc hl
	ld de, sOriginalTMWorking
	ld b, NUM_TMS
	ld c, TM01
.original
	ld a, [de]
	call .append
	inc de
	inc c
	dec b
	jr nz, .original
	ld de, wExpandedTMCounts
	ld b, EXPANDED_TM_COUNT
	ld c, EXPANDED_TM_FIRST
.expanded
	ld a, [de]
	call .append
	inc de
	inc c
	dec b
	jr nz, .expanded
	ld [hl], $ff
	ld a, [sTMCaseList]
	ld [wItemList], a
	jp CloseSRAM
.append
	and a
	ret z
	ld [hl], c
	inc hl
	ld [hli], a
	push hl
	ld hl, sTMCaseList
	inc [hl]
	pop hl
	ret

ExpandedTMSave::
	ld a, BANK("Save Data")
	call OpenSRAM
	xor a
	ld [sExpandedTMHeader], a
	ld hl, wExpandedTMCounts
	ld de, sExpandedTMCounts
	ld bc, EXPANDED_TM_COUNT
	call CopyData
	ld hl, sExpandedTMCounts
	call ExpandedTMChecksum
	ld [sExpandedTMHeader + 2], a
	ld a, $4d
	ld [sExpandedTMHeader + 1], a
	ld a, $54
	ld [sExpandedTMHeader], a
	jp CloseSRAM

ExpandedTMLoad::
	call ExpandedTMInitialize
	ld a, BANK("Save Data")
	call OpenSRAM
	ld a, [sExpandedTMHeader]
	cp $54
	jr nz, .done
	ld a, [sExpandedTMHeader + 1]
	cp $4d
	jr nz, .done
	ld hl, sExpandedTMCounts
	call ExpandedTMChecksum
	ld hl, sExpandedTMHeader + 2
	cp [hl]
	jr nz, .done
	ld hl, sExpandedTMCounts
	ld b, EXPANDED_TM_COUNT
.validate
	ld a, [hli]
	cp 100
	jr nc, .done
	dec b
	jr nz, .validate
	ld hl, sExpandedTMCounts
	ld de, wExpandedTMCounts
	ld bc, EXPANDED_TM_COUNT
	call CopyData
.done
	jp CloseSRAM

ExpandedTMChecksum:
	ld b, EXPANDED_TM_COUNT
	xor a
.loop
	add [hl]
	inc hl
	dec b
	jr nz, .loop
	ret

; Append the gated TM counter stock to ordinary shop stock.
AddShopTMs::
	ld a, [wCurMap]
	cp PEWTER_MART
	jr z, .pewter
	cp CERULEAN_MART
	jr z, .cerulean
	cp VERMILION_MART
	jr z, .vermilion
	cp CELADON_MART_2F
	jr z, .celadon
	cp INDIGO_PLATEAU_LOBBY
	ret nz
	ld a, [wObtainedBadges]
	cp $ff
	ret nz
	ld hl, IndigoTMStock
	jr .append
.pewter
	ld a, [wObtainedBadges]
	bit BIT_BOULDERBADGE, a
	ret z
	ld hl, PewterTMStock
	jr .append
.cerulean
	ld a, [wObtainedBadges]
	bit BIT_CASCADEBADGE, a
	ret z
	ld hl, CeruleanTMStock
	jr .append
.vermilion
	ld a, [wObtainedBadges]
	bit BIT_CASCADEBADGE, a
	ret z
	ld b, HM_CUT
	call IsItemInBag
	ret z
	ld hl, VermilionTMStock
	jr .append
.celadon
	ld a, [wItemListPointer]
	cp LOW(CeladonMart2FClerk2Text + 1)
	ret nz
	ld a, [wItemListPointer + 1]
	cp HIGH(CeladonMart2FClerk2Text + 1)
	ret nz
	ld hl, CeladonTMStock
.append
	push hl
	ld a, [wItemList]
	ld e, a
	ld d, 0
	ld hl, wItemList + 1
	add hl, de
	ld d, h
	ld e, l
	pop hl
.next
	ld a, [hli]
	cp $ff
	jr z, .end
	ld [de], a
	inc de
	ld a, [wItemList]
	inc a
	ld [wItemList], a
	jr .next
.end
	ld a, $ff
	ld [de], a
	ret

PewterTMStock:
	FOR n, 0, 8
		db TM01 + n
	ENDR
	FOR n, 0, 4
		db EXPANDED_TM_FIRST + n
	ENDR
	db -1
CeruleanTMStock:
	FOR n, 8, 16
		db TM01 + n
	ENDR
	FOR n, 4, 8
		db EXPANDED_TM_FIRST + n
	ENDR
	db -1
VermilionTMStock:
	FOR n, 16, 24
		db TM01 + n
	ENDR
	FOR n, 8, 12
		db EXPANDED_TM_FIRST + n
	ENDR
	db -1
CeladonTMStock:
	FOR n, 24, 32
		db TM01 + n
	ENDR
	FOR n, 12, 17
		db EXPANDED_TM_FIRST + n
	ENDR
	db -1
IndigoTMStock:
	FOR n, 32, 50
		db TM01 + n
	ENDR
	db -1

; Return carry when a shop-specific TM price was supplied.
GetSpecialTMPrice::
	ld a, [wListMenuID]
	cp MOVESLISTMENU
	jr z, .notSpecial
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
	scf
	ret
.ordinary
	ld a, [wCurItem]
	cp TM01
	jr c, .notSpecial
	ld a, [wListMenuID]
	cp PRICEDITEMLISTMENU
	jr nz, .notSpecial
	ldh a, [hHalveItemPrices]
	and a
	jr nz, .notSpecial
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
	jr .notSpecial
.shopPrice
	inc hl
	ld de, hItemPrice
	ld bc, 3
	call CopyData
	ld de, hItemPrice
	scf
	ret
.notSpecial
	and a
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
