filename = "example1.txt"
filename = "example2.txt"
filename = "input.txt"

lines = None
with open(filename, "r") as f:
    lines = f.readlines()

ans = 0

trees = set()
for y, line in enumerate(lines):
    for x, c in enumerate(line.strip()):
        if c == "#":
            trees.add((x, y))


def get_square(t1, t2, t3, t4):
    min_x = min(t1[0], t2[0], t3[0], t4[0])
    min_y = min(t1[1], t2[1], t3[1], t4[1])
    max_x = max(t1[0], t2[0], t3[0], t4[0])
    max_y = max(t1[1], t2[1], t3[1], t4[1])
    return ((min_x, min_y), (max_x, max_y))


squares = set()
for tree1 in trees:
    for tree2 in trees:
        dx, dy = abs(tree1[0] - tree2[0]), abs(tree1[1] - tree2[1])
        if dx == 0 and dy == 0:
            continue
        if dx == 0:
            tree3 = (tree1[0] - dy, tree1[1])
            tree4 = (tree2[0] - dy, tree2[1])
            square = get_square(tree1, tree2, tree3, tree4)
            if tree3 in trees and tree4 in trees and square not in squares:
                ans += 1
                squares.add(square)
            tree3 = (tree1[0] + dy, tree1[1])
            tree4 = (tree2[0] + dy, tree2[1])
            square = get_square(tree1, tree2, tree3, tree4)
            if tree3 in trees and tree4 in trees and square not in squares:
                ans += 1
                squares.add(square)
        if dy == 0:
            tree3 = (tree1[0], tree1[1] - dx)
            tree4 = (tree2[0], tree2[1] - dx)
            square = get_square(tree1, tree2, tree3, tree4)
            if tree3 in trees and tree4 in trees and square not in squares:
                ans += 1
                squares.add(square)
            tree3 = (tree1[0], tree1[1] + dx)
            tree4 = (tree2[0], tree2[1] + dx)
            square = get_square(tree1, tree2, tree3, tree4)
            if tree3 in trees and tree4 in trees and square not in squares:
                ans += 1
                squares.add(square)

print(ans)

# ans = 0
# for t1, t2, t3, t4 in tqdm.tqdm(combinations(trees, 4)):
#     dx, dy = t1[0]-t2[0], t1[1]-t2[1]
#     if (t1[0]-dy,t1[1]+dx) in [t3,t4] and (t2[0]-dy,t2[1]+dx) in [t3,t4]:
#         ans += 1
#         continue
#
#     dx, dy = t1[0]-t3[0], t1[1]-t3[1]
#     if (t1[0]-dy,t1[1]+dx) in [t2,t4] and (t3[0]-dy,t3[1]+dx) in [t2,t4]:
#         ans += 1


# Assume given 4 points of actual square.
# If grid aligned, defer to get_square
# Otherwise, sort lexicographically
def get_rot_square(*args):
    # if len(set([t1[0], t2[0], t3[0], t4[0]])) == 2:
    #     return get_square(*args)
    return tuple(sorted(list(args)))


ans = 0
squares = set()
for t1 in trees:
    for t2 in trees:
        if t1 == t2:
            continue
        if t1 > t2:
            continue
        dx, dy = t2[0] - t1[0], t2[1] - t1[1]
        for t3 in [(t1[0] + dy, t1[1] - dx), (t1[0] - dy, t1[1] + dx)]:
            t4 = (t3[0] + dx, t3[1] + dy)
            square = get_rot_square(t1, t2, t3, t4)
            if t3 in trees and t4 in trees and square not in squares:
                ans += 1
                squares.add(square)
print(ans)
