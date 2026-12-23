IndigoPlateau_Script:
	call EnableAutoTextBoxDrawing
	ld hl, IndigoPlateauTrainerHeader
	ld de, IndigoPlateauScriptPointers
	ld a, [wCurMapScript]
	call ExecuteCurMapScriptInTable
	ret

IndigoPlateauScriptPointers:
	dw IndigoPlateauDefaultScript
	dw IndigoPlateauDefaultScript
	dw IndigoPlateauKavhsaoEndBattle

IndigoPlateauDefaultScript:
	ret

IndigoPlateauKavhsaoEndBattle:
	call EndTrainerBattle
	ld a, [wIsInBattle]
	cp LOST_BATTLE
	ret z
	ld a, TEXT_INDIGOPLATEAU_KAVHSAO_REWARD
	ldh [hTextID], a
	call DisplayTextID
	xor a
	ld [wCurMapScript], a
	ret

IndigoPlateau_TextPointers:
	def_text_pointers
	dw_const IndigoPlateauKavhsaoText, TEXT_INDIGOPLATEAU_KAVHSAO
	dw_const IndigoPlateauKavhsaoRewardText, TEXT_INDIGOPLATEAU_KAVHSAO_REWARD

IndigoPlateauTrainerHeader:
	def_trainers 2
	trainer EVENT_BEAT_KAVHSAO, 0, IndigoPlateauKavhsaoIntro, IndigoPlateauKavhsaoDefeat, IndigoPlateauKavhsaoDefeat
	db -1

IndigoPlateauKavhsaoText:
	text_asm
	CheckEvent EVENT_BEAT_KAVHSAO
	jr nz, .won
	CheckEvent EVENT_KAVHSAO_AVAILABLE
	jr z, .waiting
	ld hl, IndigoPlateauTrainerHeader
	call TalkToTrainer
	jp TextScriptEnd
.won
	call IndigoPlateauGiveStone
	jp TextScriptEnd
.waiting
	ld hl, .WaitingText
	call PrintText
	jp TextScriptEnd
.WaitingText:
	text "Kavhsao: Come back"
	line "after you have"
	cont "proven yourself.@"
	text_end

IndigoPlateauKavhsaoRewardText:
	text_asm
	call IndigoPlateauGiveStone
	jp TextScriptEnd

IndigoPlateauGiveStone:
	CheckEvent EVENT_RECEIVED_SPECIAL_STONE
	jr nz, .after
	ld hl, .Explanation
	call PrintText
	lb bc, SPECIAL_STONE, 1
	call GiveItem
	jr nc, .full
	SetEvent EVENT_RECEIVED_SPECIAL_STONE
	ld hl, .Received
	jp PrintText
.full
	ld hl, .BagFull
	jp PrintText
.after
	ld hl, .After
	jp PrintText
.Explanation:
	text "I found this rare"
	line "stone on my trip."

	para "It reacts to"
	line "Pikachu."
	cont "It may help your"
	cont "partner evolve.@"
	text_waitbutton
	text_end
.Received:
	text "You received the"
	line "SPECIAL STONE!@"
	sound_get_item_1
	text_end
.BagFull:
	text "Your bag is full."

	para "Come back for the"
	line "stone later.@"
	text_end
.After:
	text "Take good care"
	line "of your partner!@"
	text_end

IndigoPlateauKavhsaoIntro:
	text "Kavhsao: Let us"
	line "test our strength.@"
	text_end

IndigoPlateauKavhsaoDefeat:
	text "You surpassed me!@"
	text_end
