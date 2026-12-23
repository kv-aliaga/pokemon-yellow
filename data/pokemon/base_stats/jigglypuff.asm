	db DEX_JIGGLYPUFF ; pokedex id

	db 115,  45,  20,  20,  25
	;   hp  atk  def  spd  spc

	db NORMAL, FAIRY ; type
	db 170 ; catch rate
	db 76 ; base exp

	INCBIN "gfx/pokemon/front/jigglypuff.pic", 0, 1 ; sprite dimensions
	dw JigglypuffPicFront, JigglypuffPicBack

	db SING, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset
	db GROWTH_FAST ; growth rate

	; tm/hm learnset
	tmhm TOXIC, BODY_SLAM, DOUBLE_EDGE, ICE_BEAM, SUBMISSION,  \
	     SOLARBEAM, PSYCHIC_M, TELEPORT, MIMIC, DOUBLE_TEAM,  \
	     REFLECT, BIDE, FIRE_BLAST, SKULL_BASH, REST,  \
	     THUNDER_WAVE, PSYWAVE, TRI_ATTACK, SUBSTITUTE, STRENGTH,  \
	     FLASH, CRUSH_CLAW, FACADE
	; end

	db 0 ; padding
