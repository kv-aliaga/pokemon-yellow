# Move-service exit: candidate fix and verification

## Scope and baseline

Ticket: https://trello.com/c/w0uYT7Ty/53-bug-remove-color-flash-after-move-service-interaction
Spec: https://trello.com/c/IbUIXrEE/52-spec-move-reminder-and-hm-remover-in-safari-zone-rest-house

2026-11-24, local Pokémon Yellow checkout at
`1d5f188039834bafafbd1fccb1afa7014c1a30b9`, branch
`codex/name-rater-any-pokemon`, plus the user's existing uncommitted services.
Those existing changes and both saves were preserved. This is a candidate
source fix; visual acceptance remains pending.

The user's referenced capture, `Screencast_20261124_200307.webm`, was inspected.
At approximately 5.38–5.82 seconds the party screen gives way to a room with
red/yellow colors, then its normal pink/cyan palette. This is observation of
supplied video, not a fresh emulator reproduction or a test of this patch.
The capture does not establish the exact ROM hash, emulator settings or inputs.
The user additionally reports corrupted player sprites after HM removal.

## Code evidence and change

`CloseTextDisplay` selects the map bank, hides the window, restores the DMG
palette registers and original NPC facings, then restores the screen.
Both service exits (cancel and completion) use `BIT_RESTORE_MAP_AFTER_TEXT`.

The service restoration previously called
`RestoreScreenTilesAndReloadTilePatterns`, which reloads sprite graphics,
then the font, then the saved map, text-box tiles and default palette.
`LoadFontTilePatterns` overwrites VRAM used by walking sprites; merely clearing
`BIT_FONT_LOADED` does not restore those bytes. Loading the map before the
room palette also exposes the restored map during the palette transition.

The service path now applies the default palette before restoration, then
loads map sprites (including Pikachu), player graphics and text-box tiles
once before exposing the saved map. It does not reload the font or toggle
the LCD. Sprite updates are enabled and refreshed before the map transfer
wait completes.
The shared restoration helper, item routines, eligibility, dialogue and move
mutation code are unchanged. The ordinary close path retains its instruction
order. Its restoration block was relocated to bank 1 via `farcall` to free
ROM0 space needed by the debug build. The outer saved-bank stack entry and
final `UpdateSprites` remain in `CloseTextDisplay`.

This addresses the source ordering problems. Whether it eliminates all
visible intermediate artifacts, including sprite flicker, requires gameplay.
No automated test that observes this graphical defect was available; no TDD
or synthetic source-pattern regression test was used.

## Builds and static checks

RGBDS tools: 1.0.4. Both `make yellow` and `make yellow_debug` completed
assembly, linking and `rgbfix` after the patch. Before the patch, debug linking
failed because `Home` exceeded ROM0 by 14 bytes. `git diff --check` passed.
Existing diffs outside the two changed source files match the initial pre-edit snapshot.

SHA-256:

- `pokeyellow.gbc`: `75cf711138b24d245cf26983e9c27f6b7f6d98525a21c44062cf17be6f87783c`
- `pokeyellow_debug.gbc`: `1c9f521db05fb593147ddf983042b311c782a9926fcdd1dd6af637ff80ab9c65`
- Unchanged `pokeyellow.sav`: `251f93e8297e75cad5d7ca2c4b044372eff4f72010d54b23035d907b09c0d03b`
- Unchanged `pokeyellow_debug.sav`: `a7447745636d7f9d8f6a519018e0dfa9ab69c6bcb9ff7f227f6d355c7e8ba9b4`

## Gameplay verification — current candidate pending

The required `/computer-use` skill is unavailable. No new Emulicious or SameBoy
session was operated. SameBoy testing is left to the human.

Use a separate directory with a copy of the selected ROM and its matching
save basename. Fully load the candidate ROM rather than resuming a state from
an earlier ROM. Record ROM/save hashes, emulator/model/settings, inputs and
video from before opening the service until after returning to the room.

In Safari Zone Center Rest House, test the scientist (HM Remover) and girl
(Move Reminder), with Instant text speed:

1. Talk with A, advance prompts, then B at party selection. Repeat and B at
   move selection; cancel confirmation/replacement as applicable. Verify no
   move/PP changes and normal room colors without blank/stalled frames.
2. Remove one HM from a Pokémon with multiple moves, including Surf+Fly.
   Confirm correct remaining order, PP and an empty slot. Repeat with no HM
   and with only one known HM move; the final move must remain.
