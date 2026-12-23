; The add_hm and add_tm macros in constants/item_constants.asm simultaneously
; define constants for the item IDs and for the corresponding move values.

TechnicalMachines:
	table_width 1

FOR n, 1, NUM_TMS + 1
	IF n == 1 || n == 2 || n == 5 || n == 7 || n == 9 || n == 11 || n == 12 || n == 14 || n == 16 || n == 18 || n == 19 || n == 20 || n == 23 || n == 24 || n == 25 || n == 27 || n == 28
		; New moves use existing TM item slots.
		IF 0
		ELIF n == 1
			db CRUSH_CLAW
		ELIF n == 2
			db AIR_CUTTER
		ELIF n == 5
			db BRICK_BREAK
		ELIF n == 7
			db ROCK_TOMB
		ELIF n == 9
			db BULLDOZE
		ELIF n == 11
			db AQUA_TAIL
		ELIF n == 12
			db SCALD
		ELIF n == 14
			db ICY_WIND
		ELIF n == 16
			db IRON_HEAD
		ELIF n == 18
			db SHADOW_CLAW
		ELIF n == 19
			db X_SCISSOR
		ELIF n == 20
			db FACADE
		ELIF n == 23
			db DRAGON_PULSE
		ELIF n == 24
			db DISCHARGE
		ELIF n == 25
			db HEAT_WAVE
		ELIF n == 27
			db ROCK_BLAST
		ELIF n == 28
			db EARTH_POWER
		ENDC
	ELSE
		db TM{02d:n}_MOVE
	ENDC
ENDR
	assert_table_length NUM_TMS

FOR n, 1, NUM_HMS + 1
	db HM{02d:n}_MOVE
ENDR
	assert_table_length NUM_TM_HM

	db -1 ; end
