	db DEX_SLOWPOKE ; pokedex id

	db  90,  65,  65,  15,  40
	;   hp  atk  def  spd  spc

	db WATER, PSYCHIC_TYPE ; type
	db 190 ; catch rate
	db 99 ; base exp

	INCBIN "gfx/pokemon/front/slowpoke.pic", 0, 1 ; sprite dimensions
	dw SlowpokePicFront, SlowpokePicBack

	db CONFUSION, NO_MOVE, NO_MOVE, NO_MOVE ; level 1 learnset
	db GROWTH_MEDIUM_FAST ; growth rate

	; tm/hm learnset
	tmhm TOXIC, BODY_SLAM, DOUBLE_EDGE, ICE_BEAM, EARTHQUAKE,  \
	     PSYCHIC_M, TELEPORT, MIMIC, DOUBLE_TEAM, REFLECT,  \
	     BIDE, FIRE_BLAST, SWIFT, SKULL_BASH, REST,  \
	     THUNDER_WAVE, PSYWAVE, TRI_ATTACK, SUBSTITUTE, SURF,  \
	     STRENGTH, FLASH, AQUA_TAIL, SCALD
	; end

	db 0 ; padding
