	db DEX_LICKITUNG ; pokedex id

	db  90,  55,  75,  30,  60
	;   hp  atk  def  spd  spc

	db NORMAL, NORMAL ; type
	db 45 ; catch rate
	db 127 ; base exp

	INCBIN "gfx/pokemon/front/lickitung.pic", 0, 1 ; sprite dimensions
	dw LickitungPicFront, LickitungPicBack

	db WRAP, SUPERSONIC, NO_MOVE, NO_MOVE ; level 1 learnset
	db GROWTH_MEDIUM_FAST ; growth rate

	; tm/hm learnset
	tmhm SWORDS_DANCE, TOXIC, BODY_SLAM, DOUBLE_EDGE, ICE_BEAM,  \
	     HYPER_BEAM, SUBMISSION, EARTHQUAKE, MIMIC, DOUBLE_TEAM,  \
	     BIDE, FIRE_BLAST, SKULL_BASH, REST, SUBSTITUTE,  \
	     CUT, SURF, STRENGTH, CRUSH_CLAW, FACADE
	; end

	db 0 ; padding
