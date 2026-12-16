SafariZoneCenterRestHouse_Script:
	call EnableAutoTextBoxDrawing
	ld hl, SafariZoneCenterRestHouse_ScriptPointers
	ld a, [wCurMapScript]
	jp CallFunctionInTable

SafariZoneCenterRestHouse_ScriptPointers:
	def_script_pointers
	dw_const SafariZoneCenterRestHouseNoopScript, SCRIPT_SAFARIZONECENTERRESTHOUSE_DEFAULT
	dw_const SafariZoneCenterRestHouseNoopScript, SCRIPT_SAFARIZONECENTERRESTHOUSE_START_BATTLE
	dw_const SafariZoneCenterRestHouseEndBattleScript, SCRIPT_SAFARIZONECENTERRESTHOUSE_END_BATTLE

SafariZoneCenterRestHouseNoopScript:
	ret

SafariZoneCenterRestHouseEndBattleScript:
	call EndTrainerBattle
	ld a, [wIsInBattle]
	cp LOST_BATTLE
	ret z
	ld a, TEXT_SAFARIZONECENTERRESTHOUSE_KAVHSAO_VICTORY
	ldh [hTextID], a
	call DisplayTextID
	xor a
	ld [wCurMapScript], a
	ret

SafariZoneCenterRestHouse_TextPointers:
	def_text_pointers
	dw_const SafariZoneCenterRestHouseGirlText,      TEXT_SAFARIZONECENTERRESTHOUSE_GIRL
	dw_const SafariZoneCenterRestHouseScientistText, TEXT_SAFARIZONECENTERRESTHOUSE_SCIENTIST
	dw_const SafariZoneCenterRestHouseKavhsaoText,   TEXT_SAFARIZONECENTERRESTHOUSE_KAVHSAO
	dw_const SafariZoneCenterRestHouseKavhsaoVictoryText, TEXT_SAFARIZONECENTERRESTHOUSE_KAVHSAO_VICTORY

SafariZoneCenterRestHouseGirlText:
	text_far _SafariZoneCenterRestHouseGirlText
	text_end

SafariZoneCenterRestHouseScientistText:
	text_far _SafariZoneCenterRestHouseScientistText
	text_end

SafariZoneCenterRestHouseKavhsaoText:
	text_asm
	; Temporary POC trigger. Remove this call to disable the battle later.
	ResetEvent EVENT_BEAT_KAVHSAO_POC
	ld hl, SafariZoneCenterRestHouseKavhsaoTrainerHeader
	call TalkToTrainer
	jp TextScriptEnd

SafariZoneCenterRestHouseKavhsaoIntroText:
	text_far _SafariZoneCenterRestHouseKavhsaoText
	text_end

SafariZoneCenterRestHouseKavhsaoTrainerHeader:
	def_trainers 2
	trainer EVENT_BEAT_KAVHSAO_POC, 0, SafariZoneCenterRestHouseKavhsaoIntroText, SafariZoneCenterRestHouseKavhsaoDefeatText, SafariZoneCenterRestHouseKavhsaoDefeatText
	db -1

SafariZoneCenterRestHouseKavhsaoDefeatText:
	text "You surpassed my"
	line "strongest team!@"
	text_end

SafariZoneCenterRestHouseKavhsaoVictoryText:
	text "Impressive!"
	line "Battle me again."
	prompt
	text_end
