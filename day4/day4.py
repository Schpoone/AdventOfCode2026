import pathlib
import sys
aoclib_path = pathlib.Path(__file__).parent.parent / "aoclib"
sys.path.append(str(aoclib_path.resolve()))
from aoclib import *
import math
import itertools
import heapq
from dataclasses import dataclass

filename = "example1.txt"
# filename = "example2.txt"
filename = "input.txt"

lines = None
with open(filename, "r") as f:
    lines = f.readlines()

ans = 0

# def find_shortest_generating_substring(line: str) -> str:
#     total_len = len(line)
#     for sub_len in range(1, total_len):
#         substr = line[:sub_len]
#         generated_str = substr*math.ceil(total_len/sub_len)
#         if line == generated_str[:total_len]:
#             return substr
#     return line
#
# for line in lines:
#     line = line.strip()
#
#     min_sub_len = len(line)
#     for colors in itertools.product("roygbv", repeat=line.count('?')):
#         question_idx = 0
#         filled_line = ""
#         for idx, char in enumerate(line):
#             if char == "?":
#                 filled_line += colors[question_idx]
#                 question_idx += 1
#             else:
#                 filled_line += char
#
#         # Find shortest generating substring
#         filled_sub = find_shortest_generating_substring(filled_line)
#         if len(filled_sub) < min_sub_len:
#             min_sub_len = len(filled_sub)
#     ans += min_sub_len
#     print(min_sub_len)

@dataclass
class Template:
    s: str
    def __lt__(self, other):
        return self.s.find("?") < other.s.find("?")
    def __eq__(self, other):
        return self.s == other.s
    def __hash__(self):
        return hash(self.s)

barcode = "".join(line.strip() for line in lines)

# def valid_sub(sub: str) -> bool:
#     generated_str = substr*math.ceil(total_len/sub_len)
#     return line == generated_str[:total_len]:

# Strategy: branch and bound
# List of currently valid templates sorted by shortest filled substring
# valid_templates = [Template(barcode)]
# while valid_templates:
#     template = heapq.heappop(valid_templates)
#     question_idx = template.s.find("?")
#     for color in "roygbv":
#         test_sub = template.s[:question_idx] + color + template.s[question_idx+1:]
#         if valid_sub(test_sub):
#             df

# there's probably some sort of prime factorization that can be done on the color indexes to do it fast
# New strategy:
# go through all the substring lengths, for each substring, check if the positions of the question marks for the generated string are either a question mark
# or all the same letter. If true for all question mark positions, the substring is a valid generator

for sub_len in range(1, len(barcode)):
    sub = barcode[:sub_len]
    question_indices = [idx for idx, c in enumerate(sub) if c == "?"]
    if not question_indices:
        continue
    invalid = False
    for question_idx in question_indices:
        num_times_to_repeat_sub = math.ceil(len(barcode)/sub_len)
        indices_to_check = [sub_len*i + question_idx for i in range(num_times_to_repeat_sub) if sub_len*i + question_idx < len(barcode)]
        generated_chars = set(barcode[idx] for idx in indices_to_check)
        if "?" in generated_chars:
            generated_chars.remove("?")
        if len(generated_chars) > 1:
            invalid = True
            break
    if not invalid:
        ans += sub_len
        break

print(ans)
