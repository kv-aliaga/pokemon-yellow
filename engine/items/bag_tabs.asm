; Bag tabs are views of the working inventory. The stored order is unchanged.
DEF BAG_TAB_COUNT EQU 5

; Initialize only for the player's Bag, leaving all other list menus alone.
BeginBagTabs::
	xor a
	ld [wBagTabActive], a
	ld a, [wListMenuID]
	cp ITEMLISTMENU
	ret nz
	ld a, [wListPointer]
	cp LOW(wNumBagItems)
	ret nz
	ld a, [wListPointer + 1]
	cp HIGH(wNumBagItems)
	ret nz
	ld a, 1
	ld [wBagTabActive], a
	xor a
	ld [wBagTab], a
	ld [wCurrentMenuItem], a
	ld [wListScrollOffset], a
	jp BuildBagTab

; Build the ordered mapping from visible slots to actual Bag slots.
BuildBagTab::
	ld a, BANK("Sprite Buffers")
	call OpenSRAM
	ld hl, sBagWorking + 1
	ld de, sBagViewIndices
	ld b, 0 ; physical slot
	ld c, 0 ; visible count
.loop
	ld a, [hli]
	cp $ff
	jr z, .done
	push hl
	push bc
	push de
	call GetBagItemTab
	ld b, a
	ld a, [wBagTab]
	and a
	jr z, .include
	cp b
	jr nz, .exclude
.include
	pop de
	pop bc
	ld a, b
	ld [de], a
	inc de
	inc c
	push bc
	push de
	jr .continue
.exclude
.continue
	pop de
	pop bc
	pop hl
	inc hl ; quantity
	inc b
	jr .loop
.done
	ld a, c
	ld [sBagViewCount], a
	ld [wListCount], a
	jp CloseSRAM

; A = item ID. Return 1 balls, 2 medicine, 3 key items, 4 other.
GetBagItemTab:
	cp MASTER_BALL
	jr z, .ball
	cp ULTRA_BALL
	jr z, .ball
	cp GREAT_BALL
	jr z, .ball
	cp POKE_BALL
	jr z, .ball
	cp ANTIDOTE
	jr c, .notMedicine
	cp POTION + 1
	jr c, .medicine
	cp FULL_HEAL
	jr c, .notMedicine
	cp MAX_REVIVE + 1
	jr c, .medicine
	cp FRESH_WATER
	jr c, .notMedicine
	cp LEMONADE + 1
	jr c, .medicine
	cp PP_UP
	jr c, .notMedicine
	cp MAX_ELIXER + 1
	jr c, .medicine
.notMedicine
	ld hl, BagKeyItems
	ld b, a
.keyLoop
	ld a, [hli]
	and a
	jr z, .other
	cp b
	jr nz, .keyLoop
	jr .key
.other
	ld a, 4
	ret
.ball
	ld a, 1
	ret
.medicine
	ld a, 2
	ret
.key
	ld a, 3
	ret

BagKeyItems:
	db TOWN_MAP, BICYCLE, SURFBOARD, SAFARI_BALL, POKEDEX
	db OLD_AMBER, DOME_FOSSIL, HELIX_FOSSIL, SECRET_KEY, BIKE_VOUCHER
	db CARD_KEY, SPECIAL_STONE, S_S_TICKET, GOLD_TEETH, COIN_CASE
	db OAKS_PARCEL, ITEMFINDER, SILPH_SCOPE, POKE_FLUTE, LIFT_KEY
	db OLD_ROD, GOOD_ROD, SUPER_ROD, 0

; A = visible slot. Return physical slot in A, preserving BC and DE.
MapBagTabIndex::
	push hl
	push de
	ld l, a
	ld h, 0
	ld de, sBagViewIndices
	add hl, de
	ld a, BANK("Sprite Buffers")
	call OpenSRAM
	ld a, [hl]
	ld h, a
	call CloseSRAM
	ld a, h
	pop de
	pop hl
	ret

FinishBagTabSelection::
	ld a, [wBagTabActive]
	and a
	ret z
	ld a, [wWhichPokemon]
	call MapBagTabIndex
	ld [wWhichPokemon], a
	ret

; Called by the list menu when the player presses left or right.
ChangeBagTab::
	ld a, [wBagTabActive]
	and a
	ret z
	ldh a, [hJoy5]
	bit B_PAD_RIGHT, a
	jr nz, .right
	bit B_PAD_LEFT, a
	ret z
	ld a, [wBagTab]
	and a
	jr nz, .left
	ld a, BAG_TAB_COUNT
.left
	dec a
	jr .set
.right
	ld a, [wBagTab]
	inc a
	cp BAG_TAB_COUNT
	jr c, .set
	xor a
.set
	ld [wBagTab], a
	xor a
	ld [wCurrentMenuItem], a
	ld [wListScrollOffset], a
	ld [wMenuItemToSwap], a
	jp BuildBagTab

