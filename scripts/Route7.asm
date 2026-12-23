Route7_Script:
	call EnableAutoTextBoxDrawing
	ret

Route7_TextPointers:
	def_text_pointers
	dw_const Route7MoveTutorText, TEXT_ROUTE7_MOVE_TUTOR
	dw_const Route7UndergroundPathSignText, TEXT_ROUTE7_UNDERGROUND_PATH_SIGN

Route7UndergroundPathSignText:
	text_far _Route7UndergroundPathSignText
	text_end

Route7MoveTutorText:
	text_asm
	ld a, CRUNCH
	ld [wRelearnerTutorMove], a
	farcall MoveTutor
	jp TextScriptEnd
