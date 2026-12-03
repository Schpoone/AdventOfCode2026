filename = "example1.txt"
filename = "example2.txt"
filename = "input.txt"

lines = None
with open(filename, "r") as f:
    lines = f.readlines()


trees = set()
for y, line in enumerate(lines):
    for x, c in enumerate(line.strip()):
        if c == "#":
            trees.add((x, y))


def get_square(t1, t2, t3, t4):
    return tuple(sorted([t1, t2, t3, t4]))


grid_aligned_squares = set()
all_squares = set()
for t1 in trees:
    for t2 in trees:
        if t1 == t2 or t1 > t2:
            continue
        dx, dy = t2[0] - t1[0], t2[1] - t1[1]
        for t3 in [(t1[0] + dy, t1[1] - dx), (t1[0] - dy, t1[1] + dx)]:
            t4 = (t3[0] + dx, t3[1] + dy)
            square = get_square(t1, t2, t3, t4)
            if t3 in trees and t4 in trees:
                if dx == 0 or dy == 0 and square not in grid_aligned_squares:
                    grid_aligned_squares.add(square)
                if square not in all_squares:
                    all_squares.add(square)

print(len(grid_aligned_squares))
print(len(all_squares))
