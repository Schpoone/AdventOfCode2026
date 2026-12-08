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

seed, start_str, length_str = tuple(line.strip().split(": ")[1] for line in lines[:])
start = int(start_str) + 100000000000000
length = int(length_str)


# In order to figure out the letter at password start, use the formula for sum of triangle numbers: n*(n+1)/2
# => start*2 = step*(step+1)
# Find the largest step number less than start*2 and then you just have to reverse those letters
# If that's still too big, you can do it again
def find_character(position: int) -> str:
    step = 1  # Use 1-index for everything in this function
    goal = (position - len(seed)) * 2
    nearby = False
    while True:
        if not nearby and step * (step + 1) > goal:
            nearby = True
            step //= 2
        if goal <= step * (step + 1):
            break
        if nearby:
            step += 1
        else:
            step *= 2
    src_position = step + step * (step + 1) // 2 - (position - len(seed))
    if src_position <= len(seed):
        return seed[src_position - 1]
    return find_character(src_position)


password = ""
for i in range(length):
    password += find_character(start + i)

print(password)
