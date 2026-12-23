SECTION "Sprite Buffers", SRAM

sSpriteBuffer0:: ds SPRITEBUFFERSIZE
sSpriteBuffer1:: ds SPRITEBUFFERSIZE
sSpriteBuffer2:: ds SPRITEBUFFERSIZE

	ds $100

sHallOfFame:: ds HOF_TEAM * HOF_TEAM_CAPACITY


sBagWorking:: ds BAG_ITEM_CAPACITY * 2 + 2
sOriginalTMWorking:: ds NUM_TMS
sTMCaseList:: ds 1 + (NUM_TMS + EXPANDED_TM_COUNT) * 2 + 1
; Temporary indices into the working Bag, rebuilt when a tab changes.
sBagViewCount:: db
sBagViewIndices:: ds BAG_ITEM_CAPACITY

ASSERT sOriginalTMWorking - sBagWorking == BAG_ITEM_CAPACITY * 2 + 2
ASSERT @ - sSpriteBuffer0 <= $2000
ASSERT BANK(sBagWorking) == 0

SECTION "Save Data", SRAM

; Snapshot occupies the old reserved prefix. Keep the original save offsets.
sReleasedSnapshotHeader:: ds RELEASED_SNAPSHOT_HEADER_SIZE
sReleasedSnapshotRecords:: ds RELEASED_RECORD_BYTES
	ds $598 - RELEASED_SNAPSHOT_HEADER_SIZE - RELEASED_RECORD_BYTES

sGameData::
sPlayerName::  ds NAME_LENGTH
sMainData::    ds wMainDataEnd - wMainDataStart
sSpriteData::  ds wSpriteDataEnd - wSpriteDataStart
sPartyData::   ds wPartyDataEnd - wPartyDataStart
sCurBoxData::  ds wBoxDataEnd - wBoxDataStart
sTileAnimations:: db
sGameDataEnd::
sMainDataCheckSum:: db

sReleasedWorkingRecords:: ds RELEASED_RECORD_BYTES
sReleasedWorkingOriginals:: ds RELEASED_RECORD_COUNT
sReleasedSnapshotOriginals:: ds RELEASED_RECORD_COUNT

; Saved copy of the Bag, committed only when the game is saved.
sBagSaveHeader:: ds 4 ; signature, version, checksum
; Keep the version 1 layout so existing saves retain their TM extension.
sBagSavedLegacy:: ds 100 * 2 + 2
sExpandedTMHeader:: ds 3 ; signature, version, checksum
sExpandedTMCounts:: ds EXPANDED_TM_COUNT
sBagSaved:: ds BAG_ITEM_CAPACITY * 2 + 2 ; version 2 bag
sOriginalTMHeader:: ds 3
sOriginalTMSaved:: ds NUM_TMS
sStarterIdentitySave:: ds 6 ; signature, version, location, index, box, checksum
ASSERT BANK(sBagSaved) == 1


ASSERT sGameData - sReleasedSnapshotHeader == $598
ASSERT @ - sReleasedSnapshotHeader <= $2000


; The PC boxes will not fit into one SRAM bank,
; so they use multiple SECTIONs
DEF box_n = 0
MACRO boxes
	REPT \1
		DEF box_n += 1
	sBox{d:box_n}:: ds wBoxDataEnd - wBoxDataStart
	ENDR
ENDM

SECTION "Saved Boxes 1", SRAM

; sBox1 - sBox6
	boxes 6
sBank2AllBoxesChecksum:: db
sBank2IndividualBoxChecksums:: ds 6

SECTION "Saved Boxes 2", SRAM

; sBox7 - sBox12
	boxes 6
sBank3AllBoxesChecksum:: db
sBank3IndividualBoxChecksums:: ds 6

; All 12 boxes fit within 2 SRAM banks
	ASSERT box_n == NUM_BOXES, \
		"boxes: Expected {d:NUM_BOXES} total boxes, got {d:box_n}"

ENDSECTION
