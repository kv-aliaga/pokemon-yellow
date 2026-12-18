"""Controlled Pokémon Tower 5F follower timing probe (PyBoy 2.9)."""
import argparse
import hashlib
import io
from pathlib import Path
from pyboy import PyBoy


def symbols(path):
    result = {}
    for line in path.read_text().splitlines():
        if not line or line.startswith(";") or ":" not in line.split()[0]:
            continue
        address, name = line.split(maxsplit=1)
        bank, address = address.split(":")
        result[name.strip()] = int(bank, 16), int(address, 16)
    return result


def run(rom, sym, save, run_button):
    s = symbols(sym)
    data = bytearray(save.read_bytes())
    def offset(name):
        return 0x2000 + s[name][1] - 0xa000
    start, end = offset("sGameData"), offset("sMainDataCheckSum")
    assert (~sum(data[start:end]) & 255) == data[end]
    assert data[offset("sPartyData") + 1] == 0x54
    main, wmain = offset("sMainData"), s["wMainDataStart"][1]
    x, y = 10, 7
    for name, value in (("wCurMap", 0x92), ("wXCoord", x), ("wYCoord", y),
                        ("wXBlockCoord", x & 1), ("wYBlockCoord", y & 1),
                        ("wLastMap", 0x8e), ("wDestinationWarpID", 255)):
        data[main + s[name][1] - wmain] = value
    pointer = s["wOverworldMap"][1] + 7 + 10 + 16 * (y >> 1) + (x >> 1)
    i = main + s["wCurrentTileBlockMapViewPointer"][1] - wmain
    data[i:i+2] = pointer.to_bytes(2, "little")
    i = offset("sPartyData") + s["wPartyMon1HP"][1] - s["wPartyDataStart"][1]
    data[i:i+2] = bytes(2)
    data[end] = ~sum(data[start:end]) & 255
    p = PyBoy(str(rom), ram_file=io.BytesIO(data), window="null", sound_emulated=False)
    p.set_emulation_speed(0)
    seen = set()
    def read(name):
        return p.memory[s[name][1]]
    def pos():
        return tuple(read(n) for n in ("wXCoord", "wYCoord",
                                       "wSpritePikachuStateData2MapX",
                                       "wSpritePikachuStateData2MapY"))
    def hook(name):
        p.hook_register(*s[name], lambda _: seen.add(name), None)
    for name in ("MainMenu", "DisplayContinueGameInfo", "OverworldLoop", "HealParty",
                 "PikachuMovementState_FastFollow", "PikachuMovementState_NormalFollow"):
        hook(name)
    def tick(n):
        p.tick(n, render=False)
    def press(key, frames=3):
        p.button(key, frames)
        tick(frames + 15)
    try:
        tick(700)
        for _ in range(20):
            if "MainMenu" in seen:
                break
            press("start")
            tick(100)
        assert "MainMenu" in seen
        tick(100)
        press("a")
        tick(100)
        assert "DisplayContinueGameInfo" in seen
        tick(100)
        press("a")
        tick(300)
        assert pos()[:2] == (10, 7)
        assert bytes(p.memory[s["wPartyMon1HP"][1]:s["wPartyMon1HP"][1]+2]) == bytes(2)
        for _ in range(30):
            if "HealParty" in seen:
                break
            press("down", 8)
            tick(30)
        assert "HealParty" in seen and pos()[:2] == (10, 8)
        assert int.from_bytes(bytes(p.memory[s["wPartyMon1HP"][1]:s["wPartyMon1HP"][1]+2]), "big") > 0
        # Wait for the healing text to close and overworld input to resume.
        # Hooking a second OverworldLoop count distinguishes that from the
        # initial overworld state.
        loops = []
        p.hook_deregister(*s["OverworldLoop"])
        p.hook_register(*s["OverworldLoop"], lambda _: loops.append(1), None)
        for _ in range(40):
            if len(loops) > 10:
                break
            press("a")
            tick(45)
        assert len(loops) > 10
        if run_button:
            p.button_press("b")
        p.button_press("down")
        previous = pos()
        transitions = []
        for frame in range(65):
            tick(1)
            current = pos()
            if current != previous:
                transitions.append((frame, current))
                previous = current
        p.button_release("down")
        if run_button:
            p.button_release("b")
        assert any(v[:2] == (10, 9) for _, v in transitions), transitions
        assert any(v[:2] == (10, 10) for _, v in transitions), transitions
        assert any(v[3] == 13 for _, v in transitions), transitions
        assert ("PikachuMovementState_FastFollow" if run_button else
                "PikachuMovementState_NormalFollow") in seen
        print("ROM SHA256", hashlib.sha256(rom.read_bytes()).hexdigest())
        print("B held:", run_button, "frame/position transitions:", transitions)
    finally:
        p.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rom", type=Path, default=Path("pokeyellow.gbc"))
    parser.add_argument("--sym", type=Path, default=Path("pokeyellow.sym"))
    parser.add_argument("--save", type=Path, default=Path("pokeyellow.sav"))
    args = parser.parse_args()
    for running in (False, True):
        run(args.rom, args.sym, args.save, running)
