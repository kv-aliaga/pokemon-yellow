	object_const_def
	const_export SAFARIZONECENTERRESTHOUSE_GIRL
	const_export SAFARIZONECENTERRESTHOUSE_SCIENTIST
	const_export SAFARIZONECENTERRESTHOUSE_KAVHSAO

SafariZoneCenterRestHouse_Object:
	db $a ; border block

	def_warp_events
	warp_event  2,  7, SAFARI_ZONE_CENTER, 9
	warp_event  3,  7, SAFARI_ZONE_CENTER, 9

	def_bg_events

	def_object_events
	object_event  3,  2, SPRITE_GIRL, STAY, DOWN, TEXT_SAFARIZONECENTERRESTHOUSE_GIRL
	object_event  1,  4, SPRITE_SCIENTIST, WALK, UP_DOWN, TEXT_SAFARIZONECENTERRESTHOUSE_SCIENTIST
	; Kavhsao is disabled here until his in-game location is chosen.
	; object_event  5,  3, SPRITE_KAVHSAO, STAY, DOWN, TEXT_SAFARIZONECENTERRESTHOUSE_KAVHSAO, OPP_KAVHSAO, 1

	def_warps_to SAFARI_ZONE_CENTER_REST_HOUSE
