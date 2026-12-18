# Trainer battle crash verification (#54)

The correction in `e9ded32f` initializes `wAnimationType` before the
nonstarter `POOF_ANIM` send-out and rejects values outside 1–6 before the
indirect jump in `PlayApplyingAttackAnimation`. Zero continues to mean no
generic effect. The existing correction was preserved.

The historical trace and its limits are described in the [#54 FAQ](licoes-aprendidas.md#faq-por-que-a-batalha-iniciada-pela-aproximação-de-um-treinador-executou-dados-do-tilemap-54).
The historical save state is post-crash and the exact video location remains
unknown. The gameplay fixture uses a disposable copy of a checksum-valid
Pidgeot-leading save, positioned in SS Anne 1F Rooms near a Youngster whose
team contains Nidoran♂. The game handles the actual approach and battle.

## Builds

RGBDS 1.0.4 completed assembly, link and `rgbfix` for both targets from the
repository root with `make -B pokeyellow.gbc DEBUG=1` and
`make -B pokeyellow_debug.gbc DEBUG=1`. The corresponding logs are
`pokeyellow-trainer54-yellow-build.log` and
`pokeyellow-trainer54-debug-build.log`. The stable root
`pokeyellow.sav` remained unchanged.

SHA-256 of the tested ROMs

- `pokeyellow.gbc` — `5d664c511e74e8303f22b15a3adef30f0a661be7afaf0a5c4a581007014cf8bc`
- `pokeyellow_debug.gbc` — `f6e4bee8719ed66e8dc376004213b02f9217f4a4b4d677a65b37dc437e8f4eae`

## PyBoy

Run from the root with PyBoy 2.9 and the matching ROM and symbols

```sh
python tools/test_trainer_animation.py
python tools/test_trainer_animation.py --rom pokeyellow_debug.gbc --sym pokeyellow_debug.sym
python tools/test_trainer_battle_flow.py
python tools/test_trainer_battle_flow.py --rom pokeyellow_debug.gbc --sym pokeyellow_debug.sym
```

The trainer fixture defaults to `pokeyellow.before-strong-team.sav` and
the starter fixture to `pokeyellow.sav`. Supply equivalent checksum-valid
saves with `--trainer-save` and `--starter-save` if needed. Saves are
loaded into memory and never written back.

The routine probe executes the six effects and checks all 250 other byte
values for rejection. It also seeds stale animation state immediately
before a nonstarter send-out in a controlled wild battle. The battle-flow
probe separately checks automatic approach without pressing A, a talk
interaction, a natural Route 1 wild encounter with the starter Pikachu,
send-out and command input through Fight and move selection. The approach
probe checks the upward movement script and a change in the trainer
sprite position. It observes the animation dispatch jump target and traps
RST $38. This is targeted instrumentation of the implicated dispatch, not a
complete CPU instruction trace. The original
BGB video sequence was not replayed from its original pre-crash save.

Both ROMs passed all three battle-flow cases and the routine probes. The
battle-flow probe checks the exact effect pointer at each observed dispatch.
The standards and specification reviews found no remaining confirmed issues.
