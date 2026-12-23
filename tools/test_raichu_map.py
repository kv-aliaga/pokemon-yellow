"""Check the Indigo Plateau event grid against the Yellow blockset."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
layout = (ROOT / "maps/IndigoPlateau.blk").read_bytes()
blocks = (ROOT / "gfx/blocksets/plateau.bst").read_bytes()
assert len(layout) == 10 * 9


def cell(x, y):
    block = layout[(y // 2) * 10 + x // 2]
    offset = block * 16 + (y % 2) * 8 + (x % 2) * 2
    return [blocks[offset + row * 4 + col] for row in range(2) for col in range(2)]


# The bottom-left tile is sampled by the movement collision check.
passable = {0x1b, 0x23, 0x2c, 0x2d, 0x3b, 0x45}
for point in [(8, 6), (8, 7), (9, 7), (9, 6), (10, 6), (9, 5), (10, 5)]:
    tiles = cell(*point)
    assert tiles[2] in passable, (point, tiles)
    print(f"{point}: " + " ".join(f"{tile:02x}" for tile in tiles))
assert cell(9, 5)[2] == cell(10, 5)[2] == 0x1b
print("Indigo Plateau approach and both warp cells passed")
