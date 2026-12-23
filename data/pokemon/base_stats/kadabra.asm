	db DEX_KADABRA ; pokedex id

	db  40,  35,  30, 105, 120
	;   hp  atk  def  spd  spc

	db PSYCHIC_TYPE, PSYCHIC_TYPE ; type
	db 100 ; catch rate
	db 145 ; base exp

	INCBIN "gfx/pokemon/front/kadabra.pic", 0, 1 ; sprite dimensions
	dw KadabraPicFront, KadabraPicBack

	db TELEPORT, KINESIS, NO_MOVE, NO_MOVE ; level 1 learnset
	db GROWTH_MEDIUM_SLOW ; growth rate

	; tm/hm learnset
	tmhm TOXIC, BODY_SLAM, DOUBLE_EDGE, SUBMISSION, PSYCHIC_M,  \
	     TELEPORT, MIMIC, DOUBLE_TEAM, REFLECT, BIDE,  \
	     METRONOME, SKULL_BASH, REST, THUNDER_WAVE, PSYWAVE,  \
	     TRI_ATTACK, SUBSTITUTE, FLASH
	; end

	db 0 ; padding
