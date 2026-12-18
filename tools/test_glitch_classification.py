"""Controlled PyBoy probes for the #20 Oak and Cinnabar classifications."""
import argparse
import hashlib
import io
from pathlib import Path

from pyboy import PyBoy
from test_pikachu_tower import symbols

OAKS_LAB_NOOP = 21  # SCRIPT_OAKSLAB_NOOP in scripts/OaksLab.asm
SHORE_TILE = 0x32
WATER_TILE = 0x14
ROUTE_20_WATER_RATE = 5


def run(rom, sym, save, scenario):
    s = symbols(sym)
    data = bytearray(save.read_bytes())

    def offset(name):
        return 0x2000 + s[name][1] - 0xa000

    def main(name):
        return offset("sMainData") + s[name][1] - s["wMainDataStart"][1]

    start, end = offset("sGameData"), offset("sMainDataCheckSum")
    assert (~sum(data[start:end]) & 255) == data[end]
    oak = scenario in ("one", "two")
    x, y, width, map_id = (5, 3, 5, 0x28) if oak else (int(scenario), 6, 50, 0x1f)
    for name, value in (("wCurMap", map_id), ("wXCoord", x), ("wYCoord", y),
                        ("wXBlockCoord", x & 1), ("wYBlockCoord", y & 1),
                        ("wDestinationWarpID", 255)):
        data[main(name)] = value
    pointer = s["wOverworldMap"][1] + 7 + width + (width + 6) * (y >> 1) + (x >> 1)
    i = main("wCurrentTileBlockMapViewPointer")
    data[i:i+2] = pointer.to_bytes(2, "little")
    if oak:
        i = main("wPokedexOwned")
        data[i:i+19] = bytes([1 if scenario == "one" else 3]) + bytes(18)
        # EVENT_PALLET_AFTER_GETTING_POKEBALLS is bit 6.
        data[main("wEventFlags")] &= ~(1 << 6)
        # Keep the lab's completed script from starting its introductory cutscene.
        data[main("wOaksLabCurScript")] = OAKS_LAB_NOOP
    else:
        data[main("wWalkBikeSurfState")] = 2
    data[end] = ~sum(data[start:end]) & 255
    p = PyBoy(str(rom), ram_file=io.BytesIO(data), window="null", sound_emulated=False)
    p.set_emulation_speed(0)
    seen = []

    def tick(n):
        p.tick(n, render=False)

    def press(key, frames=3):
        p.button(key, frames)
        tick(frames + 15)

    def read(name):
        return p.memory[s[name][1]]

    def hook(name):
        p.hook_register(*s[name], lambda _: seen.append(name), None)

    names = ("MainMenu", "OaksLabOak1Text.already_got_poke_balls",
             "OaksLabOak1Text.check_for_poke_balls", "TryDoWildEncounter.CanEncounter",
             "TryDoWildEncounter.willEncounter", "TryDoWildEncounter.CantEncounter2")
    for name in names:
        hook(name)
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
        press("a")
        tick(300)
        assert (read("wCurMap"), read("wXCoord"), read("wYCoord")) == (map_id, x, y)
        seen.clear()
        if oak:
            press("up", 8)
            press("a")
            tick(180)
            expected = ("OaksLabOak1Text.check_for_poke_balls" if scenario == "one"
                        else "OaksLabOak1Text.already_got_poke_balls")
            assert expected in seen, seen
            print(scenario, expected)
        else:
            # Force a successful random roll at the genuine encounter check.
            p.hook_register(*s["TryDoWildEncounter"],
                            lambda _: p.memory.__setitem__(s["hRandomAdd"][1], 0), None)
            press("down", 12)
            tick(60)
            tile = p.memory[s["wTileMap"][1] + 9 * 20 + 8]
            assert tile == (SHORE_TILE if x == 0 else WATER_TILE), hex(tile)
            assert read("wWaterRate") == ROUTE_20_WATER_RATE
            if x == 0:
                assert "TryDoWildEncounter.CantEncounter2" in seen
                assert "TryDoWildEncounter.willEncounter" not in seen
            else:
                assert "TryDoWildEncounter.willEncounter" in seen
            print("shore x", x, "tile", hex(tile), "water rate", read("wWaterRate"),
                  "encounter", "TryDoWildEncounter.willEncounter" in seen)
    finally:
        p.stop(save=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rom", type=Path, default=Path("pokeyellow.gbc"))
    parser.add_argument("--sym", type=Path, default=Path("pokeyellow.sym"))
    parser.add_argument("--save", type=Path, default=Path("pokeyellow.sav"))
    args = parser.parse_args()
    print("ROM SHA256", hashlib.sha256(args.rom.read_bytes()).hexdigest())
    for scenario in ("one", "two", "0", "1"):
        run(args.rom, args.sym, args.save, scenario)
