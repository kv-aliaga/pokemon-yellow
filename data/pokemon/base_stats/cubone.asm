	db DEX_CUBONE ; pokedex id

	db  50,  50,  95,  35,  40
	;   hp  atk  def  spd  spc

	db GROUND, GROUND ; type
	db 190 ; catch rate
	db 87 ; base exp

	INCBIN "gfx/pokemon/front/cubone.pic", 0, 1 ; sprite dimensions
	dw CubonePicFront, CubonePicBack

	db GROWL, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset
	db GROWTH_MEDIUM_FAST ; growth rate

	; tm/hm learnset
	tmhm TOXIC, BODY_SLAM, DOUBLE_EDGE, ICE_BEAM, SUBMISSION,  \
	     EARTHQUAKE, MIMIC, DOUBLE_TEAM, BIDE, FIRE_BLAST,  \
	     SKULL_BASH, REST, SUBSTITUTE, STRENGTH, BULLDOZE,  \
	     EARTH_POWER
	; end

	db 0 ; padding
