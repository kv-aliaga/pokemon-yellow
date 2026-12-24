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

        state = {"started": False, "capture": False, "awards": 0}
        rom_data = rom.read_bytes()
        dex_bank, dex_address = symbols["PokedexOrder"]
        dex_offset = dex_bank * 0x4000 + dex_address - 0x4000

        def dex_bit(name, dex):
            index = dex - 1
            return bool(mem[addr(name) + index // 8] & (1 << (index % 8)))

        def start(_):
            if state["started"]:
                if state.get("done") and read("wIsInBattle") == 0:
                    state["world"] = True
                return
            state["started"] = True
            write("wCurOpponent", 0xc9 if scenario == "trainer" else 1)
            if scenario == "trainer":
                write("wTrainerNo", 1)
            write("wCurEnemyLevel", 10)

        def menu(_):
            if state["capture"]:
                if state.get("done") or state.get("box_full") or state.get("refused"):
                    state["continued"] = True
                return
            state["capture"] = True
            state["species"] = read("wEnemyMonSpecies2")
            state["dex"] = rom_data[dex_offset + state["species"] - 1]
            dex_index = state["dex"] - 1
            owned = addr("wPokedexOwned") + dex_index // 8
            mem[owned] = mem[owned] & ~(1 << (dex_index % 8))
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
            state["box_first"] = mem[addr("wBoxSpecies")]
            state["flags"] = read("wPartyGainExpFlags")
            state["levels"] = [read(f"wPartyMon{i}Level") for i in range(1, 7)]
            state["item"] = read("wCurItem")
            if scenario == "defeat":
                return
            ball = 4 if scenario == "failed" else 1
            bag = addr("sBagWorking")
            mem[0, bag:bag+4] = [1, ball, 2, 255]
            write("wNumBagItems", 1)

        def skip(_):
            if not state["capture"]:
                return
            sp = regs.SP
            regs.PC = mem[sp] | mem[sp+1] << 8
            regs.SP = (sp + 2) & 65535

        def award(_):
            state["awards"] += 1
            if scenario == "defeat":
                state["done"] = True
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
            state["box_full"] = True

        def trainer_refusal(_):
            state["refused"] = True

        def special_ball(_):
            if scenario == "special":
                write("wBattleType", 4)  # Pikachu's scripted capture tutorial

        def defeat_move(_):
            hp = addr("wEnemyMonHP")
            mem[hp:hp+2] = [0, 0]

        game.hook_register(*symbols["ItemUseBall.setAnimData"], force_failure, None)
        game.hook_register(*symbols["BoxFullCannotThrowBall"], box_full, None)
        game.hook_register(*symbols["ThrowBallAtTrainerMon"], trainer_refusal, None)
        game.hook_register(*symbols["ItemUseBall"], special_ball, None)
        game.hook_register(*symbols["ItemUseBall.done"], completed, None)
        if scenario == "defeat":
            game.hook_register(*symbols["ExecutePlayerMove"], defeat_move, None)
        try:
            game.tick(350, False)
            press("start", 90)
            for _ in range(100):
                if state["capture"]:
                    break
                press("a", 30)
            assert state["capture"], state
            if scenario != "defeat":
                press("down")
                press("a", 60)
                press("a", 60)
            for _ in range(400):
                game.tick(15, False)
                if scenario == "defeat" and state["awards"]:
                    current = bytes(mem[addr("wPartyMon1Exp"):addr("wPartyMon1Exp")+3])
                    if current != state["before"]:
                        state["done"] = True
                if (state.get("world") or
                    scenario in ("failed", "box-full", "trainer") and state.get("continued")):
                    break
                if state["capture"]:
                    game.button("b" if state.get("box_full") else "a", 2)
            else:
                raise AssertionError(("capture timed out", state, hex(regs.PC), read("hLoadedROMBank")))
            after = bytes(mem[addr("wPartyMon1Exp"):addr("wPartyMon1Exp")+3])
            if scenario == "trainer":
                assert state.get("refused") and state["continued"]
                assert state["awards"] == 0 and after == state["before"]
                assert read("wIsInBattle") == 2
                assert mem[0, addr("sBagWorking") + 2] == 1
                print("trainer refusal passed")
                return 0
            if scenario == "special":
                assert state["world"] and state["awards"] == 0
                assert after == state["before"]
                assert read("wIsInBattle") == 0
                assert read("wPartyCount") == state["count"]
                assert read("wBoxCount") == state["box_count"]
                assert mem[0, addr("sBagWorking") + 2] == 2
                print("scripted capture passed")
                return 0
            if scenario in ("failed", "box-full"):
                assert state["continued"] and read("wIsInBattle") == 1
                assert read("wCapturedMonSpecies") == 0
            else:
                assert state["world"] and read("wIsInBattle") == 0
                assert read("wCapturedMonSpecies") == 0
                assert read("wBattleResult") == (0 if scenario == "defeat" else 2)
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
            if scenario in ("capture", "party", "share", "max", "no-recipient"):
                assert dex_bit("wPokedexOwned", state["dex"]), (scenario, "owned")
                assert dex_bit("wPokedexSeen", state["dex"]), (scenario, "seen")
                if scenario in ("party", "share"):
                    assert mem[addr("wPartySpecies") + state["count"]] == state["species"]
                else:
                    box_species = addr("wBoxSpecies")
                    assert mem[box_species] == state["species"]
                    if state["box_count"]:
                        assert mem[box_species + 1] == state["box_first"]
            elif scenario in ("failed", "box-full"):
                assert not dex_bit("wPokedexOwned", state["dex"]), (scenario, "unexpected ownership")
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
    for scenario in ("capture", "party", "share", "failed", "box-full", "defeat",
                     "max", "no-recipient", "special", "trainer"):
        results[scenario] = test(args.rom, args.sym, args.save, scenario)
    assert results["capture"] == results["party"] == results["defeat"]
    assert abs(results["capture"] - 2 * results["share"]) <= 2, results
