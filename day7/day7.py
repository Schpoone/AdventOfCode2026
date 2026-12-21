import pathlib
import sys

aoclib_path = pathlib.Path(__file__).parent.parent / "aoclib"
sys.path.append(str(aoclib_path.resolve()))
from aoclib import Vec2
import networkx as nx
import matplotlib.pyplot as plt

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
        offset = Vec2(int(x), int(y))
        if has_coords(src):
            locations[location] = locations[src] + offset
    else:
        location, _, _, src1, _, src2 = line.strip().split()
        if not has_coords(src1) or not has_coords(src2):
            return
        v1, v2 = locations[src1], locations[src2]
        locations[location] = Vec2(v1.x / 2, v1.y / 2) + Vec2(v2.x / 2, v2.y / 2)


# TODO: stop brute forcing it
while not has_coords("SHOVEL"):
    for line in lines:
        parse_instruction(line)

print("Part 1:", locations["SHOVEL"])

# Part 2:
VISUALIZATION = False

G = nx.MultiGraph()
locations = dict()
for line in lines:
    if "at" in line:
        location, _, _, coords = line.strip().split()
        x, y = coords.split(",")
        G.add_node(location, coords=Vec2(int(x), int(y)))
    elif "from" in line:
        location, _, coord, _, src = line.strip().split()
        x, y = coord.split(",")
        offset = Vec2(int(x), int(y))
        G.add_edge(
            location, src, kind="from", location=location, src=src, offset=offset
        )
    else:
        location, _, _, src1, _, src2 = line.strip().split()
        G.add_edge(
            location, src1, kind="between", location=location, src1=src1, src2=src2
        )
        G.add_edge(
            location, src2, kind="between", location=location, src1=src1, src2=src2
        )

component = nx.node_connected_component(G, "X")
outside_component = [node for node in G.nodes.keys() if node not in component]
for node in outside_component:
    G.remove_node(node)


# Find and cache nodes that have the same coordinates derived from the "between" relationship
# If there are two sets of "between" relationships where two of the nodes are the same,
# then the differing node must be the same between the two sets,
# i.e. if B is between A and C and B is between A and D, then C == D
# similarly, if B is between A and C and D is between A and C, then B == D
equivalent = set()
between_edges = [
    edge_data for edge_data in G.edges.values() if edge_data["kind"] == "between"
]
for edge_data in between_edges:
    location, src1, src2 = edge_data["location"], edge_data["src1"], edge_data["src2"]
    for other_edge_data in between_edges:
        other_location, other_src1, other_src2 = (
            other_edge_data["location"],
            other_edge_data["src1"],
            other_edge_data["src2"],
        )
        if location == other_location and src1 == other_src1 and src2 == other_src2:
            continue
        if location == other_location and src1 == other_src1:
            equivalent.add((src2, other_src2))
        elif location == other_location and src2 == other_src2:
            equivalent.add((src1, other_src1))
        elif src1 == other_src1 and src2 == other_src2:
            equivalent.add((location, other_location))

        # The sources are symmetric so check for this
        other_src1, other_src2 = other_src2, other_src1
        if location == other_location and src1 == other_src1:
            equivalent.add((src2, other_src2))
        elif location == other_location and src2 == other_src2:
            equivalent.add((src1, other_src1))
        elif src1 == other_src1 and src2 == other_src2:
            equivalent.add((location, other_location))

# Try filling out coordinates starting from the ones already filled
filled = set([node for node in G.nodes.keys() if G.nodes[node].get("coords")])
if VISUALIZATION:
    initial_nodes = set(
        [node for node in G.nodes.keys() if G.nodes[node].get("coords")]
    )
