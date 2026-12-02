from enum import IntEnum
from collections import Counter

filename = "example1.txt"
# filename = "example2.txt"
filename = "input.txt"

lines = None
with open(filename, "r") as f:
    lines = f.readlines()

ans = 0

color_map = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

cur_color = "r"
for c in lines[0].strip():
    match cur_color:
        case "r":
            ans += color_map[c] or 6
        case "o":
            ans += (color_map[c] - 1 + 6) % 6 or 6
        case "y":
            ans += (color_map[c] - 2 + 6) % 6 or 6
        case "g":
            ans += (color_map[c] - 3 + 6) % 6 or 6
        case "b":
            ans += (color_map[c] - 4 + 6) % 6 or 6
        case "v":
            ans += (color_map[c] - 5 + 6) % 6 or 6
    cur_color = c

print(ans)

color_counts = Counter(lines[0].strip())
assert "r" in color_counts
assert "o" in color_counts
# assert 'y' in color_counts
assert "g" in color_counts
assert "b" in color_counts
assert "v" in color_counts

# ans = color_counts['r']*6 + 5 + (color_counts['v']-1)*6 + 5 + (color_counts['b']-1)*6 + 5 + (color_counts['g']-1)*6 + 5 + (color_counts['y']-1)*6 + 5 + (color_counts['o']-1)*6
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
