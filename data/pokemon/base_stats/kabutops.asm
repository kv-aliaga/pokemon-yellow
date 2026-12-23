	db DEX_KABUTOPS ; pokedex id

	db  60, 115, 105,  80,  70
	;   hp  atk  def  spd  spc

	db ROCK, WATER ; type
	db 45 ; catch rate
	db 201 ; base exp

	INCBIN "gfx/pokemon/front/kabutops.pic", 0, 1 ; sprite dimensions
	dw KabutopsPicFront, KabutopsPicBack

	db SCRATCH, HARDEN, ABSORB, NO_MOVE ; level 1 learnset
	db GROWTH_MEDIUM_FAST ; growth rate

	; tm/hm learnset
	tmhm SWORDS_DANCE, TOXIC, BODY_SLAM, DOUBLE_EDGE, ICE_BEAM,  \
	     HYPER_BEAM, SUBMISSION, MIMIC, DOUBLE_TEAM, REFLECT,  \
	     BIDE, SKULL_BASH, REST, SUBSTITUTE, CUT,  \
	     SURF, ROCK_TOMB, AQUA_TAIL, SCALD, ROCK_BLAST
	; end

	db 0 ; padding
