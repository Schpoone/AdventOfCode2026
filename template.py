import pathlib
import sys
aoclib_path = pathlib.Path(__file__).parent.parent / "aoclib"
sys.path.append(str(aoclib_path.resolve()))
from aoclib import *

filename = "example1.txt"
# filename = "example2.txt"
# filename = "input.txt"

lines = None
with open(filename, "r") as f:
    lines = f.readlines()

ans = 0

for line in lines:
    pass

print(ans)
