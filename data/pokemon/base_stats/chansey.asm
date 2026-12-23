	db DEX_CHANSEY ; pokedex id

	db 250,   5,   5,  50, 105
	;   hp  atk  def  spd  spc

	db NORMAL, NORMAL ; type
	db 30 ; catch rate
	db 255 ; base exp

	INCBIN "gfx/pokemon/front/chansey.pic", 0, 1 ; sprite dimensions
	dw ChanseyPicFront, ChanseyPicBack

	db POUND, TAIL_WHIP, NO_MOVE, NO_MOVE ; level 1 learnset
	db GROWTH_FAST ; growth rate

	; tm/hm learnset
	tmhm TOXIC, BODY_SLAM, DOUBLE_EDGE, ICE_BEAM, HYPER_BEAM,  \
	     SUBMISSION, SOLARBEAM, PSYCHIC_M, TELEPORT, MIMIC,  \
	     DOUBLE_TEAM, REFLECT, BIDE, METRONOME, EGG_BOMB,  \
	     FIRE_BLAST, SKULL_BASH, SOFTBOILED, REST, THUNDER_WAVE,  \
	     PSYWAVE, TRI_ATTACK, SUBSTITUTE, STRENGTH, FLASH,  \
	     CRUSH_CLAW, FACADE
	; end

	db 0 ; padding
