	db DEX_NIDOKING ; pokedex id

	db  81,  92,  77,  85,  75
	;   hp  atk  def  spd  spc

	db POISON, GROUND ; type
	db 45 ; catch rate
	db 195 ; base exp

	INCBIN "gfx/pokemon/front/nidoking.pic", 0, 1 ; sprite dimensions
	dw NidokingPicFront, NidokingPicBack

	db TACKLE, HORN_ATTACK, POISON_STING, THRASH ; level 1 learnset
	db GROWTH_MEDIUM_SLOW ; growth rate

	; tm/hm learnset
	tmhm TOXIC, BODY_SLAM, DOUBLE_EDGE, ICE_BEAM, HYPER_BEAM,  \
	     SUBMISSION, EARTHQUAKE, MIMIC, DOUBLE_TEAM, REFLECT,  \
	     BIDE, FIRE_BLAST, SKULL_BASH, REST, ROCK_SLIDE,  \
	     SUBSTITUTE, SURF, STRENGTH, BULLDOZE, EARTH_POWER
	; end

	db 0 ; padding
