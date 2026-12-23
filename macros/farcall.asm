; Far calls to another bank

; There is no difference between `farcall` and `callfar`, except the arbitrary
; order in which they set `b` and `hl` before calling `FarCall`.
; We use the more natural name "farcall" for the more common order.
; The same goes for `farjp` and `jpfar`.

MACRO farcall
	ld b, BANK(\1)
	ld hl, \1
	call Bankswitch
ENDM

MACRO callfar
	ld hl, \1
	ld b, BANK(\1)
	call Bankswitch
ENDM

MACRO farjp
	ld b, BANK(\1)
	ld hl, \1
	jp Bankswitch
ENDM

MACRO jpfar
	ld hl, \1
	ld b, BANK(\1)
	jp Bankswitch
ENDM

MACRO homecall
	ldh a, [hLoadedROMBank]
	push af
	ld a, BANK(\1)
	call BankswitchCommon
	call \1
	pop af
	call BankswitchCommon
ENDM

MACRO homejp
	ldh a, [hLoadedROMBank]
	push af
	ld a, BANK(\1)
	call BankswitchCommon
	call \1
	pop af
	jp BankswitchCommon
ENDM

MACRO homecall_sf ; homecall but save flags by popping into bc instead of af
	ldh a, [hLoadedROMBank]
	push af
	ld a, BANK(\1)
	call BankswitchCommon
	call \1
	pop bc
	ld a, b
	call BankswitchCommon
ENDM

MACRO homejp_sf ; homejp but save flags by popping into bc instead of af
	ldh a, [hLoadedROMBank]
	push af
	ld a, BANK(\1)
	call BankswitchCommon
	call \1
	pop bc
	ld a, b
	jp BankswitchCommon
ENDM

MACRO callfar_ModifyPikachuHappiness
	ld hl, ModifyPikachuHappiness
	ld d, \1
	ld b, BANK(ModifyPikachuHappiness)
	call Bankswitch
ENDM

MACRO farcall_ModifyPikachuHappiness
	ld hl, ModifyPikachuHappiness
	ld b, BANK(ModifyPikachuHappiness)
	ld d, \1
	call Bankswitch
ENDM

; Read a byte from the list addressed by HL. The Bag uses a virtual WRAM
; address so shared list menus can retain their existing index arithmetic.
MACRO read_list_byte
	ld a, [wListPointer]
	cp LOW(wNumBagItems)
	jr nz, .checkCase\@
	ld a, [wListPointer + 1]
	cp HIGH(wNumBagItems)
	jr z, .banked\@
.checkCase\@
	ld a, [wListPointer]
	cp LOW(sTMCaseList)
	jr nz, .ordinary\@
	ld a, [wListPointer + 1]
	cp HIGH(sTMCaseList)
	jr nz, .ordinary\@
.banked\@
	push bc
	push de
	push hl
	ld d, h
	ld e, l
	callfar BagReadListByteFar
	ld a, e
	pop hl
	pop de
	pop bc
	jr .done\@
.ordinary\@
	ld a, [hl]
.done\@
ENDM

MACRO read_list_byte_de
	push hl
	ld h, d
	ld l, e
	read_list_byte
	pop hl
ENDM