while "X" not in filled:
    filled_size = len(filled)

    # Fill in basic cases
    for _, _, key, edge_data in G.edges.data(keys=True):
        if edge_data["kind"] == "from":
            location, src, offset = (
                edge_data["location"],
                edge_data["src"],
                edge_data["offset"],
            )
            if location in filled and src not in filled:
                G.nodes[src]["coords"] = G.nodes[location]["coords"] - offset
                if not VISUALIZATION:
                    edge_data["kind"] = "done"
                filled.add(src)
            elif src in filled and location not in filled:
                G.nodes[location]["coords"] = G.nodes[src]["coords"] + offset
                if not VISUALIZATION:
                    edge_data["kind"] = "done"
                filled.add(location)
        elif edge_data["kind"] == "between":
            location, src1, src2 = (
                edge_data["location"],
                edge_data["src1"],
                edge_data["src2"],
            )
            if location in filled and src1 in filled and src2 not in filled:
                G.nodes[src2]["coords"] = (
                    2 * G.nodes[location]["coords"] - G.nodes[src1]["coords"]
                )
                if not VISUALIZATION:
                    G.edges[location, src1, key]["kind"] = "done"
                    G.edges[location, src2, key]["kind"] = "done"
                filled.add(src2)
            elif location in filled and src2 in filled and src1 not in filled:
                G.nodes[src1]["coords"] = (
                    2 * G.nodes[location]["coords"] - G.nodes[src2]["coords"]
                )
                if not VISUALIZATION:
                    G.edges[location, src1, key]["kind"] = "done"
                    G.edges[location, src2, key]["kind"] = "done"
                filled.add(src1)
            elif src1 in filled and src2 in filled and location not in filled:
                v1, v2 = G.nodes[src1]["coords"], G.nodes[src2]["coords"]
                G.nodes[location]["coords"] = Vec2(v1.x / 2, v1.y / 2) + Vec2(
                    v2.x / 2, v2.y / 2
                )
                if not VISUALIZATION:
                    G.edges[location, src1, key]["kind"] = "done"
                    G.edges[location, src2, key]["kind"] = "done"
                filled.add(location)

    # Fill in cases where B is between A and C, E is between D and F
    # and A -> D and C -> F have the same offsets, thus B + offset = E
    for _, _, edge_data1 in G.edges.data():
        if edge_data1["kind"] != "from":
            continue
        D, A, offset1 = edge_data1["location"], edge_data1["src"], edge_data1["offset"]
        for _, _, edge_data2 in G.edges.data():
            if edge_data2["kind"] != "from":
                continue
            F, C, offset2 = (
                edge_data2["location"],
                edge_data2["src"],
                edge_data2["offset"],
            )
            if offset1 == -offset2:
                F, C = C, F
            elif offset1 != offset2:
                continue
            if A == C or A == F or D == C or D == F:
                continue
            for node in G.nodes.keys():
                if (
                    G.has_edge(node, A)
                    and G.has_edge(node, C)
                    and G.get_edge_data(node, A, 0)["kind"] == "between"
                    and G.get_edge_data(node, A, 0)["location"] == node
                    and G.get_edge_data(node, C, 0)["kind"] == "between"
                    and G.get_edge_data(node, C, 0)["location"] == node
                    and G.get_edge_data(node, A, 0)["src1"]
                    == G.get_edge_data(node, C, 0)["src1"]
                    and G.get_edge_data(node, A, 0)["src2"]
                    == G.get_edge_data(node, C, 0)["src2"]
                ):
                    B = node
                    break
            else:
                continue
            for node in G.nodes.keys():
                if (
                    G.has_edge(node, D)
                    and G.has_edge(node, F)
                    and G.get_edge_data(node, D, 0)["kind"] == "between"
                    and G.get_edge_data(node, D, 0)["location"] == node
                    and G.get_edge_data(node, F, 0)["kind"] == "between"
                    and G.get_edge_data(node, F, 0)["location"] == node
                    and G.get_edge_data(node, D, 0)["src1"]
                    == G.get_edge_data(node, F, 0)["src1"]
                    and G.get_edge_data(node, D, 0)["src2"]
                    == G.get_edge_data(node, F, 0)["src2"]
                ):
                    E = node
                    break
            else:
                continue
            if B in filled and E not in filled:
                G.nodes[E]["coords"] = G.nodes[B]["coords"] + offset1
                filled.add(E)
            elif E in filled and B not in filled:
                G.nodes[B]["coords"] = G.nodes[E]["coords"] - offset1
                filled.add(B)

    # Fill in equivalent nodes
    for node1, node2 in equivalent:
        if node1 in filled and node2 not in filled:
            G.nodes[node2]["coords"] = G.nodes[node1]["coords"]
            filled.add(node2)
        if node2 in filled and node1 not in filled:
            G.nodes[node1]["coords"] = G.nodes[node2]["coords"]
            filled.add(node1)

    # Manually fill in cases with transitive "between" edges so you can split the shared line into geometric thirds or more
    # TODO: this seems logically sound but it makes my answer wrong for some reason
    # if "FMPTFC" in filled and "NKP" in filled:
    #     src1, src2 = G.nodes["FMPTFC"]["coords"], G.nodes["NKP"]["coords"]
    #     if "CTPPTT" not in filled:
    #         G.nodes["CTPPTT"]["coords"] = Vec2(
    #             src1.x * 2 / 3 + src2.x / 3, src1.y * 2 / 3 + src2.y / 3
    #         )
    #     if "GBSHBT" not in filled:
    #         G.nodes["GBSHBT"]["coords"] = Vec2(
    #             src1.x / 3 + src2.x * 2 / 3, src1.y / 3 + src2.y * 2 / 3
    #         )
    #     filled.update(["CTPPTT", "GBSHBT"])

print("Part 2:", G.nodes["X"]["coords"])


if VISUALIZATION:
    pos = nx.kamada_kawai_layout(G)
    colors = [
        (
            "#aaaaaa"
            if node in initial_nodes
            else (
                "#55ff55"
                if node in filled
                and node_data["coords"].x.is_integer()
                and node_data["coords"].y.is_integer()
                else "#1f78b4" if node in filled else "#ff5555"
            )
        )
        for node, node_data in G.nodes.items()
    ]
    labels = {
        node: (
            f"{node} ({node_data['coords'].x},{node_data['coords'].y})"
            if node in filled
            else node
        )
        for node, node_data in G.nodes.items()
    }
    edge_colors = [
        "#ff5555" if G.get_edge_data(*edge)["kind"] == "between" else "#5555ff"
        for edge in G.edges.keys()
    ]
    nx.draw_networkx(
        G, pos=pos, node_color=colors, labels=labels, edge_color=edge_colors
    )
    plt.show()
