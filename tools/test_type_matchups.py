"""Audit TypeEffects against the official main-series type chart.

Source: https://diamondpearl.pokemon.com/en-us/assets/screens/guide/1/type_chart.jpg
Rows list double damage, half damage and immunity. Omitted pairs are neutral.
This checks source data, not execution of the battle engine.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
# Transcribed independently from the official chart, in attacker order.
CHART = {
    "NORMAL": ("", "ROCK STEEL", "GHOST"),
    "FIRE": ("GRASS ICE BUG STEEL", "FIRE WATER ROCK DRAGON", ""),
    "WATER": ("FIRE GROUND ROCK", "WATER GRASS DRAGON", ""),
    "ELECTRIC": ("WATER FLYING", "ELECTRIC GRASS DRAGON", "GROUND"),
    "GRASS": ("WATER GROUND ROCK", "FIRE GRASS POISON FLYING BUG DRAGON STEEL", ""),
    "ICE": ("GRASS GROUND FLYING DRAGON", "FIRE WATER ICE STEEL", ""),
    "FIGHTING": ("NORMAL ICE ROCK DARK STEEL", "POISON FLYING PSYCHIC_TYPE BUG FAIRY", "GHOST"),
    "POISON": ("GRASS FAIRY", "POISON GROUND ROCK GHOST", "STEEL"),
    "GROUND": ("FIRE ELECTRIC POISON ROCK STEEL", "GRASS BUG", "FLYING"),
    "FLYING": ("GRASS FIGHTING BUG", "ELECTRIC ROCK STEEL", ""),
    "PSYCHIC_TYPE": ("FIGHTING POISON", "PSYCHIC_TYPE STEEL", "DARK"),
    "BUG": ("GRASS PSYCHIC_TYPE DARK", "FIRE FIGHTING POISON FLYING GHOST STEEL FAIRY", ""),
    "ROCK": ("FIRE ICE FLYING BUG", "FIGHTING GROUND STEEL", ""),
    "GHOST": ("PSYCHIC_TYPE GHOST", "DARK", "NORMAL"),
    "DRAGON": ("DRAGON", "STEEL", "FAIRY"),
    "DARK": ("PSYCHIC_TYPE GHOST", "FIGHTING DARK FAIRY", ""),
    "STEEL": ("ICE ROCK FAIRY", "FIRE WATER ELECTRIC STEEL", ""),
    "FAIRY": ("FIGHTING DRAGON DARK", "FIRE POISON STEEL", ""),
}


def read_matchups():
    source = (ROOT / "data/types/type_matchups.asm").read_text()
    entries = {}
    for line in source.splitlines():
        line = line.split(";", 1)[0].strip()
        if not line.startswith("db ") or line == "db -1":
            continue
        fields = [field.strip() for field in line[3:].split(",")]
        if len(fields) != 3:
            raise ValueError(f"Invalid matchup: {line}")
        attacker, defender, multiplier = fields
        pair = (attacker, defender)
        if pair in entries:
            raise ValueError(f"Duplicate matchup: {pair}")
        entries[pair] = multiplier
    return entries


class TypeMatchupsTest(unittest.TestCase):
    def test_all_standard_pairs_match_official_chart(self):
        actual = read_matchups()
        expected = {}
        for attacker, groups in CHART.items():
            for defenders, multiplier in zip(groups, ("SUPER_EFFECTIVE", "NOT_VERY_EFFECTIVE", "NO_EFFECT")):
                for defender in defenders.split():
                    self.assertIn(defender, CHART)
                    self.assertNotIn((attacker, defender), expected)
                    expected[attacker, defender] = multiplier
        self.assertEqual(actual, expected)


class SpeciesTypesTest(unittest.TestCase):
    def test_species_assignments_and_dark_exclusivity(self):
        stats = (ROOT / "data/pokemon/base_stats.asm").read_text()
        missingno = stats.split("MissingNoBaseStats::", 1)[1].split("assert @", 1)[0]
        self.assertRegex(missingno, r"db DARK, DARK")
        for path in (ROOT / "data/pokemon/base_stats").glob("*.asm"):
            match = re.search(r"db (\w+), (\w+)\s*; type", path.read_text())
            self.assertIsNotNone(match, path)
            self.assertNotIn("DARK", match.groups(), path)
        for species, types in {
            "magnemite": ("ELECTRIC", "STEEL"), "magneton": ("ELECTRIC", "STEEL"),
            "clefairy": ("FAIRY", "FAIRY"), "clefable": ("FAIRY", "FAIRY"),
            "jigglypuff": ("NORMAL", "FAIRY"), "wigglytuff": ("NORMAL", "FAIRY"),
            "mrmime": ("PSYCHIC_TYPE", "FAIRY"),
        }.items():
            source = (ROOT / f"data/pokemon/base_stats/{species}.asm").read_text()
            self.assertIn(f"db {types[0]}, {types[1]} ; type", source)


class MissingNoLearnsetTest(unittest.TestCase):
    def test_dark_move_is_available_at_encounter_and_high_level(self):
        # New wild Pokémon start with header moves. WriteMonMoves then adds
        # eligible learnset moves in order, discarding the oldest when full.
        stats = (ROOT / "data/pokemon/base_stats.asm").read_text()
        header = stats.split("MissingNoBaseStats::", 1)[1].split("assert @", 1)[0]
        initial = re.search(r"db (\w+, \w+, \w+, \w+)", header).group(1)
        moves = [move for move in initial.split(", ") if move != "NO_MOVE"]
        data = (ROOT / "data/pokemon/evos_moves.asm").read_text()
        # The first zero ends evolution data. Read the learnset up to its zero.
        block = data.split("\nMissingNo20EvosMoves:", 1)[1].split("\n\tdb 0", 2)[1]
        learnset = [(int(level), move) for level, move in
                    re.findall(r"db (\d+), (\w+)", block)]
        self.assertEqual([level for level, _ in learnset], sorted(level for level, _ in learnset))
        for encounter_level in (30, 100):
            known = moves.copy()
            for level, move in learnset:
                if level <= encounter_level and move not in known:
                    known.append(move)
                    known = known[-4:]
            self.assertIn("BITE", known, f"level {encounter_level}")
        move_data = (ROOT / "data/moves/moves.asm").read_text()
        self.assertRegex(move_data, r"move BITE,[^\n]*, DARK,")


if __name__ == "__main__":
    unittest.main()
