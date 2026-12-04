import pathlib
import sys
aoclib_path = pathlib.Path(__file__).parent.parent / "aoclib"
sys.path.append(str(aoclib_path.resolve()))
from aoclib import *
import math

filename = "example1.txt"
# filename = "example2.txt"
filename = "input.txt"

lines = None
with open(filename, "r") as f:
    lines = f.readlines()

# Strategy:
# Go through all the substring lengths, and for each substring, go through each char
# and check if the generated positions are all either a question mark of the same char
# If true for all substring char positions, the substring is a valid generator
def len_shortest_generator(line: str) -> int:
    for sub_len in range(1, len(line)):
        sub = line[:sub_len]
        invalid = False
        for idx, c in enumerate(sub):
            num_times_to_repeat_sub = math.ceil(len(line)/sub_len)
            indices_to_check = [sub_len*i + idx for i in range(num_times_to_repeat_sub) if sub_len*i + idx < len(line)]
            generated_chars = set(line[i] for i in indices_to_check)
            if "?" in generated_chars:
                generated_chars.remove("?")
            if len(generated_chars) > 1:
                invalid = True
                break
        if not invalid:
            return sub_len
    return len(line)

print("Part 1:", sum(len_shortest_generator(line.strip()) for line in lines))

barcode = "".join(line.strip() for line in lines)
print("Part 2:", len_shortest_generator(barcode))
