; The scientist in the Safari Zone Center Rest House. Both menus are drawn on
; the saved party screen; the overworld stays in buffer 2 until the dialogue ends.
MoveTutor::
	jp SafariZoneMoveRelearner.TutorEntry

SafariZoneMoveRelearner::
	xor a
	ld [wRelearnerTutorMove], a
	call SaveScreenTilesToBuffer2
	ld hl, .IntroText
	call PrintText
	ld hl, .OfferText
	call PrintText
	call YesNoChoice
	ld a, [wCurrentMenuItem]
	and a
	jp nz, .goodbye
	jr .party

.TutorEntry
	call SaveScreenTilesToBuffer2
	ld a, [wRelearnerTutorMove]
	ld [wNamedObjectIndex], a
	call GetMoveName
	call CopyToStringBuffer ; keep the offered move name for the dialogue
	ld hl, .TutorIntroText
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
	ld a, [wRelearnerTutorMove]
	and a
	jr z, .partyMenuTypeReady
	ld a, TUTOR_PARTY_MENU
	ld [wPartyMenuTypeOrMessageID], a
.partyMenuTypeReady
	xor a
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
	ld [wRelearnerPartyIndex], a
	call SaveScreenTilesToBuffer1

	farcall RelearnerBuildCandidates
	ld a, [wRelearnerTutorMove]
	and a
	jr z, .reminderCandidates
	xor a
	ld [wRelearnerCount], a
	farcall BuildMoveTutorCandidates
	ld a, [wRelearnerCount]
	and a
	jr z, .noTutorMove
	ld b, a
	ld hl, wRelearnerCandidates
	ld a, [wRelearnerTutorMove]
	ld c, a
.findTutorMove
	ld a, [hli]
	cp c
	jr z, .tutorMoveFound
	dec b
	jr nz, .findTutorMove
.noTutorMove
	ld hl, .NoMovesText
	call PrintText
	jp .partyMenu
.tutorMoveFound
	ld a, c
	ld [wRelearnerSelectedMove], a
	jr .chooseSlot
.reminderCandidates
	ld a, [wRelearnerCount]
	and a
	jr nz, .chooseMove
	ld hl, .NoMovesText
	call PrintText
	jp .partyMenu

.chooseMove
	call .ChooseCandidate
	jp c, .partyMenu
.chooseSlot
	call .FindEmptySlot
	jr c, .teach
	call .ChooseForgetSlot
	jp c, .partyMenu
.teach
	call .ValidateAndTeach
	and a
	jr z, .learned
	dec a
	jr z, .notEnoughMoney
	ld hl, .InvalidText
	jr .feedback
.notEnoughMoney
	ld hl, .NotEnoughMoneyText
	jr .feedback
.learned
	ld hl, .LearnedText
	ld a, [wRelearnerTutorMove]
	and a
	jr z, .feedback
	ld hl, .TutorLearnedText
.feedback
	push hl
	call .RestorePartyScreen
	pop hl
	call PrintText
	jp .partyMenu

.leaveParty
	call GBPalWhiteOutWithDelay3
	call RestoreScreenTilesAndReloadTilePatterns
	call LoadGBPal
.goodbye
	ld hl, .GoodbyeText
	jp PrintText

; The candidate list has five visible rows. On a Down/Up press past its edge,
; HandleMenuInput returns because wMenuWatchMovingOutOfBounds is set. Shift the
; page by one row, keeping the cursor at that edge, until Cancel is reachable.
.ChooseCandidate
	xor a
	ld [wRelearnerPageStart], a
	ld [wRelearnerCursor], a
.candidateRedraw
	call .DrawCandidateMenu
.candidateInput
	call HandleMenuInput
	bit B_PAD_B, a
	jr nz, .candidateCancel
	bit B_PAD_A, a
	jr nz, .candidateSelected
	bit B_PAD_DOWN, a
	jr nz, .candidateDown
	bit B_PAD_UP, a
	jr nz, .candidateUp
	jr .candidateInput ; ignore the menu's no-input timeout
