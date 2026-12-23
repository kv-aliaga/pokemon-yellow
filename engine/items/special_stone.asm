ConfirmSpecialStone::
	ldpikacry e, PikachuCry2
	callfar PlayPikachuSoundClip
	ld a, [wWhichPokemon]
	ld hl, wPartyMonNicks
	call GetPartyMonName
	ld hl, .Prompt
	call PrintText
	call YesNoChoice
	ld a, [wCurrentMenuItem]
	and a
	ret nz
	scf
	ret

.Prompt:
	text "@"
	text_ram wNameBuffer
	text " feels"
	line "ready to evolve!"
	para "Use the SPECIAL"
	line "STONE?@"
	text_end
