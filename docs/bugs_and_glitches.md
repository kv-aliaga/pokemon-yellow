# Bugs and Glitches

These are sections of the original Pokémon Yellow game code that clearly do not work as intended or only work in limited circumstances.

Fixes are written in the `diff` format. If you've used Git before, this should look familiar:

```diff
 this is some code
-delete red - lines
+add green + lines
```


## Classification of remaining reports

See [the #20 classification](remaining-glitches-classification.md) for Yellow-specific evidence, reproduction steps, and decisions.

## Contents

- [Options menu code fails to clear joypad state on initialization](#options-menu-code-fails-to-clear-joypad-state-on-initialization)
- [Battle transitions fail to account for scripted battles](#battle-transitions-fail-to-account-for-scripted-battles)
- [`wPikachuFollowCommandBuffer` can overflow](#wpikachufollowcommandbuffer-can-overflow)
- [Unexpected Counter damage](#unexpected-counter-damage)


## Options menu code fails to clear joypad state on initialization

Selecting Options with A and left or right on the same frame can change
multiple settings. The Start menu leaves the selection in `hJoy5`.
`InitOptionsMenu` calls `GetOptionPointer` for each row, and those handlers
read `hJoy5` while drawing their values.

**Fix:** [engine/menus/options.asm](/engine/menus/options.asm) polls
`JoypadLowSensitivity` to consume the selection, then clears `hJoy5`
before initializing the rows. The normal menu loop continues to poll input.
See [Options verification](options-direction-verification.md) for PyBoy
reproduction, screenshots, build results and repetition checks.

## Battle transitions fail to account for scripted battles

During Oak's opening Pikachu capture, the party is empty. The original
level comparison starts at `wPartyMon1HP` and advances by a party-structure
length until it finds nonzero HP, without checking the party count. When
the intervening bytes are zero, the scan can reach `wRivalName + 6` and
use unrelated memory as a Pokémon's HP and level. This changes the
transition based on rival-name bytes.

**Fix:** [battle_transitions.asm](/engine/battle/battle_transitions.asm) checks
the party count before reading HP and limits the search to the actual party,
with a maximum of six slots. Empty and fully fainted parties use the
lower-level transition direction. The comparison preserves the high byte of
the transition table index.

**Verification:** PyBoy routine probes in `tools/test_battle_transition.py`
trace HP addresses. On baseline `4971703e`, a zero-count fixture with a
nonzero byte at `wRivalName + 6` read twelve HP locations before stopping
and failed the no-read assertion. On the corrected ROMs, empty parties
read none, and a fainted party never reads beyond its count. The tests
also check a conscious second Pokémon, rival-name bytes and preservation
of the table index. `tools/test_transition_battle_flow.py` reaches the
battle menu after a Route 1 wild encounter and a Route 3 trainer challenge
using copies of the stable save.

Normal SHA-256 `dfcf2534ba6ed803416f74540588a545b5789c2a0341d80613fbceb203bf47ab`.
Debug SHA-256 `46f9b41863ae3be381482d82c59ddfc0dbeeac83fc2863aa9b416fc15002fd01`.
See [battle transition verification](/docs/battle-transition-verification.md)
for opening gameplay, build results and reproduction commands.


## `wPikachuFollowCommandBuffer` can overflow

AppendPikachuFollowCommandToBuffer doesn't have any length checking for the buffer of Pikachu commands.
This can be abused to write data into any address past d437, typically by putting pikachu to sleep in the Pewter Center with Jigglypuff.
While in this state, walking down writes 01, up 02, left 03, and right 04.
This bug is generally known as "Pikawalk."
A typical use for this would be to force the in game time to 255:59.

**Fix:** [engine/pikachu/pikachu_follow.asm](/engine/pikachu/pikachu_follow.asm) checks the
16-byte capacity before appending. When full, it clears the queue and
recomputes the next step from the current positions.

The regression test in [tools/test_pikawalk.py](/tools/test_pikawalk.py)
uses PyBoy and a disposable copy of `pokeyellow.sav`. It visits the Pewter
Pokémon Center, interacts with Jigglypuff, then suppresses the follower's
pause-resume routine to fill the queue deterministically. It checks adjacent
WRAM, releases the pause and checks following. It then saves in-game and
reloads a disposable cartridge image to verify the checksum, party and position.
Run `python tools/test_pikawalk.py` after building `pokeyellow.gbc`.
For the debug ROM, add `--rom pokeyellow_debug.gbc --sym pokeyellow_debug.sym`.
PyBoy must be installed in the Python environment.

Verification with PyBoy 2.9.0 used the Pewter Jigglypuff interaction and an
injected stalled follower. The original revision `79af97bc` produced one
adjacent WRAM violation at the boundary. Both `pokeyellow.gbc` and
`pokeyellow_debug.gbc` passed with zero violations, resumed following,
and passed an in-game save and reload check of the checksum, party and
position. The off-screen scenario was not independently reproduced.


## Unexpected Counter damage

Counter simply doubles the value of wDamage which can hold the last value of damage dealt whether it was from you, your opponent, a switched out opponent, or a player in another battle.
This is because wDamage is used for both the player's damage and opponent's damage, and is not cleared out between switching or battles.

**Fix:** The battle engine records damage from a successful Normal- or
Fighting-type attack separately from the shared damage scratch word. The record
is cleared at the start of each turn and when an active Pokémon changes.
Counter uses the opposing user's record and retains the existing hit test and
damage cap. See `RecordCounterDamage` and `HandleCounterMove` in
`engine/battle/core.asm`.

Run `python tools/test_counter_state.py` after building `pokeyellow.gbc`.
For the debug build, pass `--rom pokeyellow_debug.gbc --sym pokeyellow_debug.sym`.
The PyBoy probes exercise the assembled recording and Counter routines with
controlled state. They bypass the accuracy roll and do not replace a full
battle-flow test. The save is supplied to PyBoy as an in-memory copy.

`wDamage` is shared scratch space. The player and enemy damage-calculation
paths clear it in `GetDamageVarsForPlayerAttack` and
`GetDamageVarsForEnemyAttack`. The miss path in `MoveHitTest` also clears it.
Confusion, fixed-damage moves and other effects can write it. The original
Counter read that word directly, while switching and battle initialization
did not reliably clear it. The new record is invalidated at the start of
each turn and on either send-out.

The Yellow move table and original Counter routine use Normal/Fighting type
and nonzero power for eligibility. The fix retains these checks and excludes
Counter itself. See the upstream Yellow
[routine](https://github.com/pret/pokeyellow/blob/b452f2ab07185075140061c5084ab866d5e4a794/engine/battle/core.asm#L4718)
and [move table](https://github.com/pret/pokeyellow/blob/b452f2ab07185075140061c5084ab866d5e4a794/data/moves/moves.asm).
The original cartridge's stale-damage quirks are intentionally corrected.

For complete wild battles, run
`python tools/test_counter_battle_flow.py pokeyellow` or replace the stem
with `pokeyellow_debug`. PyBoy drives the battle menus, including a switch,
with controlled moves, speeds, HP, sleep and accuracy. It covers eligible
and fixed damage, both Counter sides, noneligible types, misses, status moves,
switching, a simulated prior-battle damage word, ordinary attacks and high
damage. The link-state routine probes cover both sides with link mode set.
Add `--link` to the battle-flow command to exercise link-mode branches with
simulated peer selections. Serial communication and a two-console link
battle remain untested.

See [Counter verification](/docs/counter-verification.md) for build results,
baseline failure and runtime evidence.
