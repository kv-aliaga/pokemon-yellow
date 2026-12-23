PewterSpeechHouse_Script:
	jp EnableAutoTextBoxDrawing

PewterSpeechHouse_TextPointers:
	def_text_pointers
	dw_const PewterSpeechHouseGamblerText,   TEXT_PEWTERSPEECHHOUSE_GAMBLER
	dw_const PewterSpeechHouseYoungsterText, TEXT_PEWTERSPEECHHOUSE_YOUNGSTER
	dw_const PewterSpeechHouseMoveTutorText, TEXT_PEWTERSPEECHHOUSE_MOVE_TUTOR

PewterSpeechHouseGamblerText:
	text_far _PewterSpeechHouseGamblerText
	text_end

PewterSpeechHouseYoungsterText:
	text_far _PewterSpeechHouseYoungsterText
	text_end

PewterSpeechHouseMoveTutorText:
	text_asm
	ld a, QUICK_ATTACK
	ld [wRelearnerTutorMove], a
	farcall MoveTutor
	jp TextScriptEnd
