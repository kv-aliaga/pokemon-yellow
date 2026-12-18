#!/usr/bin/env python3
"""Exercise Pikachu following in PyBoy using a disposable copy of a root save.

The blocked-consumer case suppresses the follower's pause-resume routine after
Pewter's Jigglypuff event. This fault injection keeps the producer running and
makes saturation deterministic. Normal following is tested without injection.
"""
import argparse
from pathlib import Path

from pyboy import PyBoy


def symbols(path):
    result = {}
    for line in path.read_text().splitlines():
        if not line or line.startswith(";") or ":" not in line.split()[0]:
            continue
        address, name = line.split(maxsplit=1)
        bank, address = address.split(":")
        result[name.strip()] = (int(bank, 16), int(address, 16))
    return result


def scenario_save(path, sym):
    data = bytearray(path.read_bytes())
    start = 0x2000 + sym["sGameData"][1] - 0xa000
    end = 0x2000 + sym["sMainDataCheckSum"][1] - 0xa000
    assert ((~sum(data[start:end])) & 255) == data[end], "Invalid source save"
    main = 0x2000 + sym["sMainData"][1] - 0xa000
    wmain = sym["wMainDataStart"][1]
    for name, value in [("wCurMap", 0x3a), ("wXCoord", 2), ("wYCoord", 4), ("wLastMap", 2)]:
        data[main + sym[name][1] - wmain] = value
    data[end] = (~sum(data[start:end])) & 255
    return bytes(data)


def verify_reload(rom, sym, data, expected_party, expected_position):
    import io
    p = PyBoy(str(rom), ram_file=io.BytesIO(data), window="null", sound_emulated=False)
    p.set_emulation_speed(0)
    seen = set()
    for name in ("MainMenu", "DisplayContinueGameInfo", "OverworldLoop"):
        bank, address = sym[name]
        p.hook_register(bank, address, lambda context: seen.add(context), name)

    def tick(n):
        for _ in range(n):
            p.tick()

    def press(key):
        p.button_press(key)
        tick(2)
        p.button_release(key)
        tick(12)

    def wait(name):
        for _ in range(3000):
            if name in seen:
                return
            p.tick()
        raise AssertionError(f"Reload timed out waiting for {name}")

    try:
        for _ in range(20):
            tick(120)
            if "MainMenu" in seen:
                break
            press("start")
        wait("MainMenu")
        tick(180)
        press("a")
        wait("DisplayContinueGameInfo")
        tick(90)
        press("a")
        wait("OverworldLoop")
        actual_position = tuple(p.memory[sym[name][1]] for name in ("wCurMap", "wXCoord", "wYCoord"))
        assert actual_position == expected_position, "Reloaded position differs"
        start, end = sym["wPartyDataStart"][1], sym["wPartyDataEnd"][1]
        assert bytes(p.memory[start:end]) == expected_party, "Reloaded party differs"
        print("Reloaded position and party valid")
    finally:
        p.stop(save=False)


