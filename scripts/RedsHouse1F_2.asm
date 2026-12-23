RedsHouse1FPrintMomText::
	ld a, [wStatusFlags4]
	bit BIT_GOT_STARTER, a
	jp z, .wakeUp

	CheckEvent EVENT_STARTER_EVOLVED_RAICHU
	jr z, .checkKavhsao
	CheckEvent EVENT_MOM_STARTER_EVOLUTION_ACK
	jp z, .starterEvolution
.checkKavhsao
	CheckEvent EVENT_BEAT_KAVHSAO
	jr z, .otherMilestones
	CheckEvent EVENT_MOM_KAVHSAO_ACK
	jp z, .kavhsao
.otherMilestones
	; Highest completed milestone wins, even when badges are earned out of order.
	call RedsHouse1FMomCheckDexComplete
	jp nc, .dex
	ld hl, wPokedexOwned + (DEX_MEWTWO - 1) / 8
	bit (DEX_MEWTWO - 1) % 8, [hl]
	jp nz, .mewtwo
	ld a, [wElite4Flags]
	bit BIT_UNUSED_BEAT_ELITE_4, a
	jp nz, .champion
	; TODO: set this flag when the future Viridian escape scene finishes.
	CheckEvent EVENT_MOM_MEWTWO_ESCAPED
	jp nz, .escape
	ld a, [wObtainedBadges]
	bit BIT_EARTHBADGE, a
	jp nz, .earth
	bit BIT_VOLCANOBADGE, a
	jp nz, .volcano
	CheckEvent EVENT_MOM_MANSION_RUINS
	jp nz, .ruins
	CheckEvent EVENT_BEAT_SILPH_CO_GIOVANNI
	jp nz, .silph
	; TODO: set this flag after Sabrina neutralizes Silph Sync.
	CheckEvent EVENT_MOM_SABRINA_SYNC
	jp nz, .sabrina
	ld a, [wObtainedBadges]
	bit BIT_MARSHBADGE, a
	jp nz, .marsh
	bit BIT_SOULBADGE, a
	jp nz, .soul
	CheckEvent EVENT_BEAT_ROCKET_HIDEOUT_GIOVANNI
	jp nz, .celadon
	ld a, [wObtainedBadges]
	bit BIT_RAINBOWBADGE, a
	jp nz, .rainbow
	bit BIT_THUNDERBADGE, a
	jp nz, .thunder
	; TODO: set this flag after the future S.S. Anne Giovanni scene.
	CheckEvent EVENT_MOM_SS_ANNE_GIOVANNI
	jp nz, .ship
	ld a, [wObtainedBadges]
	bit BIT_CASCADEBADGE, a
	jp nz, .cascade
	; Town IDs use the same bit indexing as MarkTownVisitedAndLoadToggleableObjects.
	ld hl, wTownVisitedFlag + CERULEAN_CITY / 8
	bit CERULEAN_CITY % 8, [hl]
	jp nz, .cerulean
	ld a, [wObtainedBadges]
	bit BIT_BOULDERBADGE, a
	jp nz, .boulder
	ld hl, .starterText
	jp RedsHouse1FMomHealScriptWithText

.starterEvolution
	SetEvent EVENT_MOM_STARTER_EVOLUTION_ACK
	CheckEvent EVENT_BEAT_KAVHSAO
	jr z, .evolutionOnly
	CheckEvent EVENT_MOM_KAVHSAO_ACK
	jr nz, .evolutionOnly
	SetEvent EVENT_MOM_KAVHSAO_ACK
	ld hl, .combinedText
	jp RedsHouse1FMomHealScriptWithText
.evolutionOnly
	ld hl, .evolutionText
	jp RedsHouse1FMomHealScriptWithText
.kavhsao
	SetEvent EVENT_MOM_KAVHSAO_ACK
	ld hl, .kavhsaoText
	jp RedsHouse1FMomHealScriptWithText

.combinedText
	text "MOM: You beat"
	line "Kavhsao! Well done!"
	para "I'm so happy your"
	line "Pikachu could"
	cont "evolve!@"
	text_waitbutton
	text_end
.evolutionText
	text "MOM: I'm so happy"
	line "your Pikachu could"
	cont "evolve!@"
	text_waitbutton
	text_end
.kavhsaoText
	text "MOM: You beat"
	line "Kavhsao! Well done!@"
	text_waitbutton
	text_end
.wakeUp
	ld hl, .WakeUpText
	call PrintText
	ret

.boulder
	ld hl, .boulderText
	jp RedsHouse1FMomHealScriptWithText
.cascade
	ld hl, .cascadeText
	jp RedsHouse1FMomHealScriptWithText
.thunder
	ld hl, .thunderText
	jp RedsHouse1FMomHealScriptWithText
.rainbow
	ld hl, .rainbowText
	jp RedsHouse1FMomHealScriptWithText
.soul
	ld hl, .soulText
	jp RedsHouse1FMomHealScriptWithText
.marsh
	ld hl, .marshText
	jp RedsHouse1FMomHealScriptWithText
