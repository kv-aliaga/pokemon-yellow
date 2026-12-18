"""Exercise Counter in complete Yellow battles using PyBoy 2.9.

Run from the repository root after building:
    python tools/test_counter_battle_flow.py pokeyellow
    python tools/test_counter_battle_flow.py pokeyellow_debug

A disposable save copy starts a wild battle through InitBattle. The harness
sets moves, speeds and HP at turn boundaries for deterministic scenarios.
The switch uses the actual battle menus. Sleep, accuracy and stale RAM are
controlled where needed to expose the old shared-damage behavior.
"""
import argparse
import io
from pathlib import Path

from pyboy import PyBoy

from test_type_effectiveness import symbols_from

TACKLE = 0x21
GROWL = 0x2d
HYPER_BEAM = 0x3f
COUNTER = 0x44
SEISMIC_TOSS = 0x45
EMBER = 0x34


def run_case(stem, case):
    symbols = symbols_from(Path(stem + ".sym"))
    save = Path("pokeyellow.sav").read_bytes()
    boy = PyBoy(stem + ".gbc", ram_file=io.BytesIO(save),
                window="null", sound_emulated=False)
    boy.set_emulation_speed(0)
    memory, registers = boy.memory, boy.register_file
    turns, hits, attempts, switches = [], [], [], []
    forced_misses = []
    started = False

    def address(name):
        return symbols[name][1]

    def read(name):
        return memory[address(name)]

    def write(name, value):
        memory[address(name)] = value

    def word(name, value):
        a = address(name)
        memory[a:a + 2] = [value >> 8, value & 255]

    def array(name, values):
        a = address(name)
        memory[a:a + len(values)] = values

    def hook(name, callback):
        boy.hook_register(*symbols[name], callback, None)

    def start(_):
        nonlocal started
        if started:
            return
        started = True
        first = COUNTER if case in ("eligible", "fixed", "special", "miss", "status", "new_battle", "high") else TACKLE
        array("wPartyMon1Moves", [first, TACKLE, 0, 0])
        array("wPartyMon1PP", [20, 35, 0, 0])
        if case == "new_battle":
            # Model the RAM left by an earlier battle before initialization.
            word("wDamage", 50)
            write("wEnemyMovePower", 35)
            write("wEnemyMoveType", 0)
        write("wCurOpponent", 0x15)
        write("wCurEnemyLevel", 30)
        bank, pc = symbols["InitBattle"]
        memory[0x2000] = bank
        write("hLoadedROMBank", bank)
        registers.SP = (registers.SP - 2) & 65535
        memory[registers.SP] = 0xfe
        memory[registers.SP + 1] = 0xca
        memory[0xcafe:0xcb01] = [0xc3, 0xfe, 0xca]
        registers.PC = pc

    def turn(_):
        turns.append(1)
        number = len(turns)
        enemy = {"status": GROWL, "high": HYPER_BEAM, "fixed": SEISMIC_TOSS,
                 "special": EMBER, "enemy_counter": COUNTER}.get(case, TACKLE)
        if case == "switch" and number >= 3:
            enemy = COUNTER
            write("wEnemyMonStatus", 0)
        array("wEnemyMonMoves", [enemy] * 4)
        array("wEnemyMonPP", [35] * 4)
        player = TACKLE if case in ("own", "switch", "ordinary", "enemy_counter") else COUNTER
        if case == "own" and number >= 3:
            player = COUNTER
        array("wBattleMonMoves", [player, TACKLE, 0, 0])
        array("wBattleMonPP", [20, 35, 0, 0])
        enemy_first = case in ("eligible", "fixed", "special", "miss", "status", "new_battle", "high") or number == 1
        word("wEnemyMonSpeed", 512 if enemy_first else 1)
        word("wBattleMonSpeed", 1 if enemy_first else 512)
        word("wEnemyMonHP", 999)
        word("wBattleMonHP", 999)
        # X Accuracy makes successful hits deterministic; miss overrides accuracy.
        write("wEnemyBattleStatus2", read("wEnemyBattleStatus2") | 1)
        write("wPlayerBattleStatus2", read("wPlayerBattleStatus2") | 1)
        if case == "high":
            word("wEnemyMonHP", 3000)
            word("wEnemyMonMaxHP", 3000)
            word("wBattleMonMaxHP", 999)
            word("wEnemyMonAttack", 700)
            word("wBattleMonDefense", 20)
            write("wEnemyMonLevel", 80)

    def enemy_move(_):
        if case == "new_battle" or (case in ("own", "switch") and len(turns) == 2):
            write("wEnemyMonStatus", 7)

    def hit_test(_):
        if case == "miss" and read("hWhoseTurn") == 1:
            forced_misses.append(len(turns))
            write("wEnemyBattleStatus2", read("wEnemyBattleStatus2") & ~1)
            write("wEnemyMoveAccuracy", 0)

    def counter(_):
        if case == "high":
            # Keep the high-damage fixture independent of critical-hit RNG.
            write("wCriticalHitOrOHKO", 0)
        side = read("hWhoseTurn")
        move = read("wEnemyMoveNum" if side else "wPlayerMoveNum")
        if move == COUNTER:
            attempts.append((len(turns), side))

    def damage(side):
        def observe(_):
            move = read("wEnemyMoveNum" if side else "wPlayerMoveNum")
            a = address("wDamage")
            hits.append((len(turns), side, move, (memory[a] << 8) | memory[a + 1]))
        return observe

    hook("OverworldLoopLessDelay", start)
    hook("MainInBattleLoop", turn)
    hook("ExecuteEnemyMove", enemy_move)
    hook("MoveHitTest", hit_test)
    hook("HandleCounterMove", counter)
    hook("ApplyDamageToPlayerPokemon", damage(1))
    hook("ApplyDamageToEnemyPokemon", damage(0))
    hook("SwitchPlayerMon", lambda _: switches.append(len(turns)))

    limit = 4 if case in ("switch", "own") else 2
    switched = False
    try:
        boy.tick(700, render=False)
        for _ in range(180):
            if case == "switch" and len(turns) == 3 and not switched:
                switched = True
                for key in ("right", "a", "down", "a", "a"):
                    boy.button(key, 3)
                    boy.tick(45, render=False)
            else:
                boy.button("a", 3)
                boy.tick(60, render=False)
            if len(turns) >= limit:
                break
        assert started and len(turns) >= limit, (case, "battle stalled", turns, hits)
        if case in ("eligible", "fixed", "high", "enemy_counter"):
            incoming_side = 0 if case == "enemy_counter" else 1
            incoming = [d for t, side, move, d in hits if t == 1 and side == incoming_side]
            returned = [d for t, side, move, d in hits if t == 1 and side != incoming_side and move == COUNTER]
            assert len(incoming) == len(returned) == 1, (case, hits, attempts)
            assert returned[0] == min(incoming[0] * 2, 65535), (case, hits)
            if case == "high":
                assert incoming[0] > 255, (case, hits)
        elif case in ("own", "switch", "miss", "status", "special", "new_battle"):
            target = 3 if case in ("own", "switch") else 1
            side = 1 if case == "switch" else 0
            assert (target, side) in attempts, (case, attempts, hits)
            assert not [h for h in hits if h[0] == target and h[2] == COUNTER], (case, hits)
            if case in ("own", "switch"):
                assert any(t == 2 and side == 0 and move == TACKLE and d > 0
                           for t, side, move, d in hits), (case, hits)
            if case == "miss":
                assert forced_misses == [1], (case, forced_misses)
            if case == "status":
                assert not hits, hits
            if case == "special":
                assert any(t == 1 and side == 1 and move == EMBER and d > 0
                           for t, side, move, d in hits), hits
            if case == "switch":
                assert 3 in switches, (case, switches)
        elif case == "ordinary":
            assert any(side == 0 and move == TACKLE and d > 0 for _, side, move, d in hits), hits
            assert any(side == 1 and move == TACKLE and d > 0 for _, side, move, d in hits), hits
        print(f"PASS {case}: hits={hits}, Counter attempts={attempts}, switches={switches}")
    finally:
        boy.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stem", nargs="?", default="pokeyellow")
    parser.add_argument("--case", choices=("eligible", "fixed", "special", "enemy_counter", "own", "switch", "miss", "status",
                                           "new_battle", "ordinary", "high"))
    args = parser.parse_args()
    for name in ([args.case] if args.case else
                 ("eligible", "fixed", "special", "enemy_counter", "own", "switch", "miss", "status", "new_battle", "ordinary", "high")):
        run_case(args.stem, name)
