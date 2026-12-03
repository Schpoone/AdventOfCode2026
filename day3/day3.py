import pathlib
import sys
aoclib_path = pathlib.Path(__file__).parent.parent / "aoclib"
sys.path.append(str(aoclib_path.resolve()))
from aoclib import *

filename = "example1.txt"
filename = "example2.txt"
filename = "input.txt"

lines = None
with open(filename, "r") as f:
    lines = f.readlines()

trees = set(Grid(lines).data.keys())


def get_square(t1, t2, t3, t4):
    return tuple(sorted([t1, t2, t3, t4]))


grid_aligned_squares = set()
all_squares = set()
for t1 in trees:
    for t2 in trees:
        if t1 == t2 or t1 > t2:
            continue
        dx, dy = t2.x - t1.x, t2.y - t1.y
        for t3 in [Vec2(t1.x + dy, t1.y - dx), Vec2(t1.x - dy, t1.y + dx)]:
            t4 = Vec2(t3.x + dx, t3.y + dy)
            square = get_square(t1, t2, t3, t4)
            if t3 in trees and t4 in trees:
                if dx == 0 or dy == 0 and square not in grid_aligned_squares:
                    grid_aligned_squares.add(square)
                if square not in all_squares:
                    all_squares.add(square)

print(len(grid_aligned_squares))
print(len(all_squares))
