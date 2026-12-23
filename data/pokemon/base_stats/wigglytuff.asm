	db DEX_WIGGLYTUFF ; pokedex id

	db 140,  70,  45,  45,  50
	;   hp  atk  def  spd  spc

	db NORMAL, FAIRY ; type
	db 50 ; catch rate
	db 109 ; base exp

	INCBIN "gfx/pokemon/front/wigglytuff.pic", 0, 1 ; sprite dimensions
	dw WigglytuffPicFront, WigglytuffPicBack

	db SING, DISABLE, DEFENSE_CURL, DOUBLESLAP ; level 1 learnset
	db GROWTH_FAST ; growth rate

	; tm/hm learnset
	tmhm TOXIC, BODY_SLAM, DOUBLE_EDGE, ICE_BEAM, HYPER_BEAM,  \
	     SUBMISSION, SOLARBEAM, PSYCHIC_M, TELEPORT, MIMIC,  \
	     DOUBLE_TEAM, REFLECT, BIDE, FIRE_BLAST, SKULL_BASH,  \
	     REST, THUNDER_WAVE, PSYWAVE, TRI_ATTACK, SUBSTITUTE,  \
	     STRENGTH, FLASH, CRUSH_CLAW, FACADE
	; end

	db 0 ; padding
