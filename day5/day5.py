import pathlib
import sys
aoclib_path = pathlib.Path(__file__).parent.parent / "aoclib"
sys.path.append(str(aoclib_path.resolve()))
from aoclib import *
from itertools import product

filename = "example1.txt"
# filename = "example2.txt"
filename = "input.txt"

lines = None
with open(filename, "r") as f:
    lines = f.readlines()

# Assume all numbers are single digits
buttons = lines[0].strip().split()

start = "0"

def microwave_logic(cur_str: str, button: str) -> str:
    button = button.strip("[]")
    next_str = cur_str
    if len(button) == 1:
        next_str = str(int(cur_str + button))
    elif button[0] == "*":
        next_str = str(int(cur_str)*int(button[1]))
    elif button[0] == "/":
        next_str = str(int(cur_str)//int(button[1]))
    elif "->" in button:
        a, b = button[0], button[-1]
        next_str = cur_str.replace(a, b)
    elif button == "oct":
        next_str = f"{int(cur_str):o}"
    elif button == "bksp":
        next_str = cur_str[:-1]
        if not next_str:
            next_str = start
    if len(next_str) > 4:
        next_str = cur_str
    return next_str

reachable_nums = set()
for button_set in product(buttons, repeat=3):
    cur_str = start
    for button in button_set:
        cur_str = microwave_logic(cur_str, button)
    reachable_nums.add(cur_str)

print("Part 1:", sum(int(n) for n in reachable_nums))

evaluated_nums = set()
unevaluated_nums = set("0")
while unevaluated_nums:
    cur_str = unevaluated_nums.pop()
    for button in buttons:
        next_str = microwave_logic(cur_str, button)
        if next_str not in evaluated_nums:
            unevaluated_nums.add(next_str)
    evaluated_nums.add(cur_str)
print("Part 2:", sum(int(n) for n in evaluated_nums))
