	db DEX_SLOWBRO ; pokedex id

	db  95,  75, 110,  30,  80
	;   hp  atk  def  spd  spc

	db WATER, PSYCHIC_TYPE ; type
	db 75 ; catch rate
	db 164 ; base exp

	INCBIN "gfx/pokemon/front/slowbro.pic", 0, 1 ; sprite dimensions
	dw SlowbroPicFront, SlowbroPicBack

	db CONFUSION, DISABLE, HEADBUTT, NO_MOVE ; level 1 learnset
	db GROWTH_MEDIUM_FAST ; growth rate

	; tm/hm learnset
	tmhm TOXIC, BODY_SLAM, DOUBLE_EDGE, ICE_BEAM, HYPER_BEAM,  \
	     SUBMISSION, EARTHQUAKE, PSYCHIC_M, TELEPORT, MIMIC,  \
	     DOUBLE_TEAM, REFLECT, BIDE, FIRE_BLAST, SWIFT,  \
	     SKULL_BASH, REST, THUNDER_WAVE, PSYWAVE, TRI_ATTACK,  \
	     SUBSTITUTE, SURF, STRENGTH, FLASH, AQUA_TAIL,  \
	     SCALD
	; end

	db 0 ; padding
