# Repository guidance

## Before changing files

- Run `git status --short` first. Treat every existing modification and untracked file as user-owned; keep edits scoped to the request and preserve that state.

## ROM artifact organization

- Keep only the primary `pokeyellow.gbc` and its matching `pokeyellow.sav` in the repository root among `.log`, `.sav`, `.gbc`, `.map`, and `.sym` files.
- Store all other files with these extensions under `build/<domain>/`, using a descriptive domain such as `build/pikawalk/` or `build/saves/`. Preserve matching ROM, symbol, map, save, and log files together where applicable.
- After EVERY ROM rebuild, place the selected scenario save beside the primary ROM in the repository root with the identical basename and .sav extension (for example, `pokeyellow.gbc` and `pokeyellow.sav`). Preserve any existing user save under a descriptive name in `build/saves/` before replacing it, verify both files exist and confirm the staged save matches the selected source. Keep the canonical `build/saves/pokeyellow.sav` unchanged.
- Build tools may temporarily write outputs in the root. After each build, move non-primary outputs and logs to the relevant domain. Keep the canonical stable save in `build/saves/pokeyellow.sav`.

## Source and asset evidence

- This checkout is the Pokémon Yellow disassembly. Use `pret/pokeyellow` and Yellow-specific source paths for claims about Yellow behavior or assets. Record the repository and revision when comparing external source. Files from Red/Blue or FireRed/LeafGreen do not establish what this Yellow source contains.
- Before concluding that a visual asset is absent, follow [`docs/engineering/maps.md`](docs/engineering/maps.md) and inspect or render the relevant map/block/tileset chain. Searching names, scripts, or sprite constants alone does not prove absence.
- When an interaction is tied to map art, check the event coordinates against the rendered map and reachable collision tiles. Keep visual placement, interaction position, and runtime behavior distinct in notes.
- When a task depends on an external specification, consult that source before implementation. If it cannot be reached, report the source, attempt, and error; continue only with requirements verified from available evidence, and leave inaccessible criteria unresolved instead of inferring them.

## Build and verification evidence

- Never compile a ROM without a stable, known-good `.sav` selected for the same gameplay scenario. If no stable save exists, stop before compilation and prepare or request one first. If tooling requires a root `pokeyellow.sav`, stage a copy for the session and remove the staged copy afterward.
- For the Kavhsao battle POC, use the strong-team save at `build/saves/pokeyellow.sav` as the default stable save. Keep that file unchanged during builds so the ROM can be tested with the six-Pokémon team.
- Run every build from the repository root. The Makefile's normal/debug outputs use their standard names. Move non-primary outputs and logs into `build/<domain>/` after the build, giving preserved comparisons distinct descriptive names. Use `build/`, not `builds/`.
- Consult `docs/engineering/install.md` for the supported toolchain and `Makefile` for build targets. If a build tool is missing, check executable resolution (including `rgbasm`, `rgbfix`, `rgbgfx`, and `rgblink`) and follow the documented installation path before concluding the build is blocked.
- Report the exact build target and whether each requested ROM completed. Distinguish source inspection and static checks from assembly/link success and from emulator or hardware tests; a successful build does not prove runtime behavior.
- When a requested verification requires interacting with Emulicious (loading a ROM or symbols, using the debugger, reproducing gameplay, or inspecting rendered output), use the `/computer-use` skill to operate the GUI and observe the result. Report only behavior actually observed; if the skill or graphical session is unavailable, state that limitation and provide reproducible in-game steps instead.
- Leave SameBoy ROM testing to the human. Provide reproducible in-game steps for the human to verify behavior that the agent cannot test in SameBoy.
- For map or event changes, record reproducible in-game steps for behavior that could not be tested in an emulator or on hardware.

## Read on demand

- For outdoor NPCs displaying Red or the wrong sprite, read the Celadon sprite FAQ in [`docs/quality/lessons.md`](docs/quality/lessons.md) and check the active `SpriteSets` entry in `data/maps/sprite_sets.asm`.

- For ROM bank/PC, Echo RAM, WRAM unions, animation dispatch, or trace/state terminology, read `docs/engineering/glossary.md`. For the trainer-approach crash in card #54, also read its FAQ in `docs/quality/lessons.md`.
- For popup text, follow the existing Surf and Repel flows before adding a new one: inspect `ItemUseSurfboard` and its `Surfing*Text` scripts in `engine/items/item_effects.asm` for ordinary popups; inspect the `TEXT_REPEL_WORE_OFF` dispatch in `home/text_script.asm` and `DisplayRepelExpiryFlow` in `engine/battle/wild_encounters.asm` for a popup/menu that must stay inside an active text window. Read `docs/quality/lessons.md` for the known failure modes: `PlaceString` needs a literal `@` string terminator (distinct from `text_end`), and calling a display routine after the text window closes can make otherwise valid text invisible. Match the entry point's window lifecycle and confirm visibility in gameplay; a successful build alone does not verify popup text.
- For text-speed regressions, read `docs/quality/lessons.md` and trace `PrintLetterDelay`: mask `wOptions` with `TEXT_DELAY_MASK`, because unrelated option bits such as `BIT_EXP_SHARE` must not become frame delays.
- For party stats navigation freezes or wraparound bugs, read the party-navigation FAQ in `docs/quality/lessons.md`; compare the up/down index branches and verify the value stored after each boundary comparison.
- For Repel expiry prompts or related text-box debugging, read [`docs/quality/lessons.md`](docs/quality/lessons.md), an FAQ-style record of the Repel #27 failure modes and the evidence that diagnosed them. To resume card #27, also read [`docs/features/repel/handoff.md`](docs/features/repel/handoff.md) for the current branch/worktree split, unresolved scope changes, and verification status.
- For encounter or acquisition design and implementation, read `docs/encounters/v1-plan.md`, `docs/encounters/catalog-design.md`, and `docs/encounters/agent-faq.md`; use `docs/encounters/locations.json` and `docs/encounters/acquisition.json` for catalog values. The code remains the authority for current ROM mechanics.
- Before extending V1 implementation work, read `docs/encounters/implementation.md` for resolved implementation choices and the verification record. Read `docs/encounters/legendaries.md` when changing legendary or Mew behavior.
- Read `docs/project/spec.md` when a task touches project scope, species availability, or graphics/sprite constraints.
- When choosing or resuming a brief, use the [documentation index](docs/README.md) and the relevant domain README for task-specific references.
- After changing encounter or acquisition behavior, review the relevant design and implementation notes for contradictions. State which facts were inspected, built, and tested in-game; do not describe an unexecuted check as passed.

## Integrations

- For Trello card creation or review, follow [Trello guidance](docs/integrations/trello/guidance.md) and its linked templates and labels.
- For Emulicious debugging, consult [the debugging guide](docs/engineering/emulicious.md).
