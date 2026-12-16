	db DEX_HO_OH ; local index 152, National Pokédex 250

	db 106, 130, 90, 90, 255
	;   hp   atk  def spd spc
	; Yellow combines special offense and defense. Cap Crystal's 110 + 154 at 255.

	db FIRE, FLYING ; type
	db 3 ; catch rate
	db 220 ; base exp

	INCBIN "gfx/pokemon/front/hooh.pic", 0, 1 ; sprite dimensions
	dw HoOhPicFront, HoOhPicBack

	db PECK, GROWL, NO_MOVE, NO_MOVE ; level 1 learnset
	db GROWTH_SLOW ; growth rate

	; tm/hm learnset
	tmhm RAZOR_WIND,   WHIRLWIND,    TOXIC,        TAKE_DOWN,    DOUBLE_EDGE,  \
	     HYPER_BEAM,   RAGE,         MIMIC,        DOUBLE_TEAM, REFLECT,      \
	     BIDE,         FIRE_BLAST,   SWIFT,        SKY_ATTACK,  REST,         \
	     SUBSTITUTE,   FLY,          EARTHQUAKE
	; end

	db 0 ; padding
