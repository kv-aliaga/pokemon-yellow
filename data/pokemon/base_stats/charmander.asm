	db DEX_CHARMANDER ; pokedex id

	db  39,  52,  43,  65,  50
	;   hp  atk  def  spd  spc

	db FIRE, FIRE ; type
	db 45 ; catch rate
	db 65 ; base exp

	INCBIN "gfx/pokemon/front/charmander.pic", 0, 1 ; sprite dimensions
	dw CharmanderPicFront, CharmanderPicBack

	db SCRATCH, GROWL, NO_MOVE, NO_MOVE ; level 1 learnset
	db GROWTH_MEDIUM_SLOW ; growth rate

	; tm/hm learnset
	tmhm SWORDS_DANCE, TOXIC, BODY_SLAM, DOUBLE_EDGE, SUBMISSION,  \
	     MIMIC, DOUBLE_TEAM, REFLECT, BIDE, FIRE_BLAST,  \
	     SWIFT, SKULL_BASH, REST, SUBSTITUTE, CUT,  \
	     STRENGTH, HEAT_WAVE
	; end

	db 0 ; padding
