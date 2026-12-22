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
ranges = [(2026, 2026)]
for line in lines:
    new_ranges = list()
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
                    new_ranges.append(new_acc_range)
                elif (
                    new_acc_range[0] < condition[1] and new_acc_range[1] >= condition[1]
                ):
                    new_ranges.append((new_acc_range[0], condition[1] - 1))
                if acc_range[0] >= condition[1] and acc_range[1] >= condition[1]:
                    new_ranges.append(acc_range)
                elif acc_range[0] < condition[1] and acc_range[1] >= condition[1]:
                    new_ranges.append((condition[1], acc_range[1]))
            else:
                if new_acc_range[0] > condition[1] and new_acc_range[1] > condition[1]:
                    new_ranges.append(new_acc_range)
                elif (
                    new_acc_range[0] <= condition[1] and new_acc_range[1] > condition[1]
                ):
                    new_ranges.append((condition[1] + 1, new_acc_range[1]))
                if acc_range[0] <= condition[1] and acc_range[1] <= condition[1]:
                    new_ranges.append(acc_range)
                elif acc_range[0] <= condition[1] and acc_range[1] > condition[1]:
                    new_ranges.append((acc_range[0], condition[1]))
    else:
        if "+" == tokens[3]:
            addend = int(tokens[4])
            new_ranges.extend(
                (acc_range[0] - addend, acc_range[1] - addend) for acc_range in ranges
            )
        else:
            minuend = int(tokens[2])
            new_ranges.extend(
                (minuend - acc_range[1], minuend - acc_range[0]) for acc_range in ranges
            )

    merged: list[tuple[int, int]] = list()
    for r in sorted(new_ranges, key=lambda r: r[0]):
        if merged and r[0] <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], r[1]))
        else:
            merged.append(r)
    ranges = merged

print("Part 2:", sum(acc_range[1] - acc_range[0] + 1 for acc_range in ranges))
