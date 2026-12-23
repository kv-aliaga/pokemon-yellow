"""Run a controlled Kavhsao trainer battle in PyBoy.

The test injects the trainer encounter and sets enemy HP to zero on attack.
It exercises battle progression and victory, with text and audio accelerated.
The map interaction and unlock sequence are checked separately.
"""
import argparse
from pathlib import Path

from pyboy import PyBoy
from pyboy_test_helpers import read_symbols


def test(rom, sym, save):
    symbols = read_symbols(sym)
    addr = lambda name: symbols[name][1]
    with save.open("rb") as ram:
        game = PyBoy(str(rom), window="null", sound_emulated=False, ram_file=ram)
        mem, regs = game.memory, game.register_file
        write = lambda name, value: mem.__setitem__(addr(name), value)
        state = {"started": False, "faints": 0, "victory": False}

        def start(_):
            if state["started"]:
                return
            state["started"] = True
            write("wOptions", mem[addr("wOptions")] | 64)  # Set battle style.
            write("wCurOpponent", 248)  # OPP_ID_OFFSET + KAVHSAO
            write("wTrainerNo", 1)
            bank, target = symbols["NewBattle"]
            switch = addr("Bankswitch")
            code = [0x06, bank, 0x21, target & 255, target >> 8,
                    0xcd, switch & 255, switch >> 8, 0x18, 0xfe]
            mem[0xc100:0xc100+len(code)] = code
            regs.PC = 0xc100

        def move(_):
            hp = addr("wEnemyMonHP")
            mem[hp:hp+2] = [0, 0]

        def faint(_):
            state["faints"] += 1

        def victory(_):
            state["victory"] = True

        def skip(_):
            if state["started"]:
                sp = regs.SP
                regs.PC = mem[sp] | mem[sp+1] << 8
                regs.SP = (sp + 2) & 65535

        for label, callback in (("OverworldLoop", start), ("ExecutePlayerMove", move),
                                ("FaintEnemyPokemon", faint), ("TrainerBattleVictory", victory),
                                ("PrintText", skip), ("PrintEmptyString", skip)):
            game.hook_register(*symbols[label], callback, None)
        try:
            game.tick(350, False)
            game.button("start", 2)
            game.tick(90, False)
            for _ in range(15):
                game.button("a", 2)
                game.tick(90, False)
            for _ in range(600):
                if state["victory"]:
                    break
                game.button("a", 2)
                game.tick(20, False)
            assert state["victory"] and state["faints"] == 6, state
            assert mem[addr("wTrainerClass")] == 0x30
            print("Kavhsao: six opponents and trainer victory passed")
        finally:
            game.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    parser.add_argument("sym", type=Path)
    parser.add_argument("save", type=Path)
    args = parser.parse_args()
    test(args.rom, args.sym, args.save)