DrawBagTab::
	ld a, [wBagTabActive]
	and a
	ret z
	ld a, [wBagTab]
	add a
	ld e, a
	ld d, 0
	ld hl, BagTabNames
	add hl, de
	ld a, [hli]
	ld d, [hl]
	ld e, a
	hlcoord 6, 3
	jp PlaceString

BagTabNames:
	dw .all, .balls, .medicine, .key, .other
.all: db "ALL L/R@"
.balls: db "BALLS L/R@"
.medicine: db "MEDICINE L/R@"
.key: db "KEY ITEMS L/R@"
.other: db "OTHER L/R@"

DisplayChooseQuantityMenu_::
; text box dimensions/coordinates for just quantity
	hlcoord 15, 9
	lb bc, 1, 3 ; height and width
	ld a, [wListMenuID]
	cp PRICEDITEMLISTMENU
	jr nz, .drawTextBox
; text box dimensions/coordinates for quantity and price
	hlcoord 7, 9
	lb bc, 1, 11  ; height and width
.drawTextBox
	call TextBoxBorder
	hlcoord 16, 10
	ld a, [wListMenuID]
	cp PRICEDITEMLISTMENU
	jr nz, .printInitialQuantity
	hlcoord 8, 10
.printInitialQuantity
	ld de, InitialQuantityText
	call PlaceString
	xor a
	ld [wItemQuantity], a ; initialize current quantity to 0
	jp .incrementQuantity
.waitForKeyPressLoop
	call JoypadLowSensitivity
	ldh a, [hJoyPressed] ; newly pressed buttons
	bit B_PAD_A, a
	jp nz, .buttonAPressed
	bit B_PAD_B, a
	jp nz, .buttonBPressed
	bit B_PAD_UP, a
	jr nz, .incrementQuantity
	bit B_PAD_DOWN, a
	jr nz, .decrementQuantity
	jr .waitForKeyPressLoop
.incrementQuantity
	ld a, [wMaxItemQuantity]
	inc a
	ld b, a
	ld hl, wItemQuantity ; current quantity
	inc [hl]
	ld a, [hl]
	cp b
	jr nz, .handleNewQuantity
; wrap to 1 if the player goes above the max quantity
	ld a, 1
	ld [hl], a
	jr .handleNewQuantity
.decrementQuantity
	ld hl, wItemQuantity ; current quantity
	dec [hl]
	jr nz, .handleNewQuantity
; wrap to the max quantity if the player goes below 1
	ld a, [wMaxItemQuantity]
	ld [hl], a
.handleNewQuantity
	hlcoord 17, 10
	ld a, [wListMenuID]
	cp PRICEDITEMLISTMENU
	jr nz, .printQuantity
.printPrice
	ld c, $03
	ld a, [wItemQuantity]
	ld b, a
	ld hl, hMoney ; total price
; initialize total price to 0
	xor a
	ld [hli], a
	ld [hli], a
	ld [hl], a
.addLoop ; loop to multiply the individual price by the quantity to get the total price
	ld de, hMoney + 2
	ld hl, hItemPrice + 2
	push bc
	predef AddBCDPredef ; add the individual price to the current sum
	pop bc
	dec b
	jr nz, .addLoop
	ldh a, [hHalveItemPrices]
	and a ; should the price be halved (for selling items)?
	jr z, .skipHalvingPrice
	xor a
	ldh [hDivideBCDDivisor], a
	ldh [hDivideBCDDivisor + 1], a
	ld a, $02
	ldh [hDivideBCDDivisor + 2], a
	predef DivideBCDPredef3 ; halves the price
; store the halved price
	ldh a, [hDivideBCDQuotient]
	ldh [hMoney], a
	ldh a, [hDivideBCDQuotient + 1]
	ldh [hMoney + 1], a
	ldh a, [hDivideBCDQuotient + 2]
	ldh [hMoney + 2], a
.skipHalvingPrice
	hlcoord 12, 10
	ld de, SpacesBetweenQuantityAndPriceText
	call PlaceString
	ld de, hMoney ; total price
	ld c, 3 | LEADING_ZEROES | MONEY_SIGN
	call PrintBCDNumber
	hlcoord 9, 10
.printQuantity
	ld de, wItemQuantity ; current quantity
	lb bc, LEADING_ZEROES | 1, 2 ; 1 byte, 2 digits
	call PrintNumber
	jp .waitForKeyPressLoop
.buttonAPressed ; the player chose to make the transaction
	xor a
	ld [wMenuItemToSwap], a ; 0 means no item is currently being swapped
	ret
.buttonBPressed ; the player chose to cancel the transaction
	xor a
	ld [wMenuItemToSwap], a ; 0 means no item is currently being swapped
	ld a, $ff
	ret

InitialQuantityText::
	db "×01@"

SpacesBetweenQuantityAndPriceText::
	db "      @"
