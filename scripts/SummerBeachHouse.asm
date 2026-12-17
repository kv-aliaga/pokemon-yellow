SummerBeachHouse_Script:
	call EnableAutoTextBoxDrawing
	ret

SummerBeachHouse_TextPointers:
	def_text_pointers
	dw_const SummerBeachHouseSurfinDudeText, TEXT_SUMMERBEACHHOUSE_SURFINDUDE
	dw_const SummerBeachHousePikachuText,    TEXT_SUMMERBEACHHOUSE_PIKACHU
	dw_const SummerBeachHouseSurfTutorText,  TEXT_SUMMERBEACHHOUSE_SURF_TUTOR
	dw_const SummerBeachHousePoster2Text,    TEXT_SUMMERBEACHHOUSE_POSTER2
	dw_const SummerBeachHousePoster3Text,    TEXT_SUMMERBEACHHOUSE_POSTER3
	dw_const SummerBeachHousePrinterText,    TEXT_SUMMERBEACHHOUSE_PRINTER
	dw_const SummerBeachHousePoster1Text,    TEXT_SUMMERBEACHHOUSE_POSTER1

SummerBeachHouseSurfTutorText:
	text_asm
	xor a
	ld [wWhichPokemon], a
.findStarter
	ld a, [wWhichPokemon]
	ld b, a
	ld a, [wPartyCount]
	cp b
	jp z, .noStarter
	callfar IsThisPartyMonStarterPikachu
	jr c, .foundStarter
	ld hl, wWhichPokemon
	inc [hl]
	jr .findStarter
.foundStarter
	ld a, SURF
	ld [wMoveNum], a
	callfar IsMoveKnownByPartyMon
	jp c, .alreadyKnows
	ld a, [wWhichPokemon]
	push af
	ld hl, .OfferText
	call PrintText
	call YesNoChoice
	ld a, [wCurrentMenuItem]
	and a
	pop bc
	jr nz, .cancelled
	ld a, b
	ld [wWhichPokemon], a
	ld a, SURF
	ld [wMoveNum], a
	ld [wNamedObjectIndex], a
	call GetMoveName
	call CopyToStringBuffer
	ld a, [wWhichPokemon]
	ld hl, wPartyMon1Moves
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	ld b, NUM_MOVES
.findEmpty
	ld a, [hli]
	and a
	jr z, .learn
	dec b
	jr nz, .findEmpty

	; The relearner's replacement menu uses buffer 1 as its base screen.
	call SaveScreenTilesToBuffer1
	ld a, [wWhichPokemon]
	ld [wRelearnerPartyIndex], a
	xor a
	ld [wUpdateSpritesEnabled], a
	call ClearSprites
	farcall ChooseRelearnerForgetSlot
	push af
	call ClearSprites
	call LoadScreenTilesFromBuffer1
	call LoadGBPal
	ld a, 1
	ld [wUpdateSpritesEnabled], a
	pop af
	jr c, .cancelled
	farcall LearnMoveAtSlot
	jp TextScriptEnd
.learn
	predef LearnMove
	jp TextScriptEnd

.noStarter
	xor a
	ld [wWhichPokemon], a
	ld hl, .NoStarterText
	jr .printAndEnd
.alreadyKnows
	ld hl, .AlreadyKnowsText
	jr .printAndEnd
.cancelled
	ld hl, .ComeBackText
.printAndEnd
	call PrintText
	jp TextScriptEnd

.OfferText
	text_far _SummerBeachHouseSurfTutorOfferText
	text_end
.NoStarterText
	text_far _SummerBeachHouseSurfTutorNoStarterText
	text_end
.AlreadyKnowsText
	text_far _SummerBeachHouseSurfTutorAlreadyKnowsText
	text_end
.ComeBackText
	text_far _SummerBeachHouseSurfTutorComeBackText
	text_end

SummerBeachHouseSurfinDudeText:
	text_asm
	ld a, [wPikachuSpawnStateFlags]
	vc_patch Bypass_need_Pikachu_with_Surf_for_minigame
IF DEF (_YELLOW_VC)
	bit BIT_PIKACHU_SPAWN_STARTER, a
ELSE
	bit BIT_PIKACHU_SPAWN_SURFING, a
ENDC
	vc_patch_end
	jr nz, .next
	ld hl, .SurfinDudeText4
	call PrintText
	jr .done
.next
	ld hl, wPikachuMapScriptFlags
	bit BIT_PIKACHU_MAP_PAUSE_IGT, [hl]
	set BIT_PIKACHU_MAP_PAUSE_IGT, [hl]
	jr nz, .next2
	ld hl, .SurfinDudeText1
	jr .next3
.next2
	ld hl, .SurfinDudeText3
.next3
	call PrintText
	call YesNoChoice
	ld a, [wCurrentMenuItem]
	and a
	jr nz, .refused
	ld a, 1
	ld [wDoNotWaitForButtonPressAfterDisplayingText], a
	farcall SurfingPikachuMinigame
	ld hl, wPikachuMapScriptFlags
	set BIT_PIKACHU_MAP_SURF_SELECT, [hl]
	jr .done
.refused
	ld hl, .SurfinDudeText2
	call PrintText
