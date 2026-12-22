import pathlib
import sys
aoclib_path = pathlib.Path(__file__).parent.parent / "aoclib"
sys.path.append(str(aoclib_path.resolve()))
from aoclib import *

filename = "example1.txt"
# filename = "example2.txt"
filename = "input.txt"

lines = None
with open(filename, "r") as f:
    lines = f.readlines()

acc = 2026

for line in lines:
    tokens = line.strip().split()
    if "if" in tokens:
        condition = (tokens[-2], int(tokens[-1]))
        if "+" == tokens[3]:
            addend = int(tokens[4])
            if condition[0] == "<":
                acc += addend if acc < condition[1] else 0
            else:
                acc += addend if acc > condition[1] else 0
        else:
            minuend = int(tokens[2])
            if condition[0] == "<":
                acc = minuend - acc if acc < condition[1] else acc
            else:
                acc = minuend - acc if acc > condition[1] else acc
    else:
        if "+" == tokens[3]:
            addend = int(tokens[4])
            acc += addend
        else:
            minuend = int(tokens[2])
            acc = minuend - acc

print("Part 1:", acc)

lines.reverse()

# Ranges are inclusive on both sides
ranges = set([(2026,2026)])
for line in lines:
    # print(ranges)
    print(line.strip())
    new_ranges = set()
    tokens = line.strip().split()
    if "if" in tokens:
        condition = (tokens[-2], int(tokens[-1]))
        for acc_range in ranges:
            new_acc_range = acc_range
            if "+" == tokens[3]:
                addend = int(tokens[4])
                new_acc_range = (acc_range[0] - addend, acc_range[1] - addend)
            else:
                minuend = int(tokens[2])
                new_acc_range = (minuend - acc_range[1], minuend - acc_range[0])

            if condition[0] == "<":
                if new_acc_range[0] < condition[1] and new_acc_range[1] < condition[1]:
                    new_ranges.add(new_acc_range)
                elif new_acc_range[0] < condition[1] and new_acc_range[1] >= condition[1]:
                    new_ranges.add((new_acc_range[0], condition[1] - 1))
                if acc_range[0] >= condition[1] and acc_range[1] >= condition[1]:
                    new_ranges.add(acc_range)
                elif acc_range[0] < condition[1] and acc_range[1] >= condition[1]:
                    new_ranges.add((condition[1], acc_range[1]))
            else:
                if new_acc_range[0] > condition[1] and new_acc_range[1] > condition[1]:
                    new_ranges.add(new_acc_range)
                elif new_acc_range[0] <= condition[1] and new_acc_range[1] > condition[1]:
                    new_ranges.add((condition[1] + 1, new_acc_range[1]))
                if acc_range[0] <= condition[1] and acc_range[1] <= condition[1]:
                    new_ranges.add(acc_range)
                elif acc_range[0] <= condition[1] and acc_range[1] > condition[1]:
                    new_ranges.add((acc_range[0], condition[1]))
    else:
        if "+" == tokens[3]:
            addend = int(tokens[4])
            new_ranges.update((acc_range[0] - addend, acc_range[1] - addend) for acc_range in ranges)
        else:
            minuend = int(tokens[2])
            new_ranges.update((minuend - acc_range[1], minuend - acc_range[0]) for acc_range in ranges)

    ranges = new_ranges
    merged_ranges = set()
    for range_acc in ranges:
        for merged_range in merged_ranges:
            if merged_range[1] < range_acc[0] - 1:
                continue
            elif merged_range[0] > range_acc[1] + 1:
                continue
            merged_ranges.discard(merged_range)
            new_min = min(merged_range[0], range_acc[0])
            new_max = max(merged_range[1], range_acc[1])
            merged_ranges.add((new_min, new_max))
            break
        else:
            merged_ranges.add(range_acc)
    ranges = merged_ranges


# TODO: This still takes ~30 minutes
print("Part 2:", sum(acc_range[1] - acc_range[0] + 1 for acc_range in ranges))
