# Immediate item-use crash investigation — 2026-11-24

Local Yellow baseline: `1d5f188039834bafafbd1fccb1afa7014c1a30b9`, with user-owned changes. Skill: `rgbds-pokeyellow`. No external disassembly or emulator was used. The user clarified that the failure occurs on USE and shows a Poké Ball throwing animation. This differs from the historical expiry problem; the animation's cause has not been reproduced.

## Ranked hypotheses and source results

1. Incorrect item dispatch / bank / return: legitimate Repel entries are correct, but an invalid item ID can read beyond `ItemUsePtrTable` and jump into non-code. This is a concrete defect and is fixed below.
2. Use-message text or delay failure: `ItemUseText00` uses the ordinary `PrintText` lifecycle, with nested `text_far` scripts and balanced bank saves. `_ItemUseText001` ends its string with `@`; `_ItemUseText002` ends through `done`. `PrintLetterDelay` masks with `TEXT_DELAY_MASK` and its early returns precede pushes. No failure was established here.
3. Item-removal corruption: the Bag selection sets `wWhichPokemon` to the slot index. `RemoveUsedItem` sets quantity to one and tail-jumps through the ROM0 wrapper to `RemoveItemFromInventory_`. The latter restores HL on both quantity and slot-compaction exits; the wrapper restores the calling ROM bank. No defect was established for a valid inventory.
4. Premature expiry UI: item use does not enter this path. It writes 100/200/250, prints the ordinary use text, waits for input, removes one item and returns to `ItemMenuLoop`. No expiry sentinel is written there.

## Concrete defect and bounded correction

Before this change, `UseItem_` routed IDs at or above HM01 to the TM/HM handler, but accepted all lower IDs as indexes into an 83-entry pointer table, including zero and `$54`–`$c3`. It decremented and doubled the ID, read two bytes and executed `jp hl`, without a range check.

Read-only inspection of the local `pokeyellow.sav` found 20 Bag slots, including IDs `$63` in slots 3 and 4 (one-based), and a valid final `$ff` terminator. No Repel was in that saved inventory. This may differ from the user's live session. The saved Bag was located through this checkout's symbols and `LoadMainData`: file offset `$25a3 + (wNumBagItems - wMainDataStart)`.

For `$63`, the pre-change release ROM reads `$da7f` as the destination, beyond the pointer table, and jumps into WRAM. This establishes an invalid control transfer; it does not establish what animation the user's live state produces. The cheat files also contain writes to Bag addresses, but their activation and role in the reported failure were not established. Neither saves nor cheats were modified.

The fix adds two bounds checks after the existing TM/HM branch: zero and IDs greater than `NUM_ITEMS` go to the existing `ItemUseNotTime` failure handler. Valid items and the TM/HM route retain their existing behavior. The checks use only A/flags, add no stack entries or bank switches, and prevent the invalid pointer read. They do not repair an already malformed Bag or change name rendering for invalid IDs.

## Full path review

`StartMenu_Item` calls ROM0 `UseItem`, whose `farjp` selects bank 3 and returns through `Bankswitch`; its saved bank restores the bank-4 Bag caller. `ItemUseRepelCommon` rejects battle use, stores the duration and tail-jumps to `PrintItemUseTextAndRemoveItem`. That helper prints, plays the sound, waits for A/B and removes the item. `PrintText` creates the message border before processing the text; nested far-text calls restore their banks. The Bag remains active until the player exits. The Surf popup uses this same ordinary `PrintText` entry point; it is not the special expiry window.

During overworld encounter evaluation, `TryDoWildEncounter` decrements an eligible counter, suppresses random encounters while nonzero, and changes the final step to `$ff` while returning NZ (no encounter). `InitBattle` returns without starting a battle. `NewBattle` saves AF, clears the sentinel, dispatches `TEXT_REPEL_WORE_OFF`, then restores AF, preserving the no-battle result for the overworld caller. The expiry handler runs the prompt inside `DisplayTextID`'s active window. Its far-call return preserves the carry result used to choose direct close versus a dismissal wait. Both local expiry strings have `@`; Yes rechecks the Bag, uses strongest-first priority and removes one item. `CloseTextDisplay` consumes the bank saved by `DisplayTextID` before returning to `NewBattle`. These are source findings, not runtime validation of the existing local screen-restoration changes.

The existing expiry design/handoff remains applicable; this patch changes no counter, encounter-suppression or replacement behavior.

## Verification

- RGBDS 1.0.4; `make -j2 yellow yellow_debug` completed `rgbasm`, `rgblink` and `rgbfix` for both ROMs after the change.
- Static inspection of both ROMs verified the emitted conditional branches target `ItemUseNotTime`, the HM branch remains first, and all three Repel table entries and duration loads remain correct.
- `git diff --check` passed. Hash comparison against `/tmp/repel-crash-baseline-1u27o3se/hashes.json` confirmed all pre-existing modified and untracked files were unchanged.
- No automated runtime regression test was added: this checkout has no isolated item-use execution seam, and emulation was explicitly excluded. The compiled-byte check proves guard encoding and targets, not gameplay.
- Release SHA-256: `5368de212a10a9043520453adb6065f664cef61823481ea04e7bdfcbe6a5f07d`.
- Debug SHA-256: `fb9dad0f6eb70ec99f1a71ccd53e7876b9bd19718bf6bc37389c09c66a2cbd8d`.

## Human gameplay checks — not executed

Copy the ROM and save to a separate folder, leave the original untouched, disable cheats, and boot the new ROM normally instead of restoring a save state. Obtain a legitimate Repel from a shop. Choose USE and verify the use message, no Poké Ball animation, one item consumed and return to the Bag. Repeat for Super/Max Repel and for stacks of one and multiple items, checking the following Bag slot survives. Exit and move until expiry; check Yes, No and no replacement, and movement afterward. On the copied malformed save, an invalid item must no longer dispatch into arbitrary memory; this patch does not turn it into Repel.

The invalid-ID dispatch defect is corrected and built. Resolution of the user's specific Repel/Poké Ball symptom remains unverified; it must not be reported as a confirmed runtime fix.
