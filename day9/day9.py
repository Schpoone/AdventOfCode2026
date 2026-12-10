import pathlib
import sys

aoclib_path = pathlib.Path(__file__).parent.parent / "aoclib"
sys.path.append(str(aoclib_path.resolve()))
from aoclib import Grid, Vec2, NORTH, SOUTH, EAST, WEST, FOUR_NEIGHBOR_OFFSETS
import copy

filename = "example1.txt"
filename = "example2.txt"
filename = "input.txt"

lines = None
with open(filename, "r") as f:
    lines = f.readlines()


def get_damaged_traces(grid: Grid) -> set[Vec2]:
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


def must_connect(grid: Grid, pos: Vec2, offset: Vec2) -> bool:
    return could_connect(grid, pos, offset) and grid.data[pos + offset] != "."


# Does not alter the original input grid
def deduce_grid(original_grid: Grid) -> Grid:
    grid = copy.deepcopy(original_grid)
    while True:
        old_grid = copy.deepcopy(grid)
        for pos, c in grid.data.items():
            if c != ".":
                continue
            if (
                must_connect(grid, pos, SOUTH)
                and must_connect(grid, pos, EAST)
                or could_connect(grid, pos, SOUTH)
                and could_connect(grid, pos, EAST)
                and not could_connect(grid, pos, NORTH)
                and not could_connect(grid, pos, WEST)
            ):
                grid.data[pos] = "F"
            if (
                must_connect(grid, pos, SOUTH)
                and must_connect(grid, pos, WEST)
                or could_connect(grid, pos, SOUTH)
                and could_connect(grid, pos, WEST)
                and not could_connect(grid, pos, NORTH)
                and not could_connect(grid, pos, EAST)
            ):
                grid.data[pos] = "7"
            if (
                must_connect(grid, pos, NORTH)
                and must_connect(grid, pos, EAST)
                or could_connect(grid, pos, NORTH)
                and could_connect(grid, pos, EAST)
                and not could_connect(grid, pos, SOUTH)
                and not could_connect(grid, pos, WEST)
            ):
                grid.data[pos] = "L"
            if (
                must_connect(grid, pos, NORTH)
                and must_connect(grid, pos, WEST)
                or could_connect(grid, pos, NORTH)
                and could_connect(grid, pos, WEST)
                and not could_connect(grid, pos, SOUTH)
                and not could_connect(grid, pos, EAST)
            ):
                grid.data[pos] = "J"
            if (
                must_connect(grid, pos, NORTH)
                and must_connect(grid, pos, SOUTH)
                or could_connect(grid, pos, NORTH)
                and could_connect(grid, pos, SOUTH)
                and not could_connect(grid, pos, EAST)
                and not could_connect(grid, pos, WEST)
            ):
                grid.data[pos] = "|"
            if (
                must_connect(grid, pos, EAST)
                and must_connect(grid, pos, WEST)
                or could_connect(grid, pos, EAST)
                and could_connect(grid, pos, WEST)
                and not could_connect(grid, pos, NORTH)
                and not could_connect(grid, pos, SOUTH)
            ):
                grid.data[pos] = "-"

        if len(get_damaged_traces(old_grid)) == len(get_damaged_traces(grid)):
            return grid

