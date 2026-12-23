#!/usr/bin/env python3
"""Exercise the assembled mother's selector in PyBoy with controlled save RAM.

Run from the repository root after make DEBUG=1 pokeyellow.gbc.
Requires PyBoy and RGBDS. No save files are written.
"""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

from pyboy_test_helpers import read_symbols, run_routine, start_routine_test


EVENTS = [
    "EVENT_CAUGHT_MISSINGNO", "EVENT_MOM_SS_ANNE_GIOVANNI",
    "EVENT_MOM_SABRINA_SYNC", "EVENT_MOM_MANSION_RUINS",
    "EVENT_MOM_MEWTWO_ESCAPED", "EVENT_BEAT_SILPH_CO_GIOVANNI",
    "EVENT_BEAT_ROCKET_HIDEOUT_GIOVANNI",
]
BITS = ["BIT_GOT_STARTER", "BIT_UNUSED_BEAT_ELITE_4", "DEX_MEWTWO"] + [
    f"BIT_{name}BADGE" for name in
    ("BOULDER", "CASCADE", "THUNDER", "RAINBOW", "SOUL", "MARSH", "VOLCANO", "EARTH")
] + ["CERULEAN_CITY", "NUM_POKEMON"]


def read_constants():
    names = EVENTS + BITS
    with tempfile.TemporaryDirectory() as directory:
        source = Path(directory) / "constants.asm"
        source.write_text("".join(f"PRINTLN {name}\n" for name in names))
        result = subprocess.run(
            ["rgbasm", "-Q8", "-P", "includes.asm", "-o",
             str(Path(directory) / "constants.o"), str(source)],
            capture_output=True, text=True, check=True,
        )
    values = re.findall(r"\$([0-9A-Fa-f]+)", result.stdout + result.stderr)
    if len(values) != len(names):
        raise ValueError(result.stdout + result.stderr)
    return dict(zip(names, (int(value, 16) for value in values)))


class TextTests(unittest.TestCase):
    def test_text_width(self):
        source = Path("text/mom_dialogue.asm").read_text()
        for line in re.findall(r'^\s*(?:text|line|cont|para) "(.*)"', source, re.M):
            self.assertLessEqual(len(line.replace("<PLAYER>", "ABCDEFG")), 18, line)
        self.assertEqual(source.count("\tprompt"), 19)


class SelectorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.constants = read_constants()
        cls.symbols = read_symbols(SYM)
        cls.game, cls.mem, cls.regs = start_routine_test(ROM)
        cls.selected = []

        def stop_at_selection(_):
            cls.selected.append(cls.regs.HL)
            cls.regs.PC = 0xc000

        cls.game.hook_register(*cls.symbols["RedsHouse1FMomHealScriptWithText"],
                               stop_at_selection, None)
        cls.game.hook_register(*cls.symbols["PrintText"], stop_at_selection, None)

    @classmethod
    def tearDownClass(cls):
        cls.game.stop(save=False)

    def address(self, name):
        return self.symbols[name][1]

    def event(self, name):
        bit = self.constants[name]
        address = self.address("wEventFlags") + bit // 8
        self.mem[address] |= 1 << (bit % 8)

    def reset(self, starter=True):
        for name, length in [("wEventFlags", 0x140), ("wPokedexOwned", 19),
                             ("wTownVisitedFlag", 2)]:
            start = self.address(name)
            for index in range(length):
                self.mem[start + index] = 0
        self.mem[self.address("wStatusFlags4")] = (
            1 << self.constants["BIT_GOT_STARTER"] if starter else 0
        )
        self.mem[self.address("wObtainedBadges")] = 0
        self.mem[self.address("wElite4Flags")] = 0
        self.selected.clear()

    def badge(self, name):
        self.mem[self.address("wObtainedBadges")] |= 1 << self.constants[f"BIT_{name}BADGE"]

    def dex(self, number):
        address = self.address("wPokedexOwned") + (number - 1) // 8
        self.mem[address] |= 1 << ((number - 1) % 8)

    def expect(self, name):
        self.selected.clear()
        run_routine(self.game, self.symbols, "RedsHouse1FPrintMomText", 20)
        label = ("RedsHouse1FPrintMomText.WakeUpText" if name == "wakeUp"
                 else f"RedsHouse1FPrintMomText.{name}Text")
        self.assertEqual(self.selected, [self.address(label)], name)

    def test_starter_and_badges(self):
        self.reset(False)
        self.badge("EARTH")
        self.expect("wakeUp")
        self.reset()
        self.expect("starter")
        names = ("BOULDER", "CASCADE", "THUNDER", "RAINBOW",
                 "SOUL", "MARSH", "VOLCANO", "EARTH")
        for name in names:
            self.reset()
            self.badge(name)
            self.expect(name.lower())
        self.reset()
        self.badge("EARTH")
        self.badge("BOULDER")
        self.expect("earth")

    def test_narrative_events(self):
        for event, expected in [
            ("EVENT_MOM_SS_ANNE_GIOVANNI", "ship"),
            ("EVENT_BEAT_ROCKET_HIDEOUT_GIOVANNI", "celadon"),
            ("EVENT_MOM_SABRINA_SYNC", "sabrina"),
            ("EVENT_BEAT_SILPH_CO_GIOVANNI", "silph"),
            ("EVENT_MOM_MANSION_RUINS", "ruins"),
            ("EVENT_MOM_MEWTWO_ESCAPED", "escape"),
        ]:
            self.reset()
            self.event(event)
            self.expect(expected)
        self.reset()
        town = self.constants["CERULEAN_CITY"]
        address = self.address("wTownVisitedFlag") + town // 8
        self.mem[address] = 1 << (town % 8)
        self.expect("cerulean")
        self.badge("CASCADE")
        self.expect("cascade")
        self.event("EVENT_BEAT_SILPH_CO_GIOVANNI")
        self.expect("silph")

    def test_postgame_and_collection(self):
        self.reset()
        self.mem[self.address("wElite4Flags")] = 1 << self.constants["BIT_UNUSED_BEAT_ELITE_4"]
        self.expect("champion")
        self.dex(self.constants["DEX_MEWTWO"])
        self.expect("mewtwo")
        self.event("EVENT_CAUGHT_MISSINGNO")
        for number in range(1, self.constants["NUM_POKEMON"]):
            self.dex(number)
        self.expect("mewtwo")
        self.dex(self.constants["NUM_POKEMON"])
        self.expect("dex")
        self.reset()
        for number in range(1, self.constants["NUM_POKEMON"] + 1):
            self.dex(number)
        self.expect("mewtwo")
        # A complete official dex still needs the virtual MissingNo. entry.
        self.event("EVENT_CAUGHT_MISSINGNO")
        self.expect("dex")


class HealingTests(unittest.TestCase):
    def test_shared_heal_flow(self):
        symbols = read_symbols(SYM)
        game, memory, registers = start_routine_test(ROM)
        address = lambda name: symbols[name][1]
        calls = []

        def return_from_call(_):
            stack = registers.SP
            registers.PC = memory[stack] | (memory[stack + 1] << 8)
            registers.SP = (stack + 2) & 0xffff

        def stub(name):
            def callback(_):
                calls.append(name)
                return_from_call(None)
            return callback

        def print_text(_):
            calls.append(("PrintText", registers.HL))
            return_from_call(None)

        def observe_heal(_):
            calls.append("HealParty")

        game.hook_register(*symbols["PrintText"], print_text, None)
        game.hook_register(*symbols["HealParty"], observe_heal, None)
        for name in ("GBFadeOutToWhite", "ReloadMapData", "PlaySound", "GBFadeInFromWhite"):
            game.hook_register(*symbols[name], stub(name), None)
        try:
            for hp, status in ((0, 8), (50, 0)):
                calls.clear()
                memory[address("wStatusFlags4")] = 1 << read_constants()["BIT_GOT_STARTER"]
                memory[address("wElite4Flags")] = 0
                memory[address("wObtainedBadges")] = 0
                for name, size in (("wEventFlags", 0x140), ("wPokedexOwned", 19),
                                   ("wTownVisitedFlag", 2), ("wPartyMon1Moves", 4),
                                   ("wPartyMon1PP", 4)):
                    for offset in range(size):
                        memory[address(name) + offset] = 0
                memory[address("wPartyCount")] = 1
                memory[address("wPartySpecies")] = 1
                memory[address("wPartySpecies") + 1] = 0xff
                memory[address("wPartyMon1HP")] = hp >> 8
                memory[address("wPartyMon1HP") + 1] = hp & 255
                memory[address("wPartyMon1MaxHP")] = 0
                memory[address("wPartyMon1MaxHP") + 1] = 50
                memory[address("wPartyMon1Status")] = status
                memory[address("wChannelSoundIDs")] = 0
                run_routine(game, symbols, "RedsHouse1FPrintMomText", 30)
                self.assertEqual(calls[0][0], "PrintText")
                self.assertEqual(calls[1], ("PrintText", address("RedsHouse1FMomHealScriptWithText.healPrompt")))
                self.assertEqual(calls[2:5], ["GBFadeOutToWhite", "ReloadMapData", "HealParty"])
                self.assertEqual(calls.count("HealParty"), 1)
                self.assertEqual(calls[-2], "GBFadeInFromWhite")
                self.assertEqual(calls[-1], ("PrintText", address("RedsHouse1FMomLookingGreatText")))
                self.assertEqual(memory[address("wPartyMon1Status")], 0)
                self.assertEqual(memory[address("wPartyMon1HP") + 1], 50)
        finally:
            game.stop(save=False)


