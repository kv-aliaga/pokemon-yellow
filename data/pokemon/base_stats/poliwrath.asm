	db DEX_POLIWRATH ; pokedex id

	db  90,  85,  95,  70,  70
	;   hp  atk  def  spd  spc

	db WATER, FIGHTING ; type
	db 45 ; catch rate
	db 185 ; base exp

	INCBIN "gfx/pokemon/front/poliwrath.pic", 0, 1 ; sprite dimensions
	dw PoliwrathPicFront, PoliwrathPicBack

	db HYPNOSIS, WATER_GUN, DOUBLESLAP, BODY_SLAM ; level 1 learnset
	db GROWTH_MEDIUM_SLOW ; growth rate

	; tm/hm learnset
	tmhm TOXIC, BODY_SLAM, DOUBLE_EDGE, ICE_BEAM, HYPER_BEAM,  \
	     SUBMISSION, EARTHQUAKE, PSYCHIC_M, MIMIC, DOUBLE_TEAM,  \
	     BIDE, METRONOME, SKULL_BASH, REST, PSYWAVE,  \
	     SUBSTITUTE, SURF, STRENGTH, BRICK_BREAK, AQUA_TAIL,  \
	     SCALD
	; end

	db 0 ; padding
