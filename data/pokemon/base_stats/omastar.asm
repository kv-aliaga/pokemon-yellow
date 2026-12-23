	db DEX_OMASTAR ; pokedex id

	db  70,  60, 125,  55, 115
	;   hp  atk  def  spd  spc

	db ROCK, WATER ; type
	db 45 ; catch rate
	db 199 ; base exp

	INCBIN "gfx/pokemon/front/omastar.pic", 0, 1 ; sprite dimensions
	dw OmastarPicFront, OmastarPicBack

	db WATER_GUN, WITHDRAW, HORN_ATTACK, NO_MOVE ; level 1 learnset
	db GROWTH_MEDIUM_FAST ; growth rate

	; tm/hm learnset
	tmhm TOXIC, BODY_SLAM, DOUBLE_EDGE, ICE_BEAM, HYPER_BEAM,  \
	     SUBMISSION, MIMIC, DOUBLE_TEAM, REFLECT, BIDE,  \
	     SKULL_BASH, REST, SUBSTITUTE, SURF, ROCK_TOMB,  \
	     AQUA_TAIL, SCALD, ROCK_BLAST
	; end

	db 0 ; padding
