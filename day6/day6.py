import pathlib
import sys

from networkx.algorithms import center

aoclib_path = pathlib.Path(__file__).parent.parent / "aoclib"
sys.path.append(str(aoclib_path.resolve()))
from aoclib import Vec2
import networkx as nx

filename = "example1.txt"
# filename = "example2.txt"
# filename = "input.txt"

lines = None
with open(filename, "r") as f:
    lines = f.readlines()

graph = nx.Graph()

# Create graph
for line in lines:
    id, connections = line.strip().split("-")
    for connection in connections.split(","):
        graph.add_edge(id, connection)

# Seed edge of square
for node, node_data in graph.nodes.items():
    if len(graph.adj[node]) < 4:
        node_data["depth"] = 0

# Fill in towards the center
all_nodes_labeled = False
max_depth = 0
while not all_nodes_labeled:
    max_depth += 1
    all_nodes_labeled = True
    for node, node_data in graph.nodes.items():
        if "depth" in node_data:
            continue
        all_nodes_labeled = False
        for neighbor in graph.adj[node]:
            neighbor_data = graph.nodes[neighbor]
            if "depth" in neighbor_data and neighbor_data["depth"] == max_depth - 1:
                node_data["depth"] = max_depth

center_node = None
for node, node_data in graph.nodes.items():
    if node_data["depth"] == max_depth - 1:
        center_node = node

print(center_node)

# Part 2:
OFFSETS = [Vec2(0, 1), Vec2(1, 0), Vec2(0, -1), Vec2(-1, 0)]


def is_corner(node) -> bool:
    return (
        len(
            [
                neighbor
                for neighbor in graph.adj[node]
                if "coord" in graph.nodes[neighbor]
            ]
        )
        == 2
    )


# First, construct a coordinate mapping
# To do this, I think, start from the center, then fill out its neighbors
# Must make sure that center neighbors that end up opposite each other actually start that way
# I'm doing this by checking the shortest paths between the neighbors
# If the two shortest paths both have length 3, then they are not opposite each other (can go through center or through corner)
center_edge_nodes = set()
graph.nodes[center_node]["coord"] = Vec2(0, 0)
center_neighbors = list(graph.adj[center_node])
shortest_paths = list()
for idx, path in enumerate(nx.shortest_simple_paths(graph, center_neighbors[0], center_neighbors[1])):
    if idx > 1:
        break
    shortest_paths.append(path)
if len(shortest_paths[1]) > 3:
    graph.nodes[center_neighbors[0]]["coord"] = Vec2(0, 1)
    graph.nodes[center_neighbors[1]]["coord"] = Vec2(0, -1)
    graph.nodes[center_neighbors[2]]["coord"] = Vec2(1, 0)
    graph.nodes[center_neighbors[3]]["coord"] = Vec2(-1, 0)
else:
    shortest_paths = list()
    for idx, path in enumerate(nx.shortest_simple_paths(graph, center_neighbors[0], center_neighbors[2])):
        if idx > 1:
            break
        shortest_paths.append(path)
    if len(shortest_paths[1]) > 3:
        graph.nodes[center_neighbors[0]]["coord"] = Vec2(0, 1)
        graph.nodes[center_neighbors[2]]["coord"] = Vec2(0, -1)
        graph.nodes[center_neighbors[1]]["coord"] = Vec2(1, 0)
        graph.nodes[center_neighbors[3]]["coord"] = Vec2(-1, 0)
    else:
        graph.nodes[center_neighbors[0]]["coord"] = Vec2(0, 1)
        graph.nodes[center_neighbors[3]]["coord"] = Vec2(0, -1)
        graph.nodes[center_neighbors[1]]["coord"] = Vec2(1, 0)
        graph.nodes[center_neighbors[2]]["coord"] = Vec2(-1, 0)

# Then fill in the corners
corners = [node for node in graph.nodes if is_corner(node)]
for corner in corners:
    adj_coords = [
        graph.nodes[neighbor]["coord"]
        for neighbor in graph.adj[corner]
        if "coord" in graph.nodes[neighbor]
    ]
    a, b = adj_coords[0], adj_coords[1]
    if abs(a.x) > abs(a.y):
        graph.nodes[corner]["coord"] = Vec2(a.x, b.y)
    else:
        graph.nodes[corner]["coord"] = Vec2(b.x, a.y)
    if graph.nodes[corner]["depth"] != 0:
        center_edge_nodes.add(corner)
# Then you can treat all the filled nodes as a new center
# From each edge node in the center square, there should only be one direction to expand in
# This way, you can fill out the next layer
# Then fill in the corners again
# Continue until the edge of the entire grid is reached
while True:
    next_center_edge_nodes = set()
    while center_edge_nodes:
        center_edge_node = center_edge_nodes.pop()
        center_edge_coord = graph.nodes[center_edge_node]["coord"]
        unlabelled_neighbor = [
            neighbor
            for neighbor in graph.adj[center_edge_node]
            if "coord" not in graph.nodes[neighbor]
        ][0]
        if abs(center_edge_coord.x) > abs(center_edge_coord.y):
            graph.nodes[unlabelled_neighbor]["coord"] = Vec2(
                center_edge_coord.x + (1 if center_edge_coord.x > 0 else -1),
                center_edge_coord.y,
            )
        else:
            graph.nodes[unlabelled_neighbor]["coord"] = Vec2(
                center_edge_coord.x,
                center_edge_coord.y + (1 if center_edge_coord.y > 0 else -1),
            )
        if graph.nodes[unlabelled_neighbor]["depth"] != 0:
            next_center_edge_nodes.add(unlabelled_neighbor)

    corners = [node for node in graph.nodes if is_corner(node)]
    for corner in corners:
        adj_coords = [
            graph.nodes[neighbor]["coord"]
            for neighbor in graph.adj[corner]
            if "coord" in graph.nodes[neighbor]
        ]
        a, b = adj_coords[0], adj_coords[1]
        if abs(a.x) > abs(a.y):
            graph.nodes[corner]["coord"] = Vec2(a.x, b.y)
        else:
            graph.nodes[corner]["coord"] = Vec2(b.x, a.y)
        if graph.nodes[corner]["depth"] != 0:
            next_center_edge_nodes.add(corner)
    if not next_center_edge_nodes:
        break
    center_edge_nodes = next_center_edge_nodes

print(list(graph.nodes.items()))
# Then, find the linear mapping that maps the lights to the correct coordinates
# Okay seems like homogeneous transformations might be involved here

# Finally apply the linear mapping to the light with ID 2026
