	db DEX_RHYDON ; pokedex id

	db 105, 130, 120,  40,  45
	;   hp  atk  def  spd  spc

	db GROUND, ROCK ; type
	db 60 ; catch rate
	db 204 ; base exp

	INCBIN "gfx/pokemon/front/rhydon.pic", 0, 1 ; sprite dimensions
	dw RhydonPicFront, RhydonPicBack

	db HORN_ATTACK, STOMP, TAIL_WHIP, FURY_ATTACK ; level 1 learnset
	db GROWTH_SLOW ; growth rate

	; tm/hm learnset
	tmhm TOXIC, BODY_SLAM, DOUBLE_EDGE, ICE_BEAM, HYPER_BEAM,  \
	     SUBMISSION, EARTHQUAKE, MIMIC, DOUBLE_TEAM, BIDE,  \
	     FIRE_BLAST, SKULL_BASH, REST, ROCK_SLIDE, SUBSTITUTE,  \
	     SURF, STRENGTH, ROCK_TOMB, BULLDOZE, ROCK_BLAST,  \
	     EARTH_POWER
	; end

	db 0 ; padding