.volcano
	ld hl, .volcanoText
	jp RedsHouse1FMomHealScriptWithText
.earth
	ld hl, .earthText
	jp RedsHouse1FMomHealScriptWithText
.cerulean
	ld hl, .ceruleanText
	jp RedsHouse1FMomHealScriptWithText
.ship
	ld hl, .shipText
	jp RedsHouse1FMomHealScriptWithText
.celadon
	ld hl, .celadonText
	jp RedsHouse1FMomHealScriptWithText
.sabrina
	ld hl, .sabrinaText
	jp RedsHouse1FMomHealScriptWithText
.silph
	ld hl, .silphText
	jp RedsHouse1FMomHealScriptWithText
.ruins
	ld hl, .ruinsText
	jp RedsHouse1FMomHealScriptWithText
.escape
	ld hl, .escapeText
	jp RedsHouse1FMomHealScriptWithText
.champion
	ld hl, .championText
	jp RedsHouse1FMomHealScriptWithText
.mewtwo
	ld hl, .mewtwoText
	jp RedsHouse1FMomHealScriptWithText
.dex
	ld hl, .dexText
	jp RedsHouse1FMomHealScriptWithText

.WakeUpText:
	text_far _RedsHouse1FMomWakeUpText
	text_end

.starterText:
	text_far _RedsHouse1FMomStarterText
	text_end
.boulderText:
	text_far _RedsHouse1FMomBoulderText
	text_end
.cascadeText:
	text_far _RedsHouse1FMomCascadeText
	text_end
.thunderText:
	text_far _RedsHouse1FMomThunderText
	text_end
.rainbowText:
	text_far _RedsHouse1FMomRainbowText
	text_end
.soulText:
	text_far _RedsHouse1FMomSoulText
	text_end
.marshText:
	text_far _RedsHouse1FMomMarshText
	text_end
.volcanoText:
	text_far _RedsHouse1FMomVolcanoText
	text_end
.earthText:
	text_far _RedsHouse1FMomEarthText
	text_end
.ceruleanText:
	text_far _RedsHouse1FMomCeruleanText
	text_end
.shipText:
	text_far _RedsHouse1FMomShipText
	text_end
.celadonText:
	text_far _RedsHouse1FMomCeladonText
	text_end
.sabrinaText:
	text_far _RedsHouse1FMomSabrinaText
	text_end
.silphText:
	text_far _RedsHouse1FMomSilphText
	text_end
.ruinsText:
	text_far _RedsHouse1FMomRuinsText
	text_end
.escapeText:
	text_far _RedsHouse1FMomEscapeText
	text_end
.championText:
	text_far _RedsHouse1FMomChampionText
	text_end
.mewtwoText:
	text_far _RedsHouse1FMomMewtwoText
	text_end
.dexText:
	text_far _RedsHouse1FMomDexText
	text_end

; Carry set means at least one entry is missing.
RedsHouse1FMomCheckDexComplete:
	CheckEvent EVENT_CAUGHT_MISSINGNO
	jr z, .incomplete
	ld hl, wPokedexOwned
	ld b, (NUM_POKEMON / 8)
.loop
	ld a, [hli]
	cp $ff
	jr nz, .incomplete
	dec b
	jr nz, .loop
	ld a, [hl]
	and (1 << (NUM_POKEMON % 8)) - 1
	cp (1 << (NUM_POKEMON % 8)) - 1
	jr nz, .incomplete
	and a
	ret
.incomplete
	scf
	ret

RedsHouse1FMomHealScriptWithText:
	call PrintText
	ld hl, .healPrompt
	call PrintText
	call GBFadeOutToWhite
	call ReloadMapData
	predef HealParty
	ld a, MUSIC_PKMN_HEALED
	ld [wNewSoundID], a
	call PlaySound
.next
	ld a, [wChannelSoundIDs]
	cp MUSIC_PKMN_HEALED
	jr z, .next
	ld a, [wMapMusicSoundID]
	ld [wNewSoundID], a
	call PlaySound
	call GBFadeInFromWhite
	ld hl, RedsHouse1FMomLookingGreatText
	call PrintText
	ret
.healPrompt
	text "Let me heal your"
	line "#MON now!@"
	text_waitbutton
	text_end

RedsHouse1FMomYouShouldRestText:
	text_far _RedsHouse1FMomYouShouldRestText
	text_end
RedsHouse1FMomLookingGreatText:
	text_far _RedsHouse1FMomLookingGreatText
	text_end

RedsHouse1FPrintTVText::
	ld hl, .WrongSideText
	ld a, [wSpritePlayerStateData1FacingDirection]
	cp SPRITE_FACING_UP
	jp nz, .got_text
	ld hl, .StandByMeMovieText
.got_text
	call PrintText
	ret

.StandByMeMovieText:
	text_far _RedsHouse1FTVStandByMeMovieText
	text_end

.WrongSideText:
	text_far _RedsHouse1FTVWrongSideText
	text_end