.candidateDown
	ld a, [wCurrentMenuItem]
	ld b, a
	ld a, [wRelearnerPageStart]
	add b
	ld b, a
	ld a, [wRelearnerCount] ; Cancel has this absolute index
	cp b
	jr z, .candidateInput
	jr c, .candidateInput
	ld hl, wRelearnerPageStart
	inc [hl]
	ld a, 4
	ld [wRelearnerCursor], a
	jr .candidateRedraw
.candidateUp
	ld a, [wRelearnerPageStart]
	and a
	jr z, .candidateInput
	dec a
	ld [wRelearnerPageStart], a
	xor a
	ld [wRelearnerCursor], a
	jr .candidateRedraw
.candidateSelected
	ld a, [wCurrentMenuItem]
	ld b, a
	ld a, [wRelearnerPageStart]
	add b
	ld c, a
	ld a, [wRelearnerCount]
	cp c
	jr z, .candidateCancel
	jr c, .candidateCancel
	ld hl, wRelearnerCandidates
	ld b, 0
	add hl, bc
	ld a, [hl]
	ld [wRelearnerSelectedMove], a
	xor a
	ld [wMenuWatchMovingOutOfBounds], a
	ld hl, hUILayoutFlags
	res BIT_DOUBLE_SPACED_MENU, [hl]
	ret
.candidateCancel
	xor a
	ld [wMenuWatchMovingOutOfBounds], a
	ld hl, hUILayoutFlags
	res BIT_DOUBLE_SPACED_MENU, [hl]
	scf
	ret

.DrawCandidateMenu
	call .RestorePartyScreen
	hlcoord 1, 1
	lb bc, 8, 16
	call TextBoxBorder
	ld a, [wRelearnerPartyIndex]
	ld hl, wPartyMonNicks
	call GetPartyMonName
	hlcoord 3, 2
	call PlaceString
	xor a
	ld [wRelearnerDrawRow], a
.drawCandidateRow
	ld a, [wRelearnerDrawRow]
	cp 5
	jr z, .candidateMenuSetup
	ld b, a
	ld a, [wRelearnerPageStart]
	add b
	ld c, a
	ld a, [wRelearnerCount]
	cp c
	jr c, .candidateMenuSetup
	jr z, .candidateCancelRow
	ld hl, wRelearnerCandidates
	ld b, 0
	add hl, bc
	ld a, [hl]
	ld [wNamedObjectIndex], a
	call GetMoveName
	jr .placeCandidateRow
.candidateCancelRow
	ld de, .CancelString
.placeCandidateRow
	ld a, [wRelearnerDrawRow]
	call .MenuRowAddress
	call PlaceString
	ld hl, wRelearnerDrawRow
	inc [hl]
	jr .drawCandidateRow
.candidateMenuSetup
	ld a, [wRelearnerCount]
	ld b, a
	ld a, [wRelearnerPageStart]
	ld c, a
	ld a, b
	sub c
	cp 4
	jr c, .candidateMaxReady
	ld a, 4
.candidateMaxReady
	ld b, a
	ld a, 1
	ld [wMenuWatchMovingOutOfBounds], a
	ld a, [wRelearnerCursor]
	jp .ConfigureMenu

.ChooseForgetSlot
	xor a
	ld [wRelearnerCursor], a
.forgetRedraw
	call .DrawForgetMenu
.forgetInput
	call HandleMenuInput
	bit B_PAD_B, a
	jr nz, .forgetCancel
	bit B_PAD_A, a
	jr z, .forgetInput
	ld a, [wCurrentMenuItem]
	cp NUM_MOVES
	jr nc, .forgetCancel
	ld [wRelearnerSelectedSlot], a
	ld [wRelearnerCursor], a
	call .PartyMoves
	ld a, [wRelearnerSelectedSlot]
	ld c, a
	ld b, 0
	add hl, bc
	ld a, [hl]
	call IsMoveHM
	jr nc, .forgetAccepted
	ld hl, hUILayoutFlags
	res BIT_DOUBLE_SPACED_MENU, [hl]
	call .RestorePartyScreen
	ld hl, .HMCantForgetText
	call PrintText
	jr .forgetRedraw
