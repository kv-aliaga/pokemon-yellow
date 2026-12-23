; Preserve the ball selection and capture state across the normal EXP flow.
AwardCaptureExperience::
	ld a, [wPartyGainExpFlags]
	and a
	ret z
	ld a, [wWhichPokemon]
	push af
	ld a, [wCurItem]
	push af
	ld a, [wCurEnemyLevel]
	push af
	callfar AwardBattleExperience
	pop af
	ld [wCurEnemyLevel], a
	pop af
	ld [wCurItem], a
	pop af
	ld [wWhichPokemon], a
	ld a, [wCapturedMonSpecies]
	ld [wCurPartySpecies], a
	ret
