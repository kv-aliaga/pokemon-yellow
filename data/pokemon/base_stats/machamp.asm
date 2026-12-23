	db DEX_MACHAMP ; pokedex id

	db  90, 130,  80,  55,  65
	;   hp  atk  def  spd  spc

	db FIGHTING, FIGHTING ; type
	db 45 ; catch rate
	db 193 ; base exp

	INCBIN "gfx/pokemon/front/machamp.pic", 0, 1 ; sprite dimensions
	dw MachampPicFront, MachampPicBack

	db KARATE_CHOP, LOW_KICK, LEER, NO_MOVE ; level 1 learnset
	db GROWTH_MEDIUM_SLOW ; growth rate

	; tm/hm learnset
	tmhm TOXIC, BODY_SLAM, DOUBLE_EDGE, HYPER_BEAM, SUBMISSION,  \
	     EARTHQUAKE, MIMIC, DOUBLE_TEAM, BIDE, METRONOME,  \
	     FIRE_BLAST, SKULL_BASH, REST, ROCK_SLIDE, SUBSTITUTE,  \
	     STRENGTH, BRICK_BREAK
	; end

	db 0 ; padding
