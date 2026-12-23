; Return the sprite ROM bank in b for [wCurPartySpecies].
GetMonSpriteBank::
	ld a, [wCurPartySpecies]
	ld b, a
	cp GHOST_MAROWAK
	ld a, BANK(GhostMarowakPic)
	jr z, .gotBank
	ld a, b
	cp ARMORED_MEWTWO
	ld a, BANK(ArmoredMewtwoPic)
	jr z, .gotBank
	ld a, b
	cp MISSINGNO
	ld a, BANK(MissingNoPicFront)
	jr z, .gotBank
	ld a, b
	cp HO_OH
	ld a, BANK(HoOhPicFront)
	jr z, .gotBank
	ld a, b
	cp FOSSIL_KABUTOPS
	ld a, BANK(FossilKabutopsPic)
	jr z, .gotBank
	ld a, b
	cp TANGELA + 1
	ld a, BANK("Pics 1")
	jr c, .gotBank
	ld a, b
	cp MOLTRES + 1
	ld a, BANK("Pics 2")
	jr c, .gotBank
	ld a, b
	cp BEEDRILL + 2
	ld a, BANK("Pics 3")
	jr c, .gotBank
	ld a, b
	cp STARMIE + 1
	ld a, BANK("Pics 4")
	jr c, .gotBank
	ld a, BANK("Pics 5")
.gotBank
	ld b, a
	ret
