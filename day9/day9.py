import pathlib
import sys

aoclib_path = pathlib.Path(__file__).parent.parent / "aoclib"
sys.path.append(str(aoclib_path.resolve()))
from aoclib import Grid, Vec2, NORTH, SOUTH, EAST, WEST
import copy

filename = "example1.txt"
# filename = "example2.txt"
filename = "input.txt"

lines = None
with open(filename, "r") as f:
    lines = f.readlines()


def damaged_traces(grid: Grid) -> set[Vec2]:
    traces = set()
    for pos, c in grid.data.items():
        if c == ".":
            traces.add(pos)
    return traces


def could_connect(grid: Grid, pos: Vec2, offset: Vec2) -> bool:
    if pos + offset not in grid.data:
        return False
    neighbor = grid.data[pos + offset]
    if neighbor == "#":
        return False
    if offset == NORTH:
        return neighbor in "F7|."
    if offset == SOUTH:
        return neighbor in "LJ|."
    if offset == EAST:
        return neighbor in "7J-."
    if offset == WEST:
        return neighbor in "FL-."

    return True


# Deduce grid
grid = Grid(lines, ignore="")
while True:
    old_grid = copy.deepcopy(grid)
    for pos, c in grid.data.items():
        if c != ".":
            continue
        if (
            could_connect(grid, pos, SOUTH)
            and could_connect(grid, pos, EAST)
            and (
                grid.data[pos + SOUTH] != "."
                and grid.data[pos + EAST] != "."
                or not could_connect(grid, pos, NORTH)
                and not could_connect(grid, pos, WEST)
            )
        ):
            grid.data[pos] = "F"
        if (
            could_connect(grid, pos, SOUTH)
            and could_connect(grid, pos, WEST)
            and (
                grid.data[pos + SOUTH] != "."
                and grid.data[pos + WEST] != "."
                or not could_connect(grid, pos, NORTH)
                and not could_connect(grid, pos, EAST)
            )
        ):
            grid.data[pos] = "7"
        if (
            could_connect(grid, pos, NORTH)
            and could_connect(grid, pos, EAST)
            and (
                grid.data[pos + NORTH] != "."
                and grid.data[pos + EAST] != "."
                or not could_connect(grid, pos, SOUTH)
                and not could_connect(grid, pos, WEST)
            )
        ):
            grid.data[pos] = "L"
        if (
            could_connect(grid, pos, NORTH)
            and could_connect(grid, pos, WEST)
            and (
                grid.data[pos + NORTH] != "."
                and grid.data[pos + WEST] != "."
                or not could_connect(grid, pos, SOUTH)
                and not could_connect(grid, pos, EAST)
            )
        ):
            grid.data[pos] = "J"
        if (
            could_connect(grid, pos, NORTH)
            and could_connect(grid, pos, SOUTH)
            and (
                grid.data[pos + NORTH] != "."
                and grid.data[pos + SOUTH] != "."
                or not could_connect(grid, pos, EAST)
                and not could_connect(grid, pos, WEST)
            )
        ):
            grid.data[pos] = "|"
        if (
            could_connect(grid, pos, EAST)
            and could_connect(grid, pos, WEST)
            and (
                grid.data[pos + EAST] != "."
                and grid.data[pos + WEST] != "."
                or not could_connect(grid, pos, NORTH)
                and not could_connect(grid, pos, SOUTH)
            )
        ):
            grid.data[pos] = "-"

    if len(damaged_traces(old_grid)) == len(damaged_traces(grid)):
        break

# Print grid
ans = 0
print(grid)

for pos, c in grid.data.items():
    base = 0
    match c:
        case "|":
            base = 2
        case "-":
            base = 3
        case "F":
            base = 5
        case "7":
            base = 7
        case "L":
            base = 11
        case "J":
            base = 13
    ans += base * (1 + 1000 * pos.x + pos.y)

print(ans)
