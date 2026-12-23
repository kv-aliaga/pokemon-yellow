; Physical TM and HM item identities remain unchanged.
TechnicalMachines:
	table_width 1
FOR n, 1, NUM_TMS + 1
	db TM{02d:n}_MOVE
ENDR
FOR n, 1, NUM_HMS + 1
	db HM{02d:n}_MOVE
ENDR
	assert_table_length NUM_TM_HM

ExpandedTMMoves::
	db CRUSH_CLAW, AIR_CUTTER, BRICK_BREAK, ROCK_TOMB
	db BULLDOZE, AQUA_TAIL, SCALD, ICY_WIND, IRON_HEAD
	db SHADOW_CLAW, X_SCISSOR, FACADE, DRAGON_PULSE
	db DISCHARGE, HEAT_WAVE, ROCK_BLAST, EARTH_POWER
ExpandedTMMovesEnd::
	assert ExpandedTMMovesEnd - ExpandedTMMoves == 17
	db -1
