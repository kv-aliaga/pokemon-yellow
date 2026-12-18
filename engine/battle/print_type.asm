; [wCurSpecies] = pokemon ID
; hl = dest addr
PrintMonType:
	call GetPredefRegisters
	push hl
	call GetMonHeader
	pop hl
	push hl
	ld a, [wMonHType1]
	call PrintType
	ld a, [wMonHType1]
	ld b, a
	ld a, [wMonHType2]
	cp b
	pop hl
	jr z, EraseType2Text
	ld bc, SCREEN_WIDTH * 2
	add hl, bc

; a = type
; hl = dest addr
PrintType:
	push hl
	jr PrintType_

; erase "TYPE2/" if the mon only has 1 type
EraseType2Text:
	ld a, ' '
	ld bc, SCREEN_WIDTH - 1
	add hl, bc
	ld bc, CHARLEN("TYPE2/")
	jp FillMemory

PrintMoveType:
	call GetPredefRegisters
	push hl
	ld a, [wPlayerMoveType]
; fall through

PrintType_:
	call GetTypeName
	pop hl
	jp PlaceString

; a = type, returns de = address of its name
GetTypeName:
	add a
	ld hl, TypeNames
	ld e, a
	ld d, $0
	add hl, de
	ld a, [hli]
	ld e, a
	ld d, [hl]
	ret

; Print the current species' types on the Pokédex's row 10.
PrintDexTypes:
	hlcoord 1, 10
	jr PrintDexTypesAtHL

; The printer's description page has its border on row 13.
PrintDexTypesForPrinter:
	hlcoord 1, 12
PrintDexTypesAtHL:
	push hl
	ld a, [wCurPartySpecies]
	ld [wCurSpecies], a
	call GetMonHeader
	ld a, [wMonHType1]
	call GetTypeNameLength
	ld c, b
	ld a, [wMonHType2]
	ld hl, wMonHType1
	cp [hl]
	jr z, .prefix
	call GetTypeNameLength
	ld a, b
	add c
	cp 16 ; two names, a slash and the prefix must fit in 18 tiles
	jr nc, .withoutPrefix
.prefix
	pop hl
	ld de, .typePrefix
	call PlaceString
	ld h, b
	ld l, c
	jr .firstType
.withoutPrefix
	pop hl
.firstType
	ld a, [wMonHType1]
	call PrintType
	ld a, [wMonHType1]
	ld d, a
	ld a, [wMonHType2]
	cp d
	ret z
	ld h, b
	ld l, c
	ld [hl], '/'
	inc hl
	jp PrintType
.typePrefix
	db "T:@"

GetTypeNameLength:
	call GetTypeName
	ld b, 0
.loop
	ld a, [de]
	cp '@'
	ret z
	inc de
	inc b
	jr .loop

INCLUDE "data/types/names.asm"
