SafariZoneCenterRestHouse_Script:
	jp EnableAutoTextBoxDrawing

SafariZoneCenterRestHouse_TextPointers:
	def_text_pointers
	dw_const SafariZoneCenterRestHouseGirlText,      TEXT_SAFARIZONECENTERRESTHOUSE_GIRL
	dw_const SafariZoneCenterRestHouseScientistText, TEXT_SAFARIZONECENTERRESTHOUSE_SCIENTIST

SafariZoneCenterRestHouseGirlText:
	text_asm
	call SafariZoneCenterRestHouseMoveRelearner
	jp TextScriptEnd

SafariZoneCenterRestHouseScientistText:
	text_asm
	call SafariZoneCenterRestHouseMoveDeleter
	jp TextScriptEnd

SafariZoneCenterRestHouseMoveRelearner:
	call SaveScreenTilesToBuffer2
	ld hl, wTextPredefFlag
	set BIT_RESTORE_MAP_AFTER_TEXT, [hl]
	ld hl, .IntroText
	call PrintText
	call WaitForTextScrollButtonPress
	call SafariZoneCenterRestHouseChoosePartyMon
	jp c, .done
	callfar BuildPartyMonRelearnMoveList
	ld a, [wWhichPokemon]
	ld [wPartyAndBillsPCSavedMenuItem], a
	ld a, [wItemList]
	and a
	jr z, .noMoves
	ld hl, .WhichMoveText
	call PrintText
	ld hl, wItemList
	ld a, l
	ld [wListPointer], a
	ld a, h
	ld [wListPointer + 1], a
	xor a
	ld [wListScrollOffset], a
	ld [wCurrentMenuItem], a
	ld [wPrintItemPrices], a
	ld [wMenuItemToSwap], a
	ld a, MOVESLISTMENU
	ld [wListMenuID], a
	call DisplayListMenuID
	push af
	ld a, [wPartyAndBillsPCSavedMenuItem]
	ld [wWhichPokemon], a
	pop af
	jr c, .done
	ld a, [wCurItem]
	ld [wMoveNum], a
	predef LearnMove
	jr .done
.noMoves
	ld hl, .NoMovesText
	call PrintText
.done
	ret

.IntroText:
	text_far _SafariZoneCenterRestHouseRelearnerIntroText
	text_end
.WhichMoveText:
	text_far _SafariZoneCenterRestHouseRelearnerWhichMoveText
	text_end
.NoMovesText:
	text_far _SafariZoneCenterRestHouseRelearnerNoMovesText
	text_end

SafariZoneCenterRestHouseMoveDeleter:
	call SaveScreenTilesToBuffer2
	ld hl, wTextPredefFlag
	set BIT_RESTORE_MAP_AFTER_TEXT, [hl]
	ld hl, .IntroText
	call PrintText
	call WaitForTextScrollButtonPress
	call SafariZoneCenterRestHouseChoosePartyMon
	jp c, .done
	ld a, [wWhichPokemon]
	ld [wPartyAndBillsPCSavedMenuItem], a
	callfar BuildPartyMonHMList
	ld a, [wItemList]
	and a
	jp z, .noHMMoves
	ld hl, .WhichMoveText
	call PrintText
	ld hl, wItemList
	ld a, l
	ld [wListPointer], a
	ld a, h
	ld [wListPointer + 1], a
	xor a
	ld [wListScrollOffset], a
	ld [wCurrentMenuItem], a
	ld [wPrintItemPrices], a
	ld [wMenuItemToSwap], a
	ld a, MOVESLISTMENU
	ld [wListMenuID], a
	call DisplayListMenuID
	push af
	ld a, [wPartyAndBillsPCSavedMenuItem]
	ld [wWhichPokemon], a
	pop af
	jp c, .done
	ld a, [wCurItem]
	ld d, a ; chosen HM move
	ld hl, wPartyMon1Moves
	ld a, [wWhichPokemon]
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	ld b, NUM_MOVES
	ld c, 0
.findSelectedHM
	ld a, [hli]
	cp d
	jr z, .foundSelectedHM
	inc c
	dec b
	jr nz, .findSelectedHM
	jp .done ; the selected move should still be present in the party
.foundSelectedHM
	ld a, c
	ld [wPlayerMoveListIndex], a
	ld hl, wPartyMon1Moves
	ld a, [wWhichPokemon]
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	ld b, NUM_MOVES
	ld c, 0
.countKnownMoves
	ld a, [hli]
	and a
	jr z, .knownMovesCounted
	inc c
	dec b
	jr nz, .countKnownMoves
.knownMovesCounted
	ld a, c
	cp 2
	jr c, .lastMove
	ld a, d
	ld [wCurItem], a
	ld [wNamedObjectIndex], a
	call GetMoveName
	call CopyToStringBuffer
	ld hl, .ConfirmText
	call PrintText
	call YesNoChoice
	ld a, [wCurrentMenuItem]
	and a
	jp nz, .done
	ld hl, wPartyMon1Moves
	ld a, [wWhichPokemon]
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	ld a, [wPlayerMoveListIndex]
	ld c, a
	ld b, 0
	add hl, bc
	ld de, MON_PP - MON_MOVES
	push hl
	add hl, de
	ld d, h
	ld e, l
	pop hl
	ld a, NUM_MOVES - 1
	sub c ; number of move/PP slots after the selected one
	ld b, a
	jr z, .clearLastMove
.shiftMoves
	inc hl
	ld a, [hl]
	dec hl
	ld [hli], a
	inc de
	ld a, [de]
	dec de
	ld [de], a
	inc de
	dec b
	jr nz, .shiftMoves
.clearLastMove
	xor a
	ld [hl], a
	ld [de], a
	ld hl, .ForgotText
	call PrintText
	jr .done
.lastMove
	ld hl, .LastMoveText
	call PrintText
	jr .done
.noHMMoves
	ld hl, .NoHMMovesText
	call PrintText
.done
	ret

.IntroText:
	text_far _SafariZoneCenterRestHouseDeleterIntroText
	text_end
.WhichMoveText:
	text_far _SafariZoneCenterRestHouseDeleterWhichMoveText
	text_end
.NoHMMovesText:
	text_far _SafariZoneCenterRestHouseDeleterNoHMMovesText
	text_end
.ConfirmText:
	text_far _SafariZoneCenterRestHouseDeleterConfirmText
	text_end
.ForgotText:
	text_far _SafariZoneCenterRestHouseDeleterForgotText
	text_end
.LastMoveText:
	text_far _SafariZoneCenterRestHouseDeleterLastMoveText
	text_end

SafariZoneCenterRestHouseChoosePartyMon:
	ld hl, .WhichPokemonText
	call PrintText
	call WaitForTextScrollButtonPress
	xor a
	ld [wPartyMenuTypeOrMessageID], a
	ld [wUpdateSpritesEnabled], a
	ld [wMenuItemToSwap], a
	call DisplayPartyMenu
	ret
.WhichPokemonText:
	text_far _SafariZoneCenterRestHouseWhichPokemonText
	text_end