.done
	jp TextScriptEnd

.SurfinDudeText1
	text_far _SummerBeachHouseSurfinDudeText1
	text_end
.SurfinDudeText2
	text_far _SummerBeachHouseSurfinDudeText2
	text_end
.SurfinDudeText3
	text_far _SummerBeachHouseSurfinDudeText3
	text_end
.SurfinDudeText4
	text_far _SummerBeachHouseSurfinDudeText4
	text_end

SummerBeachHousePikachuText:
	text_asm
	ld hl, .SummerBeachHousePikachuText
	call PrintText
	ld a, PIKACHU
	call PlayCry
	call WaitForSoundToFinish
	jp TextScriptEnd

.SummerBeachHousePikachuText
	text_far _SummerBeachHousePikachuText
	text_end

SummerBeachHousePoster1Text:
	text_asm
	ld hl, .SummerBeachHousePoster1Text2
	ld a, [wPikachuSpawnStateFlags]
	bit BIT_PIKACHU_SPAWN_SURFING, a
	jr z, .next
	ld hl, .SummerBeachHousePoster1Text1
.next
	call PrintText
	jp TextScriptEnd

.SummerBeachHousePoster1Text1
	text_far _SummerBeachHousePoster1Text1
	text_end
.SummerBeachHousePoster1Text2
	text_far _SummerBeachHousePoster1Text2
	text_end

SummerBeachHousePoster2Text:
	text_asm
	ld hl, .SummerBeachHousePoster2Text2
	ld a, [wPikachuSpawnStateFlags]
	bit BIT_PIKACHU_SPAWN_SURFING, a
	jr z, .next
	ld hl, .SummerBeachHousePoster2Text1
.next
	call PrintText
	jp TextScriptEnd

.SummerBeachHousePoster2Text1
	text_far _SummerBeachHousePoster2Text1
	text_end
.SummerBeachHousePoster2Text2
	text_far _SummerBeachHousePoster2Text2
	text_end

SummerBeachHousePoster3Text:
	text_asm
	ld hl, .SummerBeachHousePoster3Text2
	ld a, [wPikachuSpawnStateFlags]
	bit BIT_PIKACHU_SPAWN_SURFING, a
	jr z, .next
	ld hl, .SummerBeachHousePoster3Text1
.next
	call PrintText
	jp TextScriptEnd

.SummerBeachHousePoster3Text1
	text_far _SummerBeachHousePoster3Text1
	text_end
.SummerBeachHousePoster3Text2
	text_far _SummerBeachHousePoster3Text2
	text_end

SummerBeachHousePrinterText:
	text_asm
	ld a, 1
	ld [wDoNotWaitForButtonPressAfterDisplayingText], a
	ld a, [wPikachuSpawnStateFlags]
	vc_patch Bypass_need_Pikachu_with_Surf_for_high_score
IF DEF(_YELLOW_VC)
	bit BIT_PIKACHU_SPAWN_STARTER, a
ELSE
	bit BIT_PIKACHU_SPAWN_SURFING, a
ENDC
	vc_patch_end
	jr z, .cannotPrint

	ld hl, wPikachuMapScriptFlags
	bit BIT_PIKACHU_MAP_SURF_SELECT, [hl]
	jr z, .next2
	ld a, 0
	ld [wDoNotWaitForButtonPressAfterDisplayingText], a
.next2
	ld hl, .SummerBeachHousePrinterText2
	call PrintText
	ld a, [wPikachuMapScriptFlags]
	bit BIT_PIKACHU_MAP_SURF_SELECT, a
	jr z, .done

	ld a, 1
	ld [wDoNotWaitForButtonPressAfterDisplayingText], a
	ld hl, .SummerBeachHousePrinterText3
	call PrintText
	call YesNoChoice
	ld a, [wCurrentMenuItem]
	and a
	jp z, SummerBeachHousePrintHighScoreScript
	call SaveScreenTilesToBuffer2
	ld hl, wStatusFlags5
	set BIT_NO_TEXT_DELAY, [hl]
	xor a
	ld [wUpdateSpritesEnabled], a
	callfar Printer_PrepareSurfingMinigameHighScoreTileMap
	call WaitForTextScrollButtonPress
	ld hl, wStatusFlags5
	res BIT_NO_TEXT_DELAY, [hl]
	call GBPalWhiteOutWithDelay3
	call ReloadTilesetTilePatterns
	call RestoreScreenTilesAndReloadTilePatterns
	call LoadScreenTilesFromBuffer2
	call Delay3
	call GBPalNormal
	ld a, 1
	ld [wUpdateSpritesEnabled], a
	jr .done
.cannotPrint
	ld hl, .SummerBeachHousePrinterText1
	call PrintText
.done
	jp TextScriptEnd

.SummerBeachHousePrinterText1
	text_far _SummerBeachHousePrinterText1
	text_waitbutton
	text_end

.SummerBeachHousePrinterText2
	text_far _SummerBeachHousePrinterText2
	text_waitbutton
	text_end

.SummerBeachHousePrinterText3
	text_far _SummerBeachHousePrinterText3
	text_end

.SummerBeachHousePrinterText4
	text_far _SummerBeachHousePrinterText4
	text_end
