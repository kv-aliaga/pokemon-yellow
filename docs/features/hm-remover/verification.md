# Sara HM remover — verification record

## Source and static checks

- Card 33 was read from Trello on 2026-12-16. The paid option must remove only a selected HM and debit exactly ¥1000 after a successful removal. The existing move learning restriction against replacing HMs was not changed.
- Yellow checkout revision: `1fba01354fdbc7a87f99ed73014988ef7116ebfb`, plus the local changes in this task.
- `SafariZoneCenterRestHouseGirlText` now calls the service. The scientist, warps, and disabled Kavhsao object and battle script were left in place.
- The rendered `SafariZoneCenterRestHouse` map puts Sara at event cell (3,2) and her front interaction cell at (3,3). The tile chain uses `maps/SafariZoneCenterRestHouse.blk`, `gfx/blocksets/gate.bst`, and the GATE tileset. The route from the (3,7) warp can go through (3,6), (4,6), (4,5), (4,4), (4,3), and (3,3); those cells use the floor tile quartet `11,01,01,11`, whose `01` tile is in `Gate_Coll`. This is source evidence, not an in-game movement test.
- The filtered list stores the original slot number for each HM. The selected party index and slot are checked again before writing. The shift copies whole PP bytes, including PP Up bits, and clears the final move and PP slots. The comparison uses BCD `00 10 00`; the single subtraction follows both validation and the shift without a menu between them.
- `AnyMoveToSelect` in `engine/battle/core.asm` selects Struggle when all battle PP are zero. The last-move case has not been tested in battle.
- `git diff --check` passed. Text strings used by `PlaceString` end in a literal `@`.

## Builds

The root `pokeyellow.sav` was the selected stable save. It is a valid 32 KiB save in Safari Zone Center Rest House with six Pokémon. Its SHA-256 before and after the builds is `41c43632274d3cef94efd47507b637c49040d19c284d5b1198f901372f3009ae`.

| Target | Assembly | Link | rgbfix | Log |
| --- | --- | --- | --- | --- |
| `make yellow` | Passed | Passed | Passed | `pokeyellow-hm-remover-build.log` |
| `make yellow_debug` | Passed | Passed | Passed | `pokeyellow-hm-remover-debug-build.log` |

The ROMs and matching `.sym` and `.map` files are in the repository root.

## Prepared save copies

Four copies of the root save are in the repository root. Their names end in `0999`, `1000`, `1500`, and `3000`, for the starting Poké Dollar balance. Each copy has a recomputed main-save checksum. The original `pokeyellow.sav` was not edited.

The copies share this party setup:

| Party slot | Move IDs in original slot order | PP bytes | Purpose |
| --- | --- | --- | --- |
| 1 | CUT, FLY, SURF, STRENGTH | `45 0a 8f 0c` | Four HMs; reduced PP and PP Ups; Cancel on fifth menu row |
| 2 | existing regular move, CUT, THUNDERBOLT, FLASH | `04 45 08 83` | Interleaved regular moves; middle and last slot removal |
| 3 | original four regular moves | original | No HM message |
| 4 | SURF, empty, empty, empty | `01 00 00 00` | Remove last move, then inspect Struggle in battle |

The remaining two party members are unchanged.

## Gameplay checks pending

No Emulicious session or `/computer-use` skill was available in this environment, so none of these are observed gameplay results. SameBoy testing is left to the human.

For each fixture, copy the ROM and a **copy** of the chosen save into a separate test folder, naming them `pokeyellow.gbc` and `pokeyellow.sav`. Open that ROM in SameBoy. The player starts in the central Safari rest house near Sara; stand at (3,3), face up, and press A.

1. Check that the ¥1000 offer and Yes/No choice are visible. Choose No, then repeat and press B. Confirm unchanged moves and money and normal movement afterward.
2. Choose Yes, then press B on the party menu. Reopen Sara. Choose party slot 3 and confirm a visible no-HM message and return to the party list.
3. Choose slot 1. Confirm four HM names in slot order and Cancel in row five. Press B, then choose Cancel with A. Confirm both return to the party list without changing moves or money.
4. With `0999`, choose each test HM. Confirm a visible insufficient-money message and unchanged moves, PP, and balance.
5. With `1000`, remove a first, middle, or last HM on separate fresh fixture copies. Confirm only that move and its full PP byte disappear, later slots shift together, the final slots clear, and the balance becomes zero. A second attempt should fail without another mutation.
6. With `1500`, confirm one success leaves ¥500. With `3000`, remove two HMs in the same conversation; confirm the balance becomes ¥1000, one debit per removal.
7. On a fresh fixture, select slot 4's sole SURF, then start a battle with that Pokémon and confirm the engine presents Struggle. Check that leaving Sara's conversation restores the house scene, sprites, palette, movement, and a new conversation.

Build success and source inspection do not mark any of these gameplay checks as passed.
