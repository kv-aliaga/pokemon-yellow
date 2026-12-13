; function that performs initialization for DisplayTextID
DisplayTextIDInit::
	xor a
	ld [wListMenuID], a
	ld a, [wAutoTextBoxDrawingControl]
	bit BIT_NO_AUTO_TEXT_BOX, a
	jr nz, .skipDrawingTextBoxBorder
	ldh a, [hTextID]
	cp TEXT_BICYCLE_TOGGLE
	jr z, .skipDrawingTextBoxBorder ; bicycle transition redraws the map before its message
	ldh a, [hTextID]
	and a
	jr nz, .notStartMenu
; if text ID is 0 (i.e. the start menu)
; Note that the start menu text border is also drawn in the function directly
; below this, so this seems unnecessary.
	CheckEvent EVENT_GOT_POKEDEX
; start menu with pokedex
	hlcoord 10, 0
	lb bc, 14, 8
	jr nz, .drawTextBoxBorder
; start menu without pokedex
	hlcoord 10, 0
	lb bc, 12, 8
	jr .drawTextBoxBorder
; if text ID is not 0 (i.e. not the start menu) then do a standard dialogue text box
.notStartMenu
	hlcoord 0, 12
	lb bc, 4, 18
.drawTextBoxBorder
	call TextBoxBorder
.skipDrawingTextBoxBorder
	ld hl, wFontLoaded
	set BIT_FONT_LOADED, [hl]
	ld hl, wMiscFlags
	bit BIT_NO_SPRITE_UPDATES, [hl]
	res BIT_NO_SPRITE_UPDATES, [hl]
	jr nz, .skipMovingSprites
	call UpdateSprites
.skipMovingSprites
; loop to copy [x#SPRITESTATEDATA1_FACINGDIRECTION] to
; [x#SPRITESTATEDATA2_ORIGFACINGDIRECTION] for each non-player sprite
; this is done because when you talk to an NPC, they turn to look your way
; the original direction they were facing must be restored after the dialogue is over
	ld hl, wSprite01StateData1FacingDirection
	ld c, NUM_SPRITESTATEDATA_STRUCTS - 1
	ld de, SPRITESTATEDATA1_LENGTH
.spriteFacingDirectionCopyLoop
	ld a, [hl] ; x#SPRITESTATEDATA1_FACINGDIRECTION
	inc h
	ld [hl], a ; [x#SPRITESTATEDATA2_ORIGFACINGDIRECTION]
	dec h
	add hl, de
	dec c
	jr nz, .spriteFacingDirectionCopyLoop
; loop to force all the sprites in the middle of animation to stand still
; (so that they don't like they're frozen mid-step during the dialogue)
	ld hl, wSpritePlayerStateData1ImageIndex
	ld de, SPRITESTATEDATA1_LENGTH
	ASSERT NUM_SPRITESTATEDATA_STRUCTS == SPRITESTATEDATA1_LENGTH
	ld c, e
.spriteStandStillLoop
	ld a, [hl]
	cp $ff ; is the sprite visible?
	jr z, .nextSprite
; if it is visible
	and $fc
	ld [hl], a
.nextSprite
	add hl, de
	dec c
	jr nz, .spriteStandStillLoop
	ld b, HIGH(vBGMap1)
	call CopyScreenTileBufferToVRAM ; transfer background in WRAM to VRAM
	xor a
	ldh [hWY], a ; put the window on the screen
	call LoadFontTilePatterns
	ld a, $01
	ldh [hAutoBGTransferEnabled], a ; enable continuous WRAM to VRAM transfer each V-blank
	ret

PrepareTextDisplayClose::
	ld hl, wTextPredefFlag
	bit BIT_RESTORE_MAP_AFTER_TEXT, [hl]
	jr z, .ordinaryText
; Do not expose the room while its sprite graphics and OAM are incomplete.
; Everything between DisableLCD and EnableLCD must support LCD-off copying.
	call DisableLCD
	ld a, $90
	ldh [hWY], a
	ldh [rWY], a
	jp LoadGBPal
.ordinaryText
	ld a, $90
	ldh [hWY], a
	call DelayFrame
	jp LoadGBPal

; Keep the close-time restoration in ROMX: ROM0 is nearly full in debug builds.
RestoreOverworldAfterText::
	ld hl, wTextPredefFlag
	bit BIT_RESTORE_MAP_AFTER_TEXT, [hl]
	jr nz, .restoreSavedScreen
	call InitMapSprites
	ld hl, wFontLoaded
	res BIT_FONT_LOADED, [hl]
	ld a, [wStatusFlags6]
	bit BIT_FLY_WARP, a
	call z, LoadPlayerSpriteGraphics
	jp LoadCurrentMapView

.restoreSavedScreen
	res BIT_RESTORE_MAP_AFTER_TEXT, [hl]
	ld hl, wFontLoaded
	res BIT_FONT_LOADED, [hl]
; Restore the room palette before the saved map can become visible.
	call RunDefaultPaletteCommand
; This is the final exit, so do not reload the font over walking sprite tiles.
; These graphics copies use the immediate path while the LCD is off.
	call InitMapSprites
	call LoadPlayerSpriteGraphics
	call LoadTextBoxTilePatterns
	call LoadScreenTilesFromBuffer2
	call CopyRestoredMapToVRAM
	ld a, 1
	ld [wUpdateSpritesEnabled], a
	call UpdateSprites
; VBlank normally builds shadow OAM after DMA, leaving a one-frame lag.
; Populate and transfer it now so the first visible room frame has sprites.
	farcall PrepareOAMData
	call hDMARoutine
	jp EnableLCD

; With the LCD off, copy all 20 visible tiles per row to the displayed BG map.
; The normal three-frame auto-transfer cannot run until after EnableLCD.
CopyRestoredMapToVRAM:
	hlcoord 0, 0
	ld de, vBGMap1
	ld b, SCREEN_HEIGHT
.row
	ld c, SCREEN_WIDTH
.tile
	ld a, [hli]
	ld [de], a
	inc de
	dec c
	jr nz, .tile
	ld a, e
	add TILEMAP_WIDTH - SCREEN_WIDTH
	ld e, a
	jr nc, .nextRow
	inc d
.nextRow
	dec b
	jr nz, .row
	ret
