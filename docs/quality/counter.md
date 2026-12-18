# Counter verification

The original `HandleCounterMove` read `wDamage`, shared by both sides.
`GetDamageVarsForPlayerAttack` and `GetDamageVarsForEnemyAttack` clear it
when calculating ordinary damage. `MoveHitTest` clears it on a miss.
Confusion, fixed-damage moves and other effects also write it. The word is
outside the battle initialization block and can survive a switch or a battle
boundary. A move selection can remain populated even when its user switches
or cannot act.

The correction records successful Normal- and Fighting-type attacks with
nonzero power and damage, excluding Counter itself. The record is cleared
at turn start and on either send-out. Counter checks the source and doubles
the recorded damage with the existing saturation and hit test.

The comparison source is [pret/pokeyellow at b452f2ab](https://github.com/pret/pokeyellow/blob/b452f2ab07185075140061c5084ab866d5e4a794/engine/battle/core.asm#L4718).
Its type and power checks establish the Yellow eligibility rules. The
stale-damage behavior is deliberately corrected for card #19.

## Results

- `make -B pokeyellow.gbc DEBUG=1` and
  `make -B pokeyellow_debug.gbc DEBUG=1` completed from the root.
- PyBoy 2.9.0 routine probes passed for both ROMs and their matching symbols,
  including both sides, wrong-source rejection and 16-bit saturation.
- Complete menu-driven wild battles passed 14 cases per ROM in normal mode
  and with link-mode peer selection simulated. Cases include switching,
  misses, status moves, fixed damage, multi-hit, recoil, Substitute, high
  damage and both Counter sides. Moves, HP, speed, accuracy and selected
  status conditions are controlled in the test. The new-battle case seeds
  stale RAM before initialization.
- The parent `f8cb6fe7` is represented by `pokeyellow.before-counter.gbc` and
  `pokeyellow.before-counter.sym`. The own-damage test failed there after
  reflecting 93 damage as 186. The switch test also failed on the baseline.
- Serial communication with a second Game Boy remains untested.
- The root save changed during the session. Its game-data banks matched the
  initial copy and its checksum and six-member party were valid. Both versions
  were retained, with the initial copy at `pokeyellow.before-counter.sav`.

Run `python tools/test_counter_state.py` and
`python tools/test_counter_battle_flow.py pokeyellow`. Repeat with
`--rom pokeyellow_debug.gbc --sym pokeyellow_debug.sym` for the routine
probe and `pokeyellow_debug` for the battle-flow stem. Add `--link` to
the battle-flow command for simulated link selection.

Build logs are `pokeyellow-counter-yellow-build.log` and
`pokeyellow-counter-debug-build.log`. Runtime logs are
`<rom-stem>-counter-state.log` and `<rom-stem>-counter-{normal,link}-flow.log`.
The baseline failure is recorded in `pokeyellow-counter-red.log`.

ROM SHA-256 values

- `pokeyellow.gbc` — `5d664c511e74e8303f22b15a3adef30f0a661be7afaf0a5c4a581007014cf8bc`
- `pokeyellow_debug.gbc` — `f6e4bee8719ed66e8dc376004213b02f9217f4a4b4d677a65b37dc437e8f4eae`
