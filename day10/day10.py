import pathlib
import sys
import heapq
aoclib_path = pathlib.Path(__file__).parent.parent / "aoclib"
sys.path.append(str(aoclib_path.resolve()))
from aoclib import Grid, Vec2, FOUR_NEIGHBOR_OFFSETS

filename = "example1.txt"
# filename = "example2.txt"
filename = "input.txt"

regions = None
with open(filename, "r") as f:
    input = f.read()
    regions = input.split("\n\n")

def get_len_shortest_path_to_shelter(grid: Grid, robot: Vec2) -> int:
    min_path_len = len(grid.data.keys())
    visited = dict()
    visited[robot] = 0
    boundary = set([robot])
    while boundary:
        boundary_vec = boundary.pop()
        path_len = visited[boundary_vec]
        if grid.data[boundary_vec] == "S" and path_len < min_path_len:
            min_path_len = path_len
        possible_next = [boundary_vec + offset for offset in FOUR_NEIGHBOR_OFFSETS if grid.data[boundary_vec + offset] != "#"]
        for next_vec in possible_next:
            if next_vec in visited and visited[next_vec] < path_len + 1:
                continue
            visited[next_vec] = path_len + 1
            boundary.add(next_vec)

    return min_path_len

ans = 1
for region in regions:
    grid = Grid(region.splitlines())
    robot_vecs = tuple(v for v, c in grid.data.items() if c == "@")
    ans *= sum(get_len_shortest_path_to_shelter(grid, robot_vec) for robot_vec in robot_vecs)
print(ans)

def get_len_shortest_simultaneous_path_to_shelter(grid: Grid, robots: tuple[Vec2]) -> int:
    min_path_len = None
    visited: dict[tuple, int] = dict()
    visited[robots] = 0
    boundary = set([robots])
    while boundary:
        boundary_robot_state = boundary.pop()
        path_len = visited[boundary_robot_state]
        if all(grid.data[robot] == "S" for robot in boundary_robot_state) and (min_path_len is None or path_len < min_path_len):
            min_path_len = path_len
        for offset in FOUR_NEIGHBOR_OFFSETS:
            next_robot_state = tuple(boundary_vec + offset for boundary_vec in boundary_robot_state)
            if all(grid.data[robot] == "#" for robot in next_robot_state):
                continue
            next_robot_state = tuple(robot - offset if grid.data[robot] == "#" else robot for robot in next_robot_state) # If trying to move into a wall, don't
            if next_robot_state in visited and visited[next_robot_state] < path_len + 1:
                continue
            visited[next_robot_state] = path_len + 1
            boundary.add(next_robot_state)

    print(min_path_len)
    return min_path_len

def get_len_shortest_simultaneous_path_to_shelter_dijkstra(grid: Grid, robots: tuple[Vec2]) -> int:
    priority_queue = list()
    dist: dict[tuple, int] = dict()
    heapq.heappush(priority_queue, (0, robots))
    dist[robots] = 0

    while priority_queue:
        _, robots_state = heapq.heappop(priority_queue)
        for offset in FOUR_NEIGHBOR_OFFSETS:
            next_robots_state = tuple(boundary_vec + offset for boundary_vec in robots_state)
            if all(grid.data[robot] == "#" for robot in next_robots_state):
                continue
            next_robots_state = tuple(robot - offset if grid.data[robot] == "#" else robot for robot in next_robots_state)
            alt = dist[robots_state] + 1
            if next_robots_state not in dist or alt < dist[next_robots_state]:
                dist[next_robots_state] = alt
                heapq.heappush(priority_queue, (alt, next_robots_state))

    goal = tuple(v for v, c in grid.data.items() if c == "S")
    print(dist[goal])
    return dist[goal]

# This is actually slower than dijkstra's for the example input but maybe it's more worth it with larger inputs?
def get_len_shortest_simultaneous_path_to_shelter_a_star(grid: Grid, robots: tuple[Vec2]) -> int:
    f_score = list()
    g_score: dict[tuple, int] = dict()
    heapq.heappush(f_score, (0, robots))
    g_score[robots] = 0

    goal = tuple(v for v, c in grid.data.items() if c == "S")
    def h(state: tuple[Vec2]) -> int:
        return sum(goal[idx].x-state[idx].x + goal[idx].y-state[idx].y for idx in range(len(state)))

    while f_score:
        _, robots_state = heapq.heappop(f_score)
        for offset in FOUR_NEIGHBOR_OFFSETS:
            next_robots_state = tuple(boundary_vec + offset for boundary_vec in robots_state)
            if all(grid.data[robot] == "#" for robot in next_robots_state):
                continue
            next_robots_state = tuple(robot - offset if grid.data[robot] == "#" else robot for robot in next_robots_state)
            tentative_g_score = g_score[robots_state] + 1
            if next_robots_state not in g_score or tentative_g_score < g_score[next_robots_state]:
                g_score[next_robots_state] = tentative_g_score
                heapq.heappush(f_score, (tentative_g_score + h(next_robots_state), next_robots_state))

    print(g_score[goal])
    return g_score[goal]

# IDK maybe implement the jump point paper?
# Alternatively maybe there's a way to solve each miniregion and combine the results?
ans = 1
for region in regions:
    grid = Grid(region.splitlines())
    robot_vecs = tuple(v for v, c in grid.data.items() if c == "@")
    ans *= get_len_shortest_simultaneous_path_to_shelter_a_star(grid, robot_vecs)

print(ans)
