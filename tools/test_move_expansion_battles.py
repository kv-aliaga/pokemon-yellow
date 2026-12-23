#!/usr/bin/env python3
"""Exercise expansion moves through the battle engine in PyBoy.

Reports observed execution, not a proof of each effect's correctness.
The input save is never written.
"""
import argparse
import io
import json
from pathlib import Path

from pyboy import PyBoy


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rom", type=Path, default=Path("pokeyellow.gbc"))
    parser.add_argument("--sym", type=Path, default=Path("build/move-expansion/pokeyellow-move-expansion.sym"))
    parser.add_argument("--save", type=Path, default=Path("build/saves/move-expansion-test.sav"))
    parser.add_argument("--report", type=Path, default=Path("build/move-expansion/battle-results.json"))
    parser.add_argument("--controlled", action="store_true", help="Force hits and secondary effects for effect checks")
    parser.add_argument("--capture-dir", type=Path, help="Capture rendered animation frames and audio activity")
    args = parser.parse_args()
    with args.save.open("rb") as save:
        game = PyBoy(str(args.rom), window="null", sound_emulated=bool(args.capture_dir),
                     ram_file=save, symbols=str(args.sym), fast_mode=not bool(args.capture_dir))
        if args.capture_dir:
            game.set_emulation_speed(0)

        def address(name):
            return game.symbol_lookup(name)[1]

        def read(name):
            return game.memory[address(name)]

        def write(name, value):
            game.memory[address(name)] = value

        def word(name):
            at = address(name)
            return (game.memory[at] << 8) | game.memory[at+1]

        def write_word(name, value):
            at = address(name)
            game.memory[at:at+2] = [value >> 8, value & 255]

        def snapshot():
            return {
                "enemy_hp": word("wEnemyMonHP"),
                "player_hp": word("wBattleMonHP"),
                "weather": read("wMoveWeather"),
                "enemy_status": read("wEnemyMonStatus"),
                "player_status": read("wBattleMonStatus"),
                "player_stats": list(game.memory[address("wPlayerMonStatMods"):address("wPlayerMonStatModsEnd")]),
                "enemy_stats": list(game.memory[address("wEnemyMonStatMods"):address("wEnemyMonStatModsEnd")]),
                "player_spikes": read("wPlayerToxicSpikes"),
                "enemy_spikes": read("wEnemyToxicSpikes"),
                "charge": read("wPlayerCharged"),
                "mud_sport": read("wMudSportTurns"),
                "enemy_encore": read("wEnemyEncoreTurns"),
                "enemy_pp": read("wEnemyMonPP"),
                "enemy_flags": read("wEnemyBattleStatus1"),
                "player_flags": read("wPlayerBattleStatus1"),
                "escaped": read("wEscapedFromBattle"),
                "enemy_screens": read("wEnemyBattleStatus3") & 6,
            }

        def hook(name, callback):
            game.hook_register(*game.symbol_lookup(name), callback, None)

        def press(button, frames=30):
            game.button(button, 2)
            game.tick(frames, False)

        game.tick(350, False)
        press("start", 90)
        for _ in range(15):
            press("a", 90)
        assert read("wSaveFileStatus") == 2, "Save did not load"
        state = io.BytesIO()
        game.save_state(state)
        case = {}

        def start(_):
            if case.get("started"):
                return
            case["started"] = True
            write("wCurOpponent", 1)
            write("wCurEnemyLevel", 10)
            at = address("wPartyMon1Moves")
            game.memory[at:at+4] = [case["move"], 0, 0, 0]
            at = address("wPartyMon1PP")
            game.memory[at:at+4] = [20, 0, 0, 0]
            # Call NewBattle through the normal bank switch from a WRAM trampoline.
            bank, target = game.symbol_lookup("NewBattle")
            _, switch = game.symbol_lookup("Bankswitch")
            code = [0x06, bank, 0x21, target & 255, target >> 8,
                    0xcd, switch & 255, switch >> 8, 0xc3, 0x42, 0x02]
            game.memory[0xc100:0xc100+len(code)] = code
            game.register_file.PC = 0xc100

        def execute(_):
            if read("wPlayerMoveNum") != case["move"] or case.get("executed"):
                return
            case["executed"] = True
            write("wOptions", read("wOptions") & 0x7f)  # Enable battle animations.
            write("wEnemySelectedMove", 33)  # Tackle
            # Keep the target alive and remove type immunities for this smoke test.
            write_word("wEnemyMonHP", 1000)
            write_word("wEnemyMonMaxHP", 1000)
            write_word("wEnemyMonDefense", 500)
            write_word("wEnemyMonSpecial", 500)
            # Critical hits recalculate unmodified stats from the level and DVs.
            write("wEnemyMonLevel", 100)
            write_word("wEnemyMonDVs", 0xffff)
            write("wEnemyMonType1", 21)  # Water
            write("wEnemyMonType2", 21)
            if case["move"] in (168, 193):  # Encore and Spite need a previous move.
                write("wEnemyUsedMove", 33)
                at = address("wEnemyMonMoves")
                game.memory[at:at+4] = [33, 0, 0, 0]
                at = address("wEnemyMonPP")
                game.memory[at:at+4] = [35, 0, 0, 0]
            if case["move"] == 169:  # Brick Break must remove both screens.
                write("wEnemyBattleStatus3", read("wEnemyBattleStatus3") | 6)
            if case["move"] == 239:  # Leave room for Draining Kiss to heal.
                write_word("wBattleMonHP", 100)
            case["before"] = snapshot()

        def animation(_):
            if read("hWhoseTurn") == 0 and read("wPlayerMoveNum") == case["move"]:
                case["animation_requested"] = True

        def animation_played(_):
            if read("hWhoseTurn") == 0 and case.get("executed"):
                case.setdefault("animation_ids", []).append(read("wAnimationID"))

        def animation_rendered(_):
            if read("hWhoseTurn") == 0 and case.get("executed"):
                case.setdefault("rendered_ids", []).append(read("wAnimationID"))
                case["animation_audio_window"] = True
                if args.capture_dir and "capture_left" not in case:
                    case["capture_left"] = 180

        def animation_finished(_):
            case["animation_audio_window"] = False

        def sound_effect(_):
            if case.get("animation_audio_window"):
                case.setdefault("animation_sound_ids", []).append(game.register_file.A)

        def damage_applied(_):
            if read("hWhoseTurn") == 0 and case.get("executed"):
                case.setdefault("damage_events", []).append({
                    "damage": word("wDamage"), "hp": word("wEnemyMonHP"),
                })

        def done(_):
            if not case.get("executed") or case.get("done"):
                return
            case["done"] = True
            case["missed"] = bool(read("wMoveMissed"))
            case["after"] = snapshot()
            case["pp_after"] = read("wBattleMonPP")

        hook("OverworldLoop", start)
        hook("ExecutePlayerMove", execute)
        hook("PlaySelectedMoveAnimation", animation)
        hook("MoveAnimation", animation_played)
        hook("PlayAnimation", animation_rendered)
        hook("MoveAnimation.next", animation_finished)
        hook("PlaySound", sound_effect)
        hook("ApplyDamageToEnemyPokemon", damage_applied)
        if args.controlled:
            def return_now(value=None, carry=False):
                regs = game.register_file
                sp = regs.SP
                regs.PC = game.memory[sp] | (game.memory[sp+1] << 8)
                regs.SP = (sp + 2) & 0xffff
                if value is not None:
                    regs.A = value
                regs.F = 0x10 if carry else 0

            def force_hit(_):
                # Skip the random comparison only, retaining immunity checks.
                game.register_file.A = 0
                game.register_file.PC = game.symbol_lookup("MoveHitTest.doAccuracyCheck")[1] + 3

            hook("MoveHitTest.doAccuracyCheck", force_hit)
            hook("RollExpansionSecondary", lambda _: return_now(carry=True))
            random_callers = {
                game.symbol_lookup(name)[1] + 3 for name in (
                    "AttackUpSideMoveEffect.roll", "DefenseUpSideMoveEffect",
                    "AllStatsUpMoveEffect",
                )
            }

            def force_custom_secondary(_):
                sp = game.register_file.SP
                caller = game.memory[sp] | (game.memory[sp+1] << 8)
                if caller in random_callers:
                    return_now(value=0)

            hook("ExpansionRandom", force_custom_secondary)
        # A move may return without visiting ExecutePlayerMoveDone (e.g. a
        # status effect). Observe the two real call returns in the battle loop.
        bank, loop = game.symbol_lookup("MainInBattleLoop")
        end_bank, end = game.symbol_lookup("HandlePoisonBurnLeechSeed")
        _, execute_addr = game.symbol_lookup("ExecutePlayerMove")
        assert bank == end_bank
        rom = args.rom.read_bytes()
        anim_bank, anim_addr = game.symbol_lookup("ExpansionMoveAnimations")
        anim_offset = anim_bank * 0x4000 + anim_addr - 0x4000
        offset = bank * 0x4000 - 0x4000
        call = bytes([0xcd, execute_addr & 255, execute_addr >> 8])
        returns = []
        for at in range(loop, end - 2):
            if rom[offset+at:offset+at+3] == call:
                returns.append(at + 3)
        assert len(returns) == 2, returns
        for at in returns:
            game.hook_register(bank, at, done, None)
        results = []
        for move in range(166, 242):
            case.clear()
            case["move"] = move
            frames = []
            audio_active = 0
            state.seek(0)
            game.load_state(state)
            for _ in range(100):
                if args.capture_dir:
                    game.button("a", 2)
                    for _ in range(30):
                        capturing = case.get("capture_left", 0) > 0
                        game.tick(1, capturing)
                        if capturing:
                            import numpy as np
                            remaining = case["capture_left"]
                            if (180 - remaining) % 12 == 0:
                                frames.append(game.screen.image.copy())
                            samples = game.sound.ndarray.astype("int32")
                            if samples.size and int(samples.max()) != int(samples.min()):
                                audio_active += 1
                            case["capture_left"] -= 1
                else:
                    press("a")
                if case.get("done"):
                    break
            if args.capture_dir and frames:
                from PIL import Image
                args.capture_dir.mkdir(parents=True, exist_ok=True)
                sheet = Image.new("RGB", (160 * 4, 144 * ((len(frames) + 3) // 4)))
                for i, frame in enumerate(frames):
                    sheet.paste(frame, ((i % 4) * 160, (i // 4) * 144))
                sheet.save(args.capture_dir / f"move-{move:03d}.png")
                case["captured_frames"] = len(frames)
                case["audio_activity_frames"] = audio_active
            if args.controlled and case.get("done"):
                before, after = case["before"], case["after"]
                expected_animation = rom[anim_offset + move - 166]
                case["animation_verified"] = expected_animation in case.get("rendered_ids", [])
                case["sound_command_observed"] = bool(case.get("animation_sound_ids"))
                stat_changes = {
                    171: ("player_stats", {0: 8, 1: 8}),
                    174: ("enemy_stats", {0: 5}),
                    183: ("player_stats", {2: 9}),
                    189: ("player_stats", {2: 8, 3: 8}),
                    198: ("player_stats", {1: 9}),
                    202: ("enemy_stats", {3: 5}),
                    211: ("enemy_stats", {2: 5}),
                    214: ("player_stats", {3: 8}),
                    217: ("player_stats", {3: 8}),
                    223: ("player_stats", {0: 8, 2: 8}),
                    230: ("player_stats", {3: 9}),
                    234: ("enemy_stats", {3: 5}),
                    237: ("enemy_stats", {0: 5}),
                    241: ("enemy_stats", {0: 6}),
                }
                if move in stat_changes:
                    field, values = stat_changes[move]
                    case["effect_verified"] = all(after[field][i] == v for i, v in values.items())
                elif move in (177, 180, 186, 208, 220, 205, 168, 193):
                    field, value = {
                        177: ("enemy_spikes", 1), 180: ("mud_sport", 5),
                        186: ("weather", 2), 208: ("weather", 1), 220: ("weather", 3),
                        205: ("enemy_status", 16), 168: ("enemy_encore", 3),
                        193: ("enemy_pp", 31),
                    }[move]
                    case["effect_verified"] = after[field] == value
                else:
                    case["effect_verified"] = after["enemy_hp"] < before["enemy_hp"]
                    if move == 169:
                        case["effect_verified"] &= after["enemy_screens"] == 0
                    if move == 184:
                        case["effect_verified"] &= len(case.get("damage_events", [])) >= 2
                    if move == 226:
                        case["effect_verified"] &= bool(after["player_flags"] & 2)
                    if move == 227:
                        case["effect_verified"] &= bool(after["escaped"])
                    if move == 239:
                        damage = case.get("damage_events", [{}])[-1].get("damage", 0)
                        healing = after["player_hp"] - before["player_hp"]
                        case["effect_verified"] &= healing == damage - damage // 4 and healing > 0
                    secondary = {
                        166: ("enemy_stats", {1: 6}), 175: ("enemy_status", 8),
                        176: ("enemy_status", 8), 178: ("enemy_stats", {3: 6}),
                        179: ("enemy_stats", {2: 6}), 181: ("enemy_stats", {2: 6}),
                        188: ("enemy_stats", {3: 6}), 191: ("enemy_stats", {3: 6}),
                        195: ("player_stats", {0: 8, 1: 8, 2: 8, 3: 8}),
                        196: ("enemy_flags", 8), 197: ("enemy_stats", {3: 6}),
                        199: ("player_stats", {0: 8}), 200: ("player_stats", {1: 8}),
                        201: ("player_stats", {0: 8}), 203: ("enemy_status", 16),
                        204: ("enemy_status", 16), 207: ("enemy_status", 16),
                        210: ("enemy_stats", {3: 6}), 212: ("enemy_status", 64),
                        213: ("enemy_status", 64), 215: ("enemy_flags", 8),
                        216: ("enemy_flags", 8), 219: ("enemy_stats", {2: 6}),
                        224: ("enemy_status", 64), 225: ("enemy_flags", 8),
                        228: ("enemy_stats", {1: 6}), 229: ("enemy_flags", 8),
                        235: ("enemy_stats", {0: 6}), 240: ("enemy_stats", {3: 6}),
                    }
                    if move in secondary:
                        field, expected = secondary[move]
                        observed = after[field]
                        if isinstance(expected, dict):
                            ok = all(observed[i] == v for i, v in expected.items())
                        elif field == "enemy_flags":
                            ok = bool(observed & expected)
                        else:
                            ok = observed == expected
                        case["effect_verified"] &= ok
                    if move in (203, 212):
                        case["effect_verified"] &= bool(after["enemy_flags"] & 8)
            results.append(dict(case))
            print(move, "completed" if case.get("done") else "inconclusive", flush=True)
        if args.controlled:
            # Exercise the actual replacement selector with fainted and active slots.
            selection = {}
            def select_args(_):
                regs = game.register_file
                regs.B = 4
                regs.D = 1
                hp = address("wPartyMon1HP")
                regs.HL = hp

            def selected(_):
                selection["index"] = game.register_file.E

            def no_selection(_):
                selection["index"] = None

            hook("ExpansionForceSwitch_.choose", select_args)
            hook("ExpansionForceSwitch_.found", selected)
            hook("ExpansionForceSwitch_.none", no_selection)
            bank, target = game.symbol_lookup("ExpansionForceSwitch_.choose")
            _, switch = game.symbol_lookup("Bankswitch")
            trampoline = [0x06, bank, 0x21, target & 255, target >> 8,
                          0xcd, switch & 255, switch >> 8, 0xc3, 0x10, 0xc1]
            def run_selector(hps):
                for i, hp in enumerate(hps, 1):
                    write_word(f"wPartyMon{i}HP", hp)
                selection.clear()
                game.memory[0xc100:0xc100+len(trampoline)] = trampoline
                game.memory[0xc110:0xc113] = [0xc3, 0x10, 0xc1]
                game.register_file.PC = 0xc100
                for _ in range(10):
                    game.tick(1, False)
                    if "index" in selection:
                        return selection["index"]
                raise AssertionError("Replacement selector did not return")

            observed = {run_selector([10, 10, 0, 10]) for _ in range(32)}
            assert observed == {0, 3}, observed
            assert run_selector([0, 10, 0, 0]) is None
        game.stop(save=False)
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(results, indent=2) + "\n")
        print(f"Report: {args.report}")
        if args.controlled and any(
            not r.get("effect_verified") or not r.get("animation_verified")
            or not r.get("sound_command_observed") or r.get("pp_after") != 19
            for r in results
        ):
            raise SystemExit("Some controlled checks failed; inspect the report.")


if __name__ == "__main__":
    main()
