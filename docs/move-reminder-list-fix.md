# Move Reminder list repair

Baseline: local Pokémon Yellow, HEAD 1d5f188039834bafafbd1fccb1afa7014c1a30b9 plus /tmp/move-reminder-baseline/user.patch. Isolated implementation branch codex/move-reminder-implementation was created at the same HEAD as integration codex/fix-move-reminder-list before applying the user's dirty baseline. No user changes were committed.

## Source findings

BuildPartyMonRelearnMoveList in engine/pokemon/evos_moves.asm kept its output pointer in DE. Every eligible candidate pushed DE, appended to [DE], incremented DE and the count, then popped DE. Thus every append overwrote the first slot while the count kept growing. The final $ff also overwrote the first slot. The renderer stopped at Cancel immediately, while its navigation still trusted the nonzero count and could select stale bytes after that terminator. This establishes the malformed list from code; it is not an emulator observation.

The minimal fix removes this push/pop DE pair. AddNTimes (home/array.asm) only alters A, flags and HL; the surrounding known-move scan uses A/B/C/HL. Nothing needs to save DE there. HL still restores the learnset cursor and BC still restores the candidate move ID after calculating the party offset. Appends now advance DE permanently, excluded moves leave DE unchanged, and $ff lands directly after the actual IDs. Capacity stays 14: one count byte, 14 IDs, one terminator in the 16-byte wItemList. Count excludes Cancel. Comments clarify this existing format.

The caller already resets current menu item and scroll offset, restores wWhichPokemon after menu drawing/selection, and passes wCurItem to LearnMove. Shared menu printing uses GetMoveName for MOVESLISTMENU; it receives a valid name bank through GetMoveName. The existing LearnMove path handles empty slots/replacement and base PP. No HM Remover, caller, shared menu, map-restoration or eligibility changes are included.

## Static verification

Reviewed all append, known-move, above-level, capacity and terminator paths plus the caller and list reader. git diff --check passed in the isolated worktree. The patch is relative to the user's dirty baseline, not HEAD. No new automated test was added: the spec's agreed seam is the player-visible interaction, and no permitted automation exists for it. TDD skill was read; no red/green runtime result is claimed. Root will build the final checkout.

## Proposed gameplay checks (not executed)

Use a copied save and fully reload the new ROM. Talk to the girl in Safari Zone Center Rest House. The current Pikachu learnset has Tail Whip at 6, Thunder Wave at 8, Quick Attack at 11, Double Team at 15, Slam at 20, Thunderbolt at 26, Agility at 33, Thunder at 41, Light Screen at 50.

- Zero entries: Pikachu level 5 (no eligible level-up moves in this table), or level 8 already knowing Tail Whip and Thunder Wave. Expect the no-moves message.
- One entry: Pikachu level 8 knowing Thunder Wave but not Tail Whip. Expect Tail Whip, then Cancel.
- Two entries: Pikachu level 8 knowing neither Tail Whip nor Thunder Wave. Expect Tail Whip, Thunder Wave, Cancel.
- More than three entries: Pikachu level 20 knowing none of Tail Whip, Thunder Wave, Quick Attack, Double Team, Slam (for example, a prepared copied-save fixture with only ThunderShock/Growl). Expect those five moves in that order, then Cancel; scrolling must preserve names and stop at Cancel.

For each nonempty list test B and Cancel without mutations, repeated entry after selecting a different party position, and Down beyond the last entry. Learn a listed move into an empty slot and verify its name/PP; repeat with four occupied slots to test normal replacement and refusal. Reopen and verify the just-learned move is absent. Check another species to ensure no stale entries leak. HM Remover code must remain byte-for-byte identical to the baseline; its gameplay behavior is the user's reported working baseline.

## Final integration verification

2026-11-24: The current user report supersedes the older retrospective's statement that both services work: HM Remover works; Move Reminder had malformed entries. This patch addresses only the latter, on `codex/fix-move-reminder-list`. User-owned changes were not committed.

`make -j2 yellow yellow_debug` completed assembly, linking and rgbfix for both ROMs with RGBDS 1.0.4. `git diff --check` passed. Independent Standards and Spec reviews found no actionable issues. Comparing pre-turn and final diffs confirmed every prior tracked change outside this routine was preserved; the HM builder and script were unchanged. No emulator was operated and no visual/runtime pass is claimed.

ROM SHA-256:
- pokeyellow.gbc: `76e5ddf4fe509c3420e06da32303d1fbe2f839f66c0f0a890ffe6e774a46fb13`
- pokeyellow_debug.gbc: `30aa7e0698fc0b67a5f4d6c46fd81426b52a903056509c27fdff2151d9d1e4f6`

The Trello card remains in progress pending gameplay acceptance.
