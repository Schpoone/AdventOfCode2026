import pathlib
import sys

aoclib_path = pathlib.Path(__file__).parent.parent / "aoclib"
sys.path.append(str(aoclib_path.resolve()))
from aoclib import Vec2
import networkx as nx

filename = "example1.txt"
# filename = "example2.txt"
filename = "input.txt"

lines = None
with open(filename, "r") as f:
    lines = f.readlines()

ans = 0

locations = dict()

def has_coords(node) -> bool:
    return isinstance(locations.get(node), Vec2)

def parse_instruction(line):
    if "at" in line:
        location, _, _, coords = line.strip().split()
        x, y = coords.split(",")
        locations[location] = Vec2(int(x), int(y))
    elif "from" in line:
        location, _, coord, _, src = line.strip().split()
        x, y = coord.split(",")
        offset = Vec2(int(x),int(y))
        if has_coords(src):
            locations[location] = locations[src] + offset
    else:
        location, _, _, src1, _, src2 = line.strip().split()
        if not has_coords(src1) or not has_coords(src2):
            return
        v1, v2 = locations[src1], locations[src2]
        locations[location] = Vec2(v1.x/2, v1.y/2) + Vec2(v2.x/2, v2.y/2)

while not has_coords("SHOVEL"):
    for line in lines:
        parse_instruction(line)

print(locations["SHOVEL"])

# Part 2:
# Construct a graph to only evaluate what "X" needs

G = nx.Graph()
locations = dict()
for line in lines:
    if "at" in line:
        location, _, _, coords = line.strip().split()
        x, y = coords.split(",")
        locations[location] = Vec2(int(x), int(y))
        G.add_node(location)
    elif "from" in line:
        location, _, coord, _, src = line.strip().split()
        x, y = coord.split(",")
        offset = Vec2(int(x),int(y))
        locations[location] = (offset, src)
        G.add_edge(location, src)
    else:
        location, _, _, src1, _, src2 = line.strip().split()
        locations[location] = (src1, src2)
        G.add_edge(location, src1)
        G.add_edge(location, src2)
component = nx.node_connected_component(G, "X")
outside_component = [node for node in G.nodes.keys() if node not in component]
for node in outside_component:
    G.remove_node(node)

print(max(*[len(G.adj[node].keys()) for node in G.nodes.keys()]))
# Turns out there are a lot of cycles

visited = set()
to_explore = ["X"]
while to_explore:
    node = to_explore[-1]
    visited.add(node)
    if has_coords(node):
        to_explore.pop()
        continue
    neighbors = list(G.adj[node].keys())
    if all(has_coords(neighbor) for neighbor in neighbors):
        if len(neighbors) == 1:
            neighbor = neighbors[0]
            if node in locations:
                offset, _ = locations[node]
                locations[node] = locations[neighbor] + offset
            elif neighbor in locations:
                offset, _ = locations[neighbor]
                locations[node] = locations[neighbor] - offset
            else:
                print("WARNING: one neighbor but no line data:", node, neighbor)
        elif len(neighbors) == 2:
            n1, n2 = neighbors[0], neighbors[1]
            if node in locations:
                pass
        else:
            print("WARNING: more than 2 neighbors:", node, neighbors)
        locations[node]
        pass
# dist_to_X = dict()
# for node in component:
#     shortest_path = []
#     for path in nx.shortest_simple_paths(G, node, "X"):
#         shortest_path = path
#         break
#     dist_to_X[node] = len(shortest_path)
#
# reversed_node_order = list(dist_to_X.keys())
# reversed_node_order.sort(key=lambda x: dist_to_X[x], reverse=True)
# while not has_coords("X"):
#     num_has_coords = len([node for node in component if has_coords(node)])
#     for node in reversed_node_order:
#         data = locations[node]
#         if has_coords(node):
#             continue
#         if data[0] == "from":
#             offset, src = data[1:]
#             if has_coords(src):
#                 locations[node] = locations[src] + offset
#         elif data[0] == "between":
#             src1, src2 = data[1:]
#             if has_coords(src1) and has_coords(src2):
#                 v1, v2 = locations[src1], locations[src2]
#                 locations[node] = Vec2(v1.x/2, v1.y/2) + Vec2(v2.x/2, v2.y/2)
#         else:
#             between, src = data[1:]
#             if has_coords(between) and has_coords(src):
#                 v1, v2 = locations[between], locations[src]
#                 locations[node] = 2*v1 - v2
#     new_num_has_coords = len([node for node in component if has_coords(node)])
#     if new_num_has_coords <= num_has_coords:
#         print("\n".join(f"{node}: {locations[node]}" for node in component))
#         break
print(locations["X"])