.forgetAccepted
	ld hl, hUILayoutFlags
	res BIT_DOUBLE_SPACED_MENU, [hl]
	and a
	ret
.forgetCancel
	ld hl, hUILayoutFlags
	res BIT_DOUBLE_SPACED_MENU, [hl]
	scf
	ret

.DrawForgetMenu
	call .RestorePartyScreen
	hlcoord 1, 1
	lb bc, 8, 16
	call TextBoxBorder
	hlcoord 3, 2
	ld de, .ForgetString
	call PlaceString
	xor a
	ld [wRelearnerDrawRow], a
.drawForgetRow
	ld a, [wRelearnerDrawRow]
	cp NUM_MOVES
	jr z, .drawForgetCancel
	call .PartyMoves
	ld a, [wRelearnerDrawRow]
	ld c, a
	ld b, 0
	add hl, bc
	ld a, [hl]
	ld [wNamedObjectIndex], a
	call GetMoveName
	ld a, [wRelearnerDrawRow]
	call .MenuRowAddress
	call PlaceString
	ld hl, wRelearnerDrawRow
	inc [hl]
	jr .drawForgetRow
.drawForgetCancel
	ld a, NUM_MOVES
	call .MenuRowAddress
	ld de, .CancelString
	call PlaceString
	xor a
	ld [wMenuWatchMovingOutOfBounds], a
	ld b, NUM_MOVES
	ld a, [wRelearnerCursor]
	jp .ConfigureMenu

; A is cursor row; B is max row. One tile line per entry.
.ConfigureMenu
	ld c, a
	ld hl, wTopMenuItemY
	ld a, 4
	ld [hli], a
	ld a, 3
	ld [hli], a
	ld a, c
	ld [hli], a ; wCurrentMenuItem
	inc hl
	ld a, b
	ld [hli], a ; wMaxMenuItem
	ld a, PAD_A | PAD_B
	ld [hli], a ; wMenuWatchedKeys
	xor a
	ld [hl], a ; wLastMenuItem
	ld hl, hUILayoutFlags
	set BIT_DOUBLE_SPACED_MENU, [hl]
	ret

; A = 0..4; names start at column 5, rows 4..8.
.MenuRowAddress
	hlcoord 5, 4
	and a
	ret z
	ld bc, SCREEN_WIDTH
.row
	add hl, bc
	dec a
	jr nz, .row
	ret

.FindEmptySlot
	call .PartyMoves
	ld b, 0
.emptyLoop
	ld a, [hli]
	and a
	jr z, .foundEmpty
	inc b
	ld a, b
	cp NUM_MOVES
	jr c, .emptyLoop
	and a
	ret
.foundEmpty
	ld a, b
	ld [wRelearnerSelectedSlot], a
	scf
	ret

; Return 0 after writing move, PP, and one BCD debit; 1 on low balance;
; 2 on any stale/invalid selection. No display routine interrupts the writes.
.ValidateAndTeach
	ld a, [wRelearnerPartyIndex]
	cp PARTY_LENGTH
	jp nc, .invalid
	ld b, a
	ld a, [wPartyCount]
	cp b
	jp z, .invalid
	jp c, .invalid
	ld hl, wPartySpecies
	ld c, b
	ld b, 0
	add hl, bc
	ld a, [wRelearnerSpecies]
	cp [hl]
	jp nz, .invalid
	ld hl, wPartyMon1Level
	ld bc, PARTYMON_STRUCT_LENGTH
	ld a, [wRelearnerPartyIndex]
	call AddNTimes
	ld a, [wRelearnerLevel]
	cp [hl]
	jp nz, .invalid
	ld a, [wRelearnerSelectedMove]
	and a
	jp z, .invalid
	cp NUM_ATTACKS + 1
	jp nc, .invalid
	ld b, a
	ld a, [wRelearnerCount]
	and a
	jp z, .invalid
	ld c, a
	ld hl, wRelearnerCandidates
