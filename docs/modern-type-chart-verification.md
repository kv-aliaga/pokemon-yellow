# Card 47 — modern type chart

The [official battle chart](https://diamondpearl.pokemon.com/en-us/assets/screens/guide/1/type_chart.jpg)
is the reference for all 18 standard types. The
[battle guide](https://diamondpearl.pokemon.com/en-gb/trainersguide/fundamentals/battling/)
explains how dual types combine. The legacy BIRD ID remains reserved.

## Design

Steel uses ID $09 and physical damage. Dark ($1B) and Fairy ($1C) use special
damage under Yellow's type-based split. Existing IDs remain unchanged.
Magnemite and Magneton are Electric/Steel. Clefairy and Clefable are Fairy,
Jigglypuff and Wigglytuff are Normal/Fairy, and Mr. Mime is Psychic/Fairy.
MissingNo. is pure Dark and the only species assigned Dark. Bite is Dark and
available to MissingNo. at its level 30 encounter. ViceGrip is Steel and
DoubleSlap is Fairy.

Effectiveness text uses the combined type multiplier, excluding STAB. A 4×
hit says `It's mega effective!`, and a 0.25× hit says `It's barely effective!`.
Neutral hits show no effectiveness text. Immunity retains the existing
failure message. Steel is immune to poisoning. Old saves are not migrated.

## Automated verification

Run from the repository root with RGBDS installed and a stable
`pokeyellow.sav` present. Keep the save unchanged.

```sh
make yellow
make yellow_debug
python3 tools/test_type_matchups.py
python3 tools/test_type_effectiveness.py pokeyellow
python3 tools/test_type_effectiveness.py pokeyellow_debug
python3 tools/test_type_battle_flow.py pokeyellow
python3 tools/test_type_battle_flow.py pokeyellow_debug
```

The last four commands require PyBoy 2.9. They use temporary ROM copies.
The routine tests
exercise linked routines with controlled memory. They cover all standard
single-type damage matchups in both turns, representative dual types and STAB,
fixed-damage immunity, all AI dual-type combinations, message dispatch,
poison immunity, MissingNo. move generation at levels 30 and 100, species
type refresh, PC deposit/withdrawal, and type-name rendering into the tile map.
Presentation and random secondary-effect chance are suppressed for the poison
routine checks.

The battle-flow commands use copies of the root save and ROM. They inject
representative wild encounters and moves, then drive the battle menus.
Both builds reached the expected dispatch for Fly against Paras (4×),
Submission against Zubat (0.25×), Psychic against MissingNo. (0×), and Ice
Beam against Gyarados (1×). The mega, barely-effective and immunity text
screens were visually inspected in the normal ROM using PyBoy.
These encounters use injected setup and do not verify natural acquisition.

## In-game checks

1. Use a new game or a suitable test save. Fight a wild Paras in Mt. Moon with
   a Fire move. Expect 4× effectiveness and the mega message. Check the
   opponent's attack path in a trainer battle using a Fire move against a
   Grass/Bug Pokémon if available.
2. Use a Fighting move against a wild Zubat in a cave. Expect 0.25× and the
   barely-effective message. Use Ice against a wild Gyarados to check neutral
   cancellation. Use Electric against Geodude to check immunity.
3. Obtain Magnemite or Magneton and inspect its status types. Use ViceGrip and
   try poisoning it with a poisoning move. Check the Steel attack type and
   that poisoning fails. Check Fairy on Clefairy and use DoubleSlap.
4. Read the MissingNo. diary in the Pokémon Mansion basement, then Surf at
   Route 20 (1,6), face west and press A. Capture the level 30 MissingNo.
   Inspect its Dark type and Bite, then use Bite against a Psychic Pokémon.
   Try Psychic against MissingNo. and confirm immunity.
5. Deposit and withdraw the new types, save and reload, and check their types
   and moves. Inspect the status and battle move screens for text overlap.
   Check trainer move choices against dual-type targets where possible.

SameBoy testing is left to the human. Controlled dual-type combinations absent
from the normal roster require a test fixture. Record actual observations
separately from the linked-routine results.