def run(rom, sym, save):
    import io
    initial_save = scenario_save(save, sym)
    p = PyBoy(str(rom), ram_file=io.BytesIO(initial_save),
              window="null", sound_emulated=False)
    p.set_emulation_speed(0)
    seen = set()
    counts = {}
    stopped = False
    stress = False
    pending = None
    violations = []
    max_size = -1
    append_calls = 0

    def mark(name):
        seen.add(name)
        counts[name] = counts.get(name, 0) + 1

    def skip_resume(_):
        if stress:
            sp = p.register_file.SP
            p.register_file.PC = p.memory[sp] | (p.memory[sp + 1] << 8)
            p.register_file.SP = sp + 2

    size = sym["wPikachuFollowCommandBufferSize"][1]
    end = sym["wExpressionNumber"][1]

    def on_append(_):
        nonlocal pending, max_size, append_calls
        if stress:
            append_calls += 1
            value = p.memory[size]
            max_size = max(max_size, value if value != 255 else -1)
            if value >= 15 and value != 255:
                pending = bytes(p.memory[end:end + 8])

    def after_queue(_):
        nonlocal pending
        if pending is not None:
            if bytes(p.memory[end:end + 8]) != pending:
                violations.append("adjacent WRAM changed during append")
            pending = None

    def hook(name, callback, context=None):
        bank, address = sym[name]
        p.hook_register(bank, address, callback, context)

    for name in ["MainMenu", "DisplayContinueGameInfo", "OverworldLoop", "PewterJigglypuff"]:
        hook(name, mark, name)
    hook("PikachuResumeFollowAfterPause", skip_resume)
    hook("AppendPikachuFollowCommandToBuffer", on_append)

    # Find the return from each queue append in the assembled ROM.
    bank, entry = sym["QueuePikachuFollowCommand"]
    _, append = sym["AppendPikachuFollowCommandToBuffer"]
    data = rom.read_bytes()
    offset = bank * 0x4000 + entry - 0x4000
    code = data[offset:offset + 48]
    needle = bytes([0xcd, append & 255, append >> 8])
    positions = [i for i in range(len(code) - 2) if code[i:i+3] == needle]
    assert len(positions) == 2, "Queue append call sites changed"
    for pos in positions:
        p.hook_register(bank, entry + pos + 3, after_queue, None)

    def tick(n):
        for _ in range(n):
            p.tick()

    def press(key, frames=2):
        p.button_press(key)
        tick(frames)
        p.button_release(key)
        tick(12)

    def wait_for(name, limit=3000):
        for _ in range(limit):
            if name in seen:
                return
            p.tick()
        raise AssertionError(f"Timed out waiting for {name}")

    try:
        for _ in range(20):
            tick(120)
            if "MainMenu" in seen:
                break
            press("start")
        wait_for("MainMenu")
        tick(180)
        press("a")
        wait_for("DisplayContinueGameInfo")
        tick(90)
        press("a")
        wait_for("OverworldLoop")
        tick(60)
        assert p.memory[sym["wCurMap"][1]] == 0x3a
        press("left", 8)
        tick(20)
        press("up", 8)
        tick(20)
        press("a")
        wait_for("PewterJigglypuff")
        tick(1200)
        for _ in range(20):
            old = counts.get("OverworldLoop", 0)
            press("a")
            tick(60)
            if counts.get("OverworldLoop", 0) > old + 10:
                break
        else:
            raise AssertionError("Jigglypuff dialogue did not finish")
        assert p.memory[sym["wPikachuOverworldStateFlags"][1]] & 2
        print("Jigglypuff event completed; follower paused")

        # Force the paused follower to leave its queue unconsumed.
        stress = True
        import random
        rng = random.Random(18)
        directions = {"up": (0, -1), "down": (0, 1),
                      "left": (-1, 0), "right": (1, 0)}
        last = None
        for _ in range(100):
            x = p.memory[sym["wXCoord"][1]]
            y = p.memory[sym["wYCoord"][1]]
            choices = [key for key, (dx, dy) in directions.items()
                       if 1 <= x + dx <= 12 and 2 <= y + dy <= 6]
            rng.shuffle(choices)
            if last in choices:
                choices.remove(last)
                choices.append(last)
            for key in choices:
                press(key, 8)
                tick(16)
                if (x, y) != (p.memory[sym["wXCoord"][1]],
                              p.memory[sym["wYCoord"][1]]):
                    last = {"up": "down", "down": "up",
                            "left": "right", "right": "left"}[key]
                    break
            if violations or max_size >= 15:
                break
        print(f"Stress: append calls={append_calls}, maximum index={max_size}, "
              f"adjacent violations={len(violations)}")
        assert max_size >= 15, "Stress never reached the buffer boundary"
        assert not violations, violations
        stress = False
        # Release the Jigglypuff pause and let the real follower consume the queue.
        flags = sym["wPikachuOverworldStateFlags"][1]
        p.memory[flags] &= ~2

        def distance():
            px = p.memory[sym["wXCoord"][1]] + 4
            py = p.memory[sym["wYCoord"][1]] + 4
            qx = p.memory[sym["wSpritePikachuStateData2MapX"][1]]
            qy = p.memory[sym["wSpritePikachuStateData2MapY"][1]]
            return abs(px - qx) + abs(py - qy)

        tick(300)
        print("After release: follower distance =", distance(), "index =", p.memory[size])
        assert distance() <= 1, "Follower did not return to the player"
        initial = (p.memory[sym["wXCoord"][1]], p.memory[sym["wYCoord"][1]])
        moved = False
        for key in ["down", "up"] * 3:
            before = (p.memory[sym["wXCoord"][1]], p.memory[sym["wYCoord"][1]])
            pika_before = (p.memory[sym["wSpritePikachuStateData2MapX"][1]], p.memory[sym["wSpritePikachuStateData2MapY"][1]])
            press(key, 8)
            tick(24)
            after = (p.memory[sym["wXCoord"][1]], p.memory[sym["wYCoord"][1]])
            if before != after:
                tick(60)
                moved = True
                pika_after = (p.memory[sym["wSpritePikachuStateData2MapX"][1]], p.memory[sym["wSpritePikachuStateData2MapY"][1]])
                assert pika_before != pika_after, "Follower did not move"
                assert distance() <= 3, "Normal following did not track the player"
        assert moved, f"No movement from {initial}"
        print("Normal following and recovery passed")
        party_start = sym["wPartyDataStart"][1]
        party_end = sym["wPartyDataEnd"][1]
        expected_party = bytes(p.memory[party_start:party_end])
        expected_position = tuple(p.memory[sym[name][1]] for name in ("wCurMap", "wXCoord", "wYCoord"))
        hook("StartMenu_SaveReset", mark, "StartMenu_SaveReset")
        hook("SaveGameData", mark, "SaveGameData")
        press("start")
        tick(60)
        for _ in range(4):
            press("down")
        press("a")
        wait_for("StartMenu_SaveReset")
        for _ in range(30):
            if "SaveGameData" in seen:
                break
            press("a", 4)
            tick(60)
        assert "SaveGameData" in seen, "In-game save did not run"
        tick(300)
        for _ in range(5):
            press("a")
            tick(60)
        print("In-game save completed")
        output = io.BytesIO()
        p.stop(save=True, ram_file=output)
        stopped = True
        data = output.getvalue()
        start = 0x2000 + sym["sGameData"][1] - 0xa000
        end = 0x2000 + sym["sMainDataCheckSum"][1] - 0xa000
        assert ((~sum(data[start:end])) & 255) == data[end], "Saved checksum invalid"
        party_offset = 0x2000 + sym["sPartyData"][1] - 0xa000
        assert data[party_offset:party_offset + len(expected_party)] == expected_party, "Saved party differs"
        main_offset = 0x2000 + sym["sMainData"][1] - 0xa000
        saved_position = tuple(data[main_offset + sym[name][1] - sym["wMainDataStart"][1]]
                               for name in ("wCurMap", "wXCoord", "wYCoord"))
        assert saved_position == expected_position, "Saved position differs"
        print("In-game save checksum, party and position valid")
        verify_reload(rom, sym, data, expected_party, expected_position)
        print("PASS")
    finally:
        if not stopped:
            p.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rom", type=Path, default=Path("pokeyellow.gbc"))
    parser.add_argument("--sym", type=Path, default=Path("pokeyellow.sym"))
    parser.add_argument("--save", type=Path, default=Path("pokeyellow.sav"))
    args = parser.parse_args()
    run(args.rom, symbols(args.sym), args.save)
