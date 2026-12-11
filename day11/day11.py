import pathlib
import sys
aoclib_path = pathlib.Path(__file__).parent.parent / "aoclib"
sys.path.append(str(aoclib_path.resolve()))
from aoclib import *
from functools import lru_cache

filename = "example1.txt"
# filename = "example2.txt"
filename = "input.txt"

lines = None
with open(filename, "r") as f:
    lines = f.readlines()

acc = 2026

for line in lines:
    tokens = line.strip().split()
    condition = None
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

# This isn't good enough. Maybe consider multithreading? But it seems like this is not a good approach.
# Multithreading doesn't really work either (at least not when I tried)
# I think there's a way to do it in O(len(lines)) analytically with ranges?
# @lru_cache(maxsize=(1024*1024*1024))
def get_num_possible(line_idx: int, acc: int) -> int:
    print(line_idx)
    if line_idx >= len(lines):
        return 1
    num_possible = 0
    tokens = lines[line_idx].strip().split()
    condition = None
    if "if" in tokens:
        condition = (tokens[-2], int(tokens[-1]))
        old_value = acc
        if "+" == tokens[3]:
            addend = int(tokens[4])
            old_value = acc - addend
        else:
            minuend = int(tokens[2])
            old_value = minuend - acc

        if condition[0] == "<":
            if old_value < condition[1]:
                num_possible += get_num_possible(line_idx + 1, old_value)
            if acc >= condition[1]:
                num_possible += get_num_possible(line_idx + 1, acc)
        else:
            if old_value > condition[1]:
                num_possible += get_num_possible(line_idx + 1, old_value)
            if acc <= condition[1]:
                num_possible += get_num_possible(line_idx + 1, acc)
    else:
        if "+" == tokens[3]:
            addend = int(tokens[4])
            num_possible += get_num_possible(line_idx + 1, acc - addend)
        else:
            minuend = int(tokens[2])
            num_possible += get_num_possible(line_idx + 1, minuend - acc)

    print("num_possible:", num_possible)
    return num_possible

print("Part 2:", get_num_possible(0, 2026))