def find_possible_shapes(grid: Grid, damaged_positions: set[Vec2]) -> dict[Vec2, set[str]]:
    possibilities: dict[Vec2, set[str]] = dict()
    for pos in damaged_positions:
        possibilities[pos] = set()
        required_connections = [offset for offset in FOUR_NEIGHBOR_OFFSETS if must_connect(grid, pos, offset)]
        possible_connections = [offset for offset in FOUR_NEIGHBOR_OFFSETS if could_connect(grid, pos, offset)]
        if len(required_connections) > 2:
            continue
        if len(required_connections) == 1:
            if required_connections[0] == NORTH:
                if SOUTH in possible_connections:
                    possibilities[pos].add("|")
                if EAST in possible_connections:
                    possibilities[pos].add("L")
                if WEST in possible_connections:
                    possibilities[pos].add("J")
            elif required_connections[0] == SOUTH:
                if NORTH in possible_connections:
                    possibilities[pos].add("|")
                if EAST in possible_connections:
                    possibilities[pos].add("F")
                if WEST in possible_connections:
                    possibilities[pos].add("7")
            elif required_connections[0] == EAST:
                if NORTH in possible_connections:
                    possibilities[pos].add("L")
                if SOUTH in possible_connections:
                    possibilities[pos].add("F")
                if WEST in possible_connections:
                    possibilities[pos].add("-")
            elif required_connections[0] == WEST:
                if NORTH in possible_connections:
                    possibilities[pos].add("J")
                if SOUTH in possible_connections:
                    possibilities[pos].add("7")
                if EAST in possible_connections:
                    possibilities[pos].add("-")
            continue
        if NORTH in possible_connections and SOUTH in possible_connections:
            possibilities[pos].add("|")
        if NORTH in possible_connections and EAST in possible_connections:
            possibilities[pos].add("L")
        if NORTH in possible_connections and WEST in possible_connections:
            possibilities[pos].add("J")
        if SOUTH in possible_connections and EAST in possible_connections:
            possibilities[pos].add("F")
        if SOUTH in possible_connections and WEST in possible_connections:
            possibilities[pos].add("7")
        if EAST in possible_connections and WEST in possible_connections:
            possibilities[pos].add("-")

    return possibilities

def is_single_loop(grid: Grid) -> bool:
    prev_pos = Vec2(0, 0)
    pos = Vec2(1, 0)
    visited = set([prev_pos])
    while True:
        if pos == Vec2(0, 0):
            return len(visited) == len([p for p, c in grid.data.items() if c != "#"])
        if pos in visited:
            return False
        visited.add(pos)
        came_from = prev_pos - pos
        prev_pos = pos
        c = grid.data[pos]
        match c:
            case "|":
                pos += NORTH if came_from == SOUTH else SOUTH
                if came_from == EAST or came_from == WEST:
                    return False
            case "-":
                pos += EAST if came_from == WEST else WEST
                if came_from == NORTH or came_from == SOUTH:
                    return False
            case "F":
                pos += SOUTH if came_from == EAST else EAST
                if came_from == NORTH or came_from == WEST:
                    return False
            case "7":
                pos += SOUTH if came_from == WEST else WEST
                if came_from == NORTH or came_from == EAST:
                    return False
            case "L":
                pos += NORTH if came_from == EAST else EAST
                if came_from == SOUTH or came_from == WEST:
                    return False
            case "J":
                pos += NORTH if came_from == WEST else WEST
                if came_from == SOUTH or came_from == EAST:
                    return False


def full_deduce_grid(original_grid: Grid) -> Grid | None:
    # Deduce
    grid = deduce_grid(original_grid)

    # Calculate possibilities and base cases
    damaged_traces = get_damaged_traces(grid)
    if not damaged_traces:
        return grid if is_single_loop(grid) else None
    possibilities = find_possible_shapes(grid, damaged_traces)
    # for pos, c in possibilities.items():
    #     print(f"{pos}: {c}")
    # print(grid)
    if not all(p for p in possibilities.values()):
        # print("no possibilities")
        return None

    # Pick one of the possibilities
    arbitrary_pick = damaged_traces.pop()
    while possibilities[arbitrary_pick]:
        grid.data[arbitrary_pick] = possibilities[arbitrary_pick].pop()
        # print(f"Picked {grid.data[arbitrary_pick]} for {arbitrary_pick}")

        # Run it back
        next_grid = full_deduce_grid(grid)
        if next_grid:
            return next_grid
        else:
            grid.data[arbitrary_pick] = "."

    # print("ran out of possibilities")
    return None



grid = Grid(lines, ignore="")
grid = full_deduce_grid(grid)
print(grid)

# Print grid
ans = 0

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
