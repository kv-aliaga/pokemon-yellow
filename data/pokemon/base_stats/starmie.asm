	db DEX_STARMIE ; pokedex id

	db  60,  75,  85, 115, 100
	;   hp  atk  def  spd  spc

	db WATER, PSYCHIC_TYPE ; type
	db 60 ; catch rate
	db 207 ; base exp

	INCBIN "gfx/pokemon/front/starmie.pic", 0, 1 ; sprite dimensions
	dw StarmiePicFront, StarmiePicBack

	db TACKLE, WATER_GUN, HARDEN, NO_MOVE ; level 1 learnset
	db GROWTH_SLOW ; growth rate

	; tm/hm learnset
	tmhm TOXIC, DOUBLE_EDGE, ICE_BEAM, HYPER_BEAM, PSYCHIC_M,  \
	     TELEPORT, MIMIC, DOUBLE_TEAM, REFLECT, BIDE,  \
	     SWIFT, SKULL_BASH, REST, THUNDER_WAVE, PSYWAVE,  \
	     TRI_ATTACK, SUBSTITUTE, SURF, FLASH, AQUA_TAIL,  \
	     SCALD
	; end

	db 0 ; padding