3. Relearn into an empty slot, then with a full moveset using replacement.
   Verify learned move, PP, readable prompts and correct menu entries. The
   move-choice background must remain the party screen, without empty rows.
4. After every cancel and success, walk in all four directions and watch both
   the player and Pikachu, especially walking frames. Record any temporary
   or persistent corruption/flicker, even if the settled screen looks normal.
5. Open Bag and TM/HM selection screens immediately afterward, cancel and use
   a compatible item, and check names/graphics. Exit and re-enter the room.
6. Repeat the same sequences in both normal and debug ROMs. Compare transition
   frames against the baseline video; a successful build is not a visual pass.

## Review

`code-review` was applied against the pre-turn working-tree snapshots, not
against HEAD (which would include the user's feature work).

- Standards: no actionable findings; bank/stack return and ordinary-close
  instruction order were checked.
- Spec: no proven new defect or scope expansion; visual acceptance remains
  incomplete. A before/after recording of the current candidate ROM is
  required before closing the ticket.

## Follow-up: user confirms color fix, reports sprite flicker

The user tested the preceding candidate and reports that the red/yellow color
flash is gone, but all NPC/player sprites blink as if reinitialized. This is
user runtime evidence for that candidate, not an agent emulator observation.

The follow-up removes the shared menu-restoration call from the service-only
branch. That call cleared OAM, toggled the LCD, loaded the font after sprites,
and forced a second sprite reload. The service now loads graphics once with
LCD enabled and no font reload, while the map's automatic transfer is still
disabled by `CloseTextDisplay`. It then restores the saved map, enables and
updates sprites, and waits three frames for the map transfer. The earlier
palette ordering is retained. Ordinary dialogues and TM/HM shared helpers
are unchanged. Both build targets passed again; hashes above describe this
new candidate. The copied-save matrix above must be repeated, especially
walking frames after success and B cancel. No visual pass is claimed yet.

Follow-up review: Standards found no blocking issue. Spec identified that the
party icons must be removed before their tiles are overwritten. `ClearSprites`
is therefore retained once, before graphics reload; the LCD toggle, font
reload and duplicate sprite reload remain removed. Both ROMs were rebuilt
successfully after this adjustment and `git diff --check` passed. First-frame
OAM timing and absence of visible flicker remain gameplay checks.

## Follow-up: 20:47 recording and atomic restore candidate

`Screencast_20261124_204707.webm` (9.833 s) shows the HM Remover
completion followed by room frames in which the player/NPC/Pikachu sprites
are absent, then reappear. The user confirms the previous candidate did not
change this blink. These are observations of the supplied recording, not of
the new ROM.

The code exposed the room while `InitMapSprites` and `LoadPlayerSpriteGraphics`
were still copying graphics across VBlanks. The new candidate keeps the LCD
off during the service-only restoration, applies the room palette, copies
map/player/box graphics and the saved map into VRAM, builds shadow OAM,
transfers OAM, then enables the LCD. The player sprite copy now uses
`CopyVideoDataAlternate`, which keeps the existing VBlank path with LCD on and
uses immediate copying when it is off. Ordinary text follows its former
hide-window/DelayFrame path. The old LCD-off attempt had produced a white
screen; this candidate addresses the two specific hazards identified in its
path: VBlank-dependent player copying and enabling the LCD before the BG map
reaches VRAM. The new runtime result is still unobserved.

`make yellow` and `make yellow_debug` completed assembly, link and `rgbfix`.
`git diff --check` passed. Hashes above are for this candidate. On a copied
save, test B at party/move selection and HM removal completion first; capture
the first visible room frame, all sprites, and colors. Then repeat both
services' success/cancel flows and Bag/TM/HM/room re-entry checks.

## Follow-up: 20:53 recording, wrong BG map corrected

`Screencast_20261124_205332.webm` (13.417 s) shows the HM removal
completing. The sprites return, but the room is rendered as repeated fragments
with black gaps. This is user-supplied runtime evidence from the previous ROM.

The LCD-off copy introduced in the previous candidate wrote restored tiles to
`vBGMap0`. This source sets `hAutoBGTransferDest` to `vBGMap1` during init,
and the ordinary VBlank map transfer writes there. The new candidate changes
only the direct-copy destination to `vBGMap1`. Both `make yellow` and
`make yellow_debug` completed assembly, link and `rgbfix`; `git diff --check`
passed. The hashes above refer to this new candidate. Its room and sprites
must still be checked in game on B cancel and successful completion, followed
by Bag/TM/HM and exit/re-entry.
