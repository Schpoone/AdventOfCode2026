from enum import IntEnum
from collections import Counter

filename = "example1.txt"
# filename = "example2.txt"
filename = "input.txt"

lines = None
with open(filename, "r") as f:
    lines = f.readlines()

ans = 0

offset_by_color = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def color_dist(from_color, to_color) -> int:
    return (offset_by_color[to_color] - offset_by_color[from_color] + 6) % 6 or 6


cur_color = "r"
for c in lines[0].strip():
    ans += color_dist(cur_color, c)
    cur_color = c

print(ans)

# Strategy: group all instances of each color back to back. Then move on to the next farthest color.
#
# Since we start on red, go all "r", then all "v", then all "b", ..., ending on all "o".
color_counts = Counter(lines[0].strip())
assert "r" in color_counts
assert "o" in color_counts
# assert 'y' in color_counts
assert "g" in color_counts
assert "b" in color_counts
assert "v" in color_counts

# Turns out, in my input, there are no "y", which changes the calculation a bit
# ans = (
#     color_counts["r"] * 6
#     + 5
#     + (color_counts["v"] - 1) * 6
#     + 5
#     + (color_counts["b"] - 1) * 6
#     + 5
#     + (color_counts["g"] - 1) * 6
#     + 5
#     + (color_counts["y"] - 1) * 6
#     + 5
#     + (color_counts["o"] - 1) * 6
# )
ans = (
    color_counts["r"] * 6
    + 5
    + (color_counts["v"] - 1) * 6
    + 5
    + (color_counts["b"] - 1) * 6
    + 5
    + (color_counts["g"] - 1) * 6
    + 4
    + (color_counts["o"] - 1) * 6
)
print(ans)
