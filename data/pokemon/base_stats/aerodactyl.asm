	db DEX_AERODACTYL ; pokedex id

	db  80, 105,  65, 130,  60
	;   hp  atk  def  spd  spc

	db ROCK, FLYING ; type
	db 45 ; catch rate
	db 202 ; base exp

	INCBIN "gfx/pokemon/front/aerodactyl.pic", 0, 1 ; sprite dimensions
	dw AerodactylPicFront, AerodactylPicBack

	db WING_ATTACK, AGILITY, NO_MOVE, NO_MOVE ; level 1 learnset
	db GROWTH_SLOW ; growth rate

	; tm/hm learnset
	tmhm WHIRLWIND, TOXIC, DOUBLE_EDGE, HYPER_BEAM, MIMIC,  \
	     DOUBLE_TEAM, REFLECT, BIDE, FIRE_BLAST, SWIFT,  \
	     SKY_ATTACK, REST, SUBSTITUTE, FLY, CRUSH_CLAW,  \
	     AIR_CUTTER, ROCK_TOMB, FACADE, ROCK_BLAST
	; end

	db 0 ; padding
