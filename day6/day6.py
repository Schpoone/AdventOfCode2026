import pathlib
import sys

aoclib_path = pathlib.Path(__file__).parent.parent / "aoclib"
sys.path.append(str(aoclib_path.resolve()))
from aoclib import Vec2
import networkx as nx
import numpy as np

filename = "example1.txt"
# filename = "example2.txt"
filename = "input.txt"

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
def is_corner(node) -> bool:
    return (
        len(
            [
                neighbor
                for neighbor in graph.adj[node]
                if "coord" in graph.nodes[neighbor] and "coord" not in graph.nodes[node]
            ]
        )
        == 2
    )


def is_across_from_center(n1, n2) -> bool:
    """For n1 and n2 that are neighbors of some shared node C, figure out
    if they are across from each other (single shortest path goes through C)
    of if they are direct diagonals of each other (two shortest paths, one going through C and the other going around)
    """
    shortest_paths = list()
    for idx, path in enumerate(nx.shortest_simple_paths(graph, n1, n2)):
        if idx > 1:
            break
        shortest_paths.append(path)
    return len(shortest_paths[1]) > 3


# First, construct a coordinate mapping
# To do this, I think, start from the center, then fill out its neighbors
# Must make sure that center neighbors that end up opposite each other actually start that way
# I'm doing this by checking the shortest paths between the neighbors
# If the two shortest paths both have length 3, then they are not opposite each other (can go through center or through corner)
center_edge_nodes = set()
graph.nodes[center_node]["coord"] = Vec2(0, 0)
center_neighbors = list(graph.adj[center_node])
if is_across_from_center(center_neighbors[0], center_neighbors[1]):
    graph.nodes[center_neighbors[0]]["coord"] = Vec2(0, 1)
    graph.nodes[center_neighbors[1]]["coord"] = Vec2(0, -1)
    graph.nodes[center_neighbors[2]]["coord"] = Vec2(1, 0)
    graph.nodes[center_neighbors[3]]["coord"] = Vec2(-1, 0)
else:
    if is_across_from_center(center_neighbors[0], center_neighbors[2]):
        graph.nodes[center_neighbors[0]]["coord"] = Vec2(0, 1)
        graph.nodes[center_neighbors[2]]["coord"] = Vec2(0, -1)
        graph.nodes[center_neighbors[1]]["coord"] = Vec2(1, 0)
        graph.nodes[center_neighbors[3]]["coord"] = Vec2(-1, 0)
    else:
        graph.nodes[center_neighbors[0]]["coord"] = Vec2(0, 1)
        graph.nodes[center_neighbors[3]]["coord"] = Vec2(0, -1)
        graph.nodes[center_neighbors[1]]["coord"] = Vec2(1, 0)
        graph.nodes[center_neighbors[2]]["coord"] = Vec2(-1, 0)
if graph.nodes[center_neighbors[0]]["depth"] != 0:
    center_edge_nodes.update(center_neighbors)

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
        unlabelled_neighbors = [
            neighbor
            for neighbor in graph.adj[center_edge_node]
            if "coord" not in graph.nodes[neighbor]
        ]
        if len(unlabelled_neighbors) > 1:
            # Corner case
            labelled_neighbors = [
                neighbor
                for neighbor in graph.adj[center_edge_node]
                if "coord" in graph.nodes[neighbor]
            ]
            if is_across_from_center(unlabelled_neighbors[0], labelled_neighbors[0]):
                offset = center_edge_coord - graph.nodes[labelled_neighbors[0]]["coord"]
                graph.nodes[unlabelled_neighbors[0]]["coord"] = (
                    center_edge_coord + offset
                )
                offset = center_edge_coord - graph.nodes[labelled_neighbors[1]]["coord"]
                graph.nodes[unlabelled_neighbors[1]]["coord"] = (
                    center_edge_coord + offset
                )
            else:
                offset = center_edge_coord - graph.nodes[labelled_neighbors[1]]["coord"]
                graph.nodes[unlabelled_neighbors[0]]["coord"] = (
                    center_edge_coord + offset
                )
                offset = center_edge_coord - graph.nodes[labelled_neighbors[0]]["coord"]
                graph.nodes[unlabelled_neighbors[1]]["coord"] = (
                    center_edge_coord + offset
                )
            if graph.nodes[unlabelled_neighbors[0]]["depth"] != 0:
                next_center_edge_nodes.update(unlabelled_neighbors)
        else:
            unlabelled_neighbor = unlabelled_neighbors[0]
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

# Then, find the linear mapping that maps the lights to the correct coordinates
# Need homogeneous coordinates to account for translation
# Need to find matrix A = [[a,b,c],[d,e,f],[0,0,1]] such that A*[x1,y1,1]^T = [X1,Y1,1]^T
# Breaking down the linear equations, you can rearrange to solve for the missing entries in A:
# [
#   [x1,y1,1,0,0,0],
#   [0,0,0,x1,y1,1],
#   [x2,y2,1,0,0,0],
#   [0,0,0,x2,y2,1],
#   [x3,y3,1,0,0,0],
#   [0,0,0,x3,y3,1],
# ]
# * [a,b,c,d,e,f]^T
# = [X1,Y1,X2,Y2,X3,Y3]^T

v1 = graph.nodes["1"]["coord"]
v2 = graph.nodes["2"]["coord"]
v3 = graph.nodes["3"]["coord"]

if filename == "example1.txt":
    X1, Y1 = 11, 20
    X2, Y2 = 10, 22
    X3, Y3 = 12, 20
else:
    X1, Y1 = 47, 30
    X2, Y2 = 29, 59
    X3, Y3 = 56, 35

coeff_matrix = np.asmatrix(
    [
        [v1.x, v1.y, 1, 0, 0, 0],
        [0, 0, 0, v1.x, v1.y, 1],
        [v2.x, v2.y, 1, 0, 0, 0],
        [0, 0, 0, v2.x, v2.y, 1],
        [v3.x, v3.y, 1, 0, 0, 0],
        [0, 0, 0, v3.x, v3.y, 1],
    ]
)
mapped_coords = np.asmatrix([X1, Y1, X2, Y2, X3, Y3]).T
A_entries = coeff_matrix.I * mapped_coords
A = np.asmatrix(
    [
        [A_entries[0, 0], A_entries[1, 0], A_entries[2, 0]],
        [A_entries[3, 0], A_entries[4, 0], A_entries[5, 0]],
        [0, 0, 1],
    ]
)


# Finally apply the linear mapping to the light with ID 2026
if filename == "example1.txt":
    v7 = graph.nodes["7"]["coord"]
    print(A * np.asmatrix([v7.x, v7.y, 1]).T)
else:
    v2026 = graph.nodes["2026"]["coord"]
    print(A * np.asmatrix([v2026.x, v2026.y, 1]).T)
