; Sara's service runs in a separate bank so the Safari house map keeps its
; existing text pointers and objects.
SaraHMRemover::
	call SaveScreenTilesToBuffer2
	ld hl, .IntroText
	call PrintText
	ld hl, .OfferText
	call PrintText
	call YesNoChoice
	ld a, [wCurrentMenuItem]
	and a
	jp nz, .goodbye

.party
	ld hl, .WhichPokemonText
	call PrintText
.partyMenu
	xor a
	ld [wPartyMenuTypeOrMessageID], a
	ld [wUpdateSpritesEnabled], a
	ld [wMenuItemToSwap], a
	call DisplayPartyMenu
	jp c, .leaveParty
	ld a, [wWhichPokemon]
	cp PARTY_LENGTH
	jp nc, .partyMenu
	ld b, a
	ld a, [wPartyCount]
	cp b
	jp z, .partyMenu
	jp c, .partyMenu
	ld a, b
	ld [wSaraHMPartyIndex], a
	; YesNoChoice is finished with buffer 1. Keep this party screen
	; behind the HM picker and its feedback messages.
	call SaveScreenTilesToBuffer1
	call .BuildHMSlots
	ld a, [wSaraHMCount]
	and a
	jr nz, .chooseHM
	ld hl, .NoHMText
	call PrintText
	jp .partyMenu

.chooseHM
	ld hl, .WhichHMText
	call PrintText
	call .DrawHMMenu
	ld hl, hUILayoutFlags
	set BIT_DOUBLE_SPACED_MENU, [hl] ; one tile row per choice
.waitForChoice
	call HandleMenuInput
	bit B_PAD_A, a
	jr nz, .gotChoice
	bit B_PAD_B, a
	jr z, .waitForChoice ; ignore the menu's no-input timeout
.gotChoice
	push af
	ld hl, hUILayoutFlags
	res BIT_DOUBLE_SPACED_MENU, [hl]
	pop af
	bit B_PAD_B, a
	jr nz, .cancelHM
	ld a, [wCurrentMenuItem]
	ld b, a
	ld a, [wSaraHMCount] ; Cancel is the final row
	cp b
	jr z, .cancelHM
	jr c, .cancelHM
	ld hl, wSaraHMSlots
	ld c, b
	ld b, 0
	add hl, bc
	ld a, [hl]
	push af
	call .RestorePartyScreen
	pop af
	ld [wSaraHMSelectedSlot], a
	call .ValidateSelection
	jr nc, .invalidSelection
	push hl
	call .LoadPrice
	call HasEnoughMoney
	pop hl
	jr c, .notEnoughMoney

	; Validation and the balance check precede both writes. No menu or exit
	; can interrupt the move/PP shift and the single BCD subtraction.
	push hl
	ld a, [wSaraHMSelectedSlot]
	call .ShiftSlots
	pop hl
	ld bc, MON_PP - MON_MOVES
	add hl, bc
	ld a, [wSaraHMSelectedSlot]
	call .ShiftSlots
	ld hl, wSaraHMPrice
	xor a
	ld [hli], a
	ld a, $10
	ld [hli], a
	xor a
	ld [hl], a
	; SubBCD walks backward from the least significant BCD byte.
	ld de, wPlayerMoney + 2
	ld c, 3
	predef SubBCDPredef
	ld hl, .RemovedText
	call PrintText
	jp .partyMenu

.cancelHM
	call .RestorePartyScreen
	jp .partyMenu
.notEnoughMoney
	ld hl, .NotEnoughMoneyText
	call PrintText
	jp .partyMenu
.invalidSelection
	ld hl, .NoHMText
	call PrintText
	jp .partyMenu
.leaveParty
	call GBPalWhiteOutWithDelay3
	call RestoreScreenTilesAndReloadTilePatterns
	call LoadGBPal
.goodbye
	ld hl, .GoodbyeText
	jp PrintText

.RestorePartyScreen
	call ClearSprites
	call LoadScreenTilesFromBuffer1
	jp LoadGBPal

; wSaraHMSlots maps each visible HM row to its original move slot.
; IsMoveHM clobbers BC, DE, and HL, so indices live in scratch bytes.
.BuildHMSlots
	xor a
	ld [wSaraHMCount], a
	ld [wSaraHMLoopIndex], a
.scan
	ld hl, wPartyMon1Moves
	ld bc, PARTYMON_STRUCT_LENGTH
	ld a, [wSaraHMPartyIndex]
	call AddNTimes
	ld a, [wSaraHMLoopIndex]
	ld c, a
	ld b, 0
	add hl, bc
	ld a, [hl]
	call IsMoveHM
	jr nc, .next
	ld a, [wSaraHMCount]
	ld c, a
	ld b, 0
	ld hl, wSaraHMSlots
	add hl, bc
	ld a, [wSaraHMLoopIndex]
	ld [hl], a
	ld hl, wSaraHMCount
	inc [hl]