class MansionTests(unittest.TestCase):
    def test_discovery_after_silph_once(self):
        symbols = read_symbols(SYM)
        constants = read_constants()
        game, memory, registers = start_routine_test(ROM)
        address = lambda name: symbols[name][1]
        calls = []

        def print_text(_):
            calls.append(registers.HL)
            stack = registers.SP
            registers.PC = memory[stack] | (memory[stack + 1] << 8)
            registers.SP = (stack + 2) & 0xffff

        def event_location(name):
            bit = constants[name]
            return address("wEventFlags") + bit // 8, 1 << (bit % 8)

        game.hook_register(*symbols["PrintText"], print_text, None)
        try:
            for offset in range(0x140):
                memory[address("wEventFlags") + offset] = 0
            memory[address("wPokemonMansion1FCurScript")] = 0
            silph, silph_mask = event_location("EVENT_BEAT_SILPH_CO_GIOVANNI")
            ruins, ruins_mask = event_location("EVENT_MOM_MANSION_RUINS")
            run_routine(game, symbols, "Mansion1DiscoverRuins")
            self.assertFalse(calls)
            self.assertFalse(memory[ruins] & ruins_mask)
            memory[silph] |= silph_mask
            run_routine(game, symbols, "Mansion1DiscoverRuins")
            self.assertEqual(len(calls), 1)
            self.assertTrue(memory[ruins] & ruins_mask)
            run_routine(game, symbols, "Mansion1DiscoverRuins")
            self.assertEqual(len(calls), 1)
        finally:
            game.stop(save=False)


class SaveTests(unittest.TestCase):
    def test_main_save_round_trip(self):
        symbols = read_symbols(SYM)
        constants = read_constants()
        game, memory, _ = start_routine_test(ROM)
        address = lambda name: symbols[name][1]
        flag = constants["EVENT_MOM_MANSION_RUINS"]
        flag_address = address("wEventFlags") + flag // 8
        mask = 1 << (flag % 8)
        try:
            memory[flag_address] |= mask
            memory[address("wObtainedBadges")] = 0x42
            run_routine(game, symbols, "SaveMainData", 40)
            memory[flag_address] &= 255 ^ mask
            memory[address("wObtainedBadges")] = 0
            run_routine(game, symbols, "LoadMainData", 40)
            self.assertTrue(memory[flag_address] & mask)
            self.assertEqual(memory[address("wObtainedBadges")], 0x42)
        finally:
            game.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rom", type=Path, default=Path("pokeyellow.gbc"))
    parser.add_argument("--sym", type=Path)
    args, remaining = parser.parse_known_args()
    ROM = args.rom
    SYM = args.sym or ROM.with_suffix(".sym")
    unittest.main(argv=[__file__, *remaining])