.candidateCheck
	ld a, [hl]
	cp b
	jr z, .candidateValid
	inc hl
	dec c
	jr nz, .candidateCheck
	jp .invalid
.candidateValid
	ld a, [wRelearnerSelectedSlot]
	cp NUM_MOVES
	jp nc, .invalid
	call .PartyMoves
	push hl
	ld d, NUM_MOVES
.knownCheck
	ld a, [wRelearnerSelectedMove]
	cp [hl]
	jr z, .knownInvalid
	inc hl
	dec d
	jr nz, .knownCheck
	pop hl
	ld a, [wRelearnerSelectedSlot]
	ld c, a
	ld b, 0
	add hl, bc
	ld a, [hl]
	and a
	jr z, .slotValid
	call IsMoveHM
	jp c, .invalid
.slotValid
	call .LoadPrice
	call HasEnoughMoney
	jr c, .insufficient
	farcall RelearnerLoadBasePP
	call .PartyMoves
	ld a, [wRelearnerSelectedSlot]
	ld c, a
	ld b, 0
	add hl, bc
	ld a, [wRelearnerSelectedMove]
	ld [hl], a
	ld bc, MON_PP - MON_MOVES
	add hl, bc
	ld a, [wRelearnerScratch]
	ld [hl], a ; base PP, with no inherited PP Up bits
	xor a
	ld hl, wRelearnerPrice
	ld [hli], a
	ld a, $10
	ld [hli], a
	xor a
	ld [hl], a
	ld de, wPlayerMoney + 2
	ld c, 3
	predef SubBCDPredef
	xor a
	ret
.knownInvalid
	pop hl
.invalid
	ld a, 2
	ret
.insufficient
	ld a, 1
	ret

.PartyMoves
	ld hl, wPartyMon1Moves
	ld bc, PARTYMON_STRUCT_LENGTH
	ld a, [wRelearnerPartyIndex]
	jp AddNTimes

.RestorePartyScreen
	call ClearSprites
	call LoadScreenTilesFromBuffer1
	jp LoadGBPal

.LoadPrice
	xor a
	ldh [hMoney], a
	ld a, $10
	ldh [hMoney + 1], a
	xor a
	ldh [hMoney + 2], a
	ret

.CancelString
	db "CANCEL@"
.ForgetString
	db "FORGET WHICH?@"

.TutorIntroText
	text "I can teach you"
	line "@"
	text_ram wStringBuffer
	text ".@"
	text_waitbutton
	text_end
.IntroText
	text "I'm a move tutor"
	line "and relearn moves.@"
	text_waitbutton
	text_end
.OfferText
	text "Learn a move"
	line "for ¥1000?@"
	text_end
.WhichPokemonText
	text "Which #MON?@"
	text_end
.NoMovesText
	text "No moves available"
	line "for this #MON.@"
	text_waitbutton
	text_end
.HMCantForgetText
	text "An HM move can't"
	line "be forgotten.@"
	text_waitbutton
	text_end
.NotEnoughMoneyText
	text "You need ¥1000"
	line "for this service.@"
	text_waitbutton
	text_end
.InvalidText
	text "Can't teach that"
	line "move right now.@"
	text_waitbutton
	text_end
.LearnedText
	text "Move remembered!"
	line "Paid ¥1000.@"
	text_waitbutton
	text_end
.TutorLearnedText
	text "Move learned!"
	line "Paid ¥1000.@"
	text_waitbutton
	text_end
.GoodbyeText
	text "Come back anytime!@"
	text_end

; Uses wRelearnerPartyIndex and returns carry on cancel.
; The caller must save the base screen in buffer 1 first.
ChooseRelearnerForgetSlot::
	jp SafariZoneMoveRelearner.ChooseForgetSlot