.next
	ld hl, wSaraHMLoopIndex
	inc [hl]
	ld a, [hl]
	cp NUM_MOVES
	jr c, .scan
	ret

.DrawHMMenu
	hlcoord 3, 3
	lb bc, 7, 14 ; right edge x=18, bottom edge y=11
	call TextBoxBorder
	xor a
	ld [wSaraHMLoopIndex], a
.drawNext
	ld a, [wSaraHMLoopIndex]
	ld b, a
	ld a, [wSaraHMCount]
	cp b
	jr z, .drawCancel
	ld hl, wSaraHMSlots
	ld c, b
	ld b, 0
	add hl, bc
	ld a, [hl]
	ld c, a
	ld b, 0
	ld hl, wPartyMon1Moves
	push bc
	ld bc, PARTYMON_STRUCT_LENGTH
	ld a, [wSaraHMPartyIndex]
	call AddNTimes
	pop bc
	add hl, bc
	ld a, [hl]
	ld [wNamedObjectIndex], a
	call GetMoveName
	ld a, [wSaraHMLoopIndex]
	call .MenuRowAddress
	call PlaceString
	ld hl, wSaraHMLoopIndex
	inc [hl]
	jr .drawNext
.drawCancel
	ld a, [wSaraHMCount]
	call .MenuRowAddress
	ld de, .CancelString
	call PlaceString
	ld hl, wTopMenuItemY
	ld a, 4
	ld [hli], a
	ld a, 4
	ld [hli], a
	xor a
	ld [hli], a ; wCurrentMenuItem
	inc hl
	ld a, [wSaraHMCount]
	ld [hli], a ; wMaxMenuItem
	ld a, PAD_A | PAD_B
	ld [hli], a ; wMenuWatchedKeys
	xor a
	ld [hl], a ; wLastMenuItem
	ld [wMenuWatchMovingOutOfBounds], a
	ret

; A = row 0..4; return HL at column 6 of that row.
.MenuRowAddress
	hlcoord 6, 4
	and a
	ret z
	ld bc, SCREEN_WIDTH
.row
	add hl, bc
	dec a
	jr nz, .row
	ret

; Carry means the selected party member and original slot still contain an HM.
; Return HL pointing to that move byte.
.ValidateSelection
	ld a, [wSaraHMPartyIndex]
	cp PARTY_LENGTH
	jr nc, .invalid
	ld b, a
	ld a, [wPartyCount]
	cp b
	jr z, .invalid
	jr c, .invalid
	ld a, [wSaraHMSelectedSlot]
	cp NUM_MOVES
	jr nc, .invalid
	ld hl, wPartyMon1Moves
	ld bc, PARTYMON_STRUCT_LENGTH
	ld a, [wSaraHMPartyIndex]
	call AddNTimes
	ld a, [wSaraHMSelectedSlot]
	ld c, a
	ld b, 0
	add hl, bc
	ld a, [hl]
	push hl
	call IsMoveHM
	pop hl
	ret
.invalid
	and a
	ret

.LoadPrice
	xor a
	ldh [hMoney], a
	ld a, $10
	ldh [hMoney + 1], a
	xor a
	ldh [hMoney + 2], a
	ret

; HL points to the selected byte in a four-slot array, A is its slot index.
; Copy later bytes left, including the PP Up bits when called on MON_PP.
.ShiftSlots
	ld b, a
	ld a, NUM_MOVES - 1
	sub b
	ld c, a
	jr z, .clearLast
.shift
	inc hl
	ld a, [hld]
	ld [hli], a
	dec c
	jr nz, .shift
.clearLast
	xor a
	ld [hl], a
	ret

.CancelString
	db "CANCEL@"

.IntroText
	text "Hello! I'm Sara,"
	line "the HM remover.@"
	text_waitbutton
	text_end
.OfferText
	text "I'll remove an HM"
	line "for ¥1000. OK?@"
	text_end
.WhichPokemonText
	text "Which #MON?@"
	text_end
.WhichHMText
	text "Which HM?@"
	text_end
.NoHMText
	text "That #MON knows"
	line "no HM moves.@"
	text_waitbutton
	text_end
.NotEnoughMoneyText
	text "You need ¥1000"
	line "for this service.@"
	text_waitbutton
	text_end
.RemovedText
	text "HM removed!"
	line "That'll be ¥1000.@"
	text_waitbutton
	text_end
.GoodbyeText
	text "Come back anytime!@"
	text_end
