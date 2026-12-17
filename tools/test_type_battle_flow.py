"""Run representative battles from a copy of the root save using PyBoy 2.9.

Run after building, from the repository root:
    python tools/test_type_battle_flow.py pokeyellow
    python tools/test_type_battle_flow.py pokeyellow_debug

The harness injects a wild encounter and a move into the first party slot.
It drives the real battle menus and observes the effectiveness dispatch.
"""
import argparse
import io
from pathlib import Path
import shutil
import tempfile

from pyboy import PyBoy

from test_type_effectiveness import symbols_from


def test(stem):
    symbols = symbols_from(Path(stem + ".sym"))
    save = Path("pokeyellow.sav").read_bytes()
    cases = (
        ("mega", 0x6d, 0x13, "display", 40),    # Fly vs Paras
        ("barely", 0x6b, 0x42, "display", 2),  # Submission vs Zubat
        ("immune", 0x20, 0x5e, "failure", 0),  # Psychic vs MissingNo.
        ("neutral", 0x16, 0x3a, "display", 10),  # Ice Beam vs Gyarados
    )
    for name, enemy, move, event, expected in cases:
        with tempfile.TemporaryDirectory(prefix="yellow-battle-") as directory:
            rom = Path(directory) / "test.gbc"
            shutil.copyfile(stem + ".gbc", rom)
            boy = PyBoy(str(rom), ram_file=io.BytesIO(save),
                        window="null", sound_emulated=False)
            try:
                boy.set_emulation_speed(0)
                memory, registers = boy.memory, boy.register_file

                def addr(label):
                    return symbols[label][1]

                def put(label, value):
                    memory[addr(label)] = value

                boy.tick(700, render=False)
                for _ in range(4):
                    boy.button("a", 3)
                    boy.tick(120, render=False)
                assert memory[addr("wPartyCount")] > 0, "Save must contain a party"
                started, observed = [], []

                def start(_):
                    if started:
                        return
                    started.append(True)
                    moves, pp = addr("wPartyMon1Moves"), addr("wPartyMon1PP")
                    memory[moves:moves + 4] = [move, 0, 0, 0]
                    memory[pp:pp + 4] = [20, 0, 0, 0]
                    put("wCurOpponent", enemy)
                    put("wCurEnemyLevel", 20)
                    bank, pc = symbols["InitBattle"]
                    memory[0x2000] = bank
                    put("hLoadedROMBank", bank)
                    registers.SP = (registers.SP - 2) & 0xffff
                    memory[registers.SP] = 0xfe
                    memory[registers.SP + 1] = 0xca
                    memory[0xcafe:0xcb01] = [0xc3, 0xfe, 0xca]
                    registers.PC = pc

                def observe(kind):
                    def callback(_):
                        observed.append((kind, memory[addr("wDamageMultipliers")] & 0x7f))
                    return callback

                boy.hook_register(*symbols["OverworldLoopLessDelay"], start, None)
                boy.hook_register(*symbols["DisplayEffectiveness"], observe("display"), None)
                boy.hook_register(*symbols["PrintMoveFailureText"], observe("failure"), None)
                for _ in range(50):
                    boy.button("a", 3)
                    boy.tick(60, render=False)
                    if (event, expected) in observed:
                        break
                assert started and (event, expected) in observed, (name, observed)
                print(f"PASS: {name} battle ({event}, {expected})")
            finally:
                boy.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stem", nargs="?", default="pokeyellow")
    test(parser.parse_args().stem)
