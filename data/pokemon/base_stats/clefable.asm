	db DEX_CLEFABLE ; pokedex id

	db  95,  70,  73,  60,  85
	;   hp  atk  def  spd  spc

	db FAIRY, FAIRY ; type
	db 25 ; catch rate
	db 129 ; base exp

	INCBIN "gfx/pokemon/front/clefable.pic", 0, 1 ; sprite dimensions
	dw ClefablePicFront, ClefablePicBack

	db SING, DOUBLESLAP, MINIMIZE, METRONOME ; level 1 learnset
	db GROWTH_FAST ; growth rate

	; tm/hm learnset
	tmhm TOXIC, BODY_SLAM, DOUBLE_EDGE, ICE_BEAM, HYPER_BEAM,  \
	     SUBMISSION, SOLARBEAM, PSYCHIC_M, TELEPORT, MIMIC,  \
	     DOUBLE_TEAM, REFLECT, BIDE, METRONOME, FIRE_BLAST,  \
	     SKULL_BASH, REST, THUNDER_WAVE, PSYWAVE, TRI_ATTACK,  \
	     SUBSTITUTE, STRENGTH, FLASH
	; end

	db 0 ; padding
