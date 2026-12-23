"""Exercise a standard wild capture through the compiled battle engine in PyBoy."""
import argparse
from pathlib import Path

from pyboy import PyBoy
from pyboy_test_helpers import read_symbols


def test(rom, sym, save, scenario):
    symbols = read_symbols(sym)
    addr = lambda name: symbols[name][1]
    with save.open("rb") as ram:
        game = PyBoy(str(rom), window="null", sound_emulated=False, ram_file=ram)
        mem, regs = game.memory, game.register_file
        read = lambda name: mem[addr(name)]
        write = lambda name, value: mem.__setitem__(addr(name), value)

        def press(key, frames=40):
            game.button(key, 2)
            game.tick(frames, False)

        def jump_far(name, destination):
            bank, target = symbols[name]
            switch = addr("Bankswitch")
            code = [0x06, bank, 0x21, target & 255, target >> 8,
                    0xcd, switch & 255, switch >> 8,
                    0xc3, destination & 255, destination >> 8]
            mem[0xc100:0xc100+len(code)] = code
            regs.PC = 0xc100

        state = {"started": False, "capture": False, "awards": 0}
        def start(_):
            if state["started"]:
                return
            state["started"] = True
            write("wCurOpponent", 1)
            write("wCurEnemyLevel", 10)
            jump_far("NewBattle", 0x0242)

        def menu(_):
            if state["capture"]:
                return
            state["capture"] = True
            # Use a non-max-level recipient from the strong-team save.
            write("wPartyMon1Level", 50)
            mem[addr("wPartyMon1Exp"):addr("wPartyMon1Exp")+3] = [1, 0x86, 0xa0]
            if scenario == "max":
                write("wPartyMon1Level", 100)
                mem[addr("wPartyMon1Exp"):addr("wPartyMon1Exp")+3] = [15, 0x42, 0x40]
            if scenario == "no-recipient":
                write("wPartyGainExpFlags", 0)
            state["before"] = bytes(mem[addr("wPartyMon1Exp"):addr("wPartyMon1Exp")+3])
            write("wOptions", read("wOptions") & ~8)
            if scenario == "share":
                write("wOptions", read("wOptions") | 8)
                write("wPartyCount", 2)
                write("wPartyMon2Level", 50)
                mem[addr("wPartyMon2Exp"):addr("wPartyMon2Exp")+3] = [1, 0x86, 0xa0]
            if scenario == "party":
                write("wPartyCount", 2)
            if scenario == "box-full":
                write("wPartyCount", 6)
                write("wBoxCount", 20)
            state["count"] = read("wPartyCount")
            state["box_count"] = read("wBoxCount")
            state["flags"] = read("wPartyGainExpFlags")
            state["levels"] = [read(f"wPartyMon{i}Level") for i in range(1, 7)]
            state["item"] = read("wCurItem")
            if scenario == "defeat":
                hp = addr("wEnemyMonHP")
                mem[hp:hp+2] = [0, 0]
                jump_far("FaintEnemyPokemon", 0xc120)
                return
            ball = 4 if scenario == "failed" else 1
            bag = addr("sBagWorking")
            mem[0, bag:bag+4] = [1, ball, 2, 255]
            write("wNumBagItems", 1)
            write("wCurItem", ball)
            write("wWhichPokemon", 0)
            jump_far("ItemUseBall", 0xc120)
            mem[0xc120:0xc122] = [0x18, 0xfe]

        def skip(_):
            if not state["capture"]:
                return
            sp = regs.SP
            regs.PC = mem[sp] | mem[sp+1] << 8
            regs.SP = (sp + 2) & 65535

        def award(_):
            state["awards"] += 1
            state["award_options"] = read("wOptions")
            state["fought"] = read("wPartyFoughtCurrentEnemyFlags")

        game.hook_register(*symbols["OverworldLoop"], start, None)
        game.hook_register(*symbols["DisplayBattleMenu"], menu, None)
        game.hook_register(*symbols["PrintText"], skip, None)
        game.hook_register(*symbols["AskName"], skip, None)
        if scenario == "defeat":
            game.hook_register(*symbols["SlideDownFaintedMonPic"], skip, None)
        game.hook_register(*symbols["AwardBattleExperience"], award, None)
        def completed(_):
            state["done"] = True

        def force_failure(_):
            if state["capture"] and scenario == "failed":
                regs.B = 0x20

        def box_full(_):
            state["done"] = True

        game.hook_register(*symbols["ItemUseBall.setAnimData"], force_failure, None)
        game.hook_register(*symbols["BoxFullCannotThrowBall"], box_full, None)
        game.hook_register(*symbols["ItemUseBall.done"], completed, None)
        try:
            game.tick(350, False)
            press("start", 90)
            for _ in range(15):
                press("a", 90)
            for _ in range(400):
                game.tick(15, False)
                if scenario == "defeat" and state["awards"]:
                    current = bytes(mem[addr("wPartyMon1Exp"):addr("wPartyMon1Exp")+3])
                    if current != state["before"]:
                        state["done"] = True
                if state.get("done"):
                    break
                if state["capture"]:
                    game.button("a", 2)
            else:
                raise AssertionError(("capture timed out", state, hex(regs.PC), read("hLoadedROMBank")))
            after = bytes(mem[addr("wPartyMon1Exp"):addr("wPartyMon1Exp")+3])
            if scenario in ("failed", "box-full", "max", "no-recipient"):
                assert state["awards"] == (1 if scenario == "max" else 0), state
                assert after == state["before"], (state, after)
            else:
                assert state["awards"] == 1, state
                assert int.from_bytes(after, "big") > int.from_bytes(state["before"], "big"), (state, after)
                if scenario == "party":
                    assert read("wPartyCount") == 3
                if scenario == "share":
                    reserve = int.from_bytes(bytes(mem[addr("wPartyMon2Exp"):addr("wPartyMon2Exp")+3]), "big")
                    assert reserve > 100000, (state, reserve)
                    assert reserve == int.from_bytes(after, "big")

            if scenario not in ("defeat", "box-full"):
                assert mem[0, addr("sBagWorking") + 2] == 1, (scenario, "ball not consumed")
            if scenario in ("capture", "max", "no-recipient"):
                assert read("wBoxCount") == state["box_count"] + 1, (scenario, "box placement")
            print(scenario, "passed", state["before"].hex(), after.hex())
            return int.from_bytes(after, "big") - int.from_bytes(state["before"], "big")
        finally:
            game.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    parser.add_argument("sym", type=Path)
    parser.add_argument("save", type=Path)
    args = parser.parse_args()
    results = {}
    for scenario in ("capture", "party", "share", "failed", "box-full", "defeat", "max", "no-recipient"):
        results[scenario] = test(args.rom, args.sym, args.save, scenario)
    assert results["capture"] == results["party"] == results["defeat"]
    assert abs(results["capture"] - 2 * results["share"]) <= 2, results
