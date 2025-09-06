import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.patches import PathPatch, Patch
from matplotlib.path import Path

class Node:
    def __init__(self, name, node_type="OR"):
        self.name = name
        self.node_type = node_type
        self.children = []
        self.cost = float("inf")
        self.best_choice = None
        self.solved = False

    def add_child(self, node, cost):
        self.children.append((node, cost))

def AOStar(node, heuristic):
    if node.solved:
        return node.cost
    if not node.children:
        node.cost = heuristic.get(node.name, 0)
        node.best_choice = []
        node.solved = True
        return node.cost
    if node.node_type == "OR":
        best_cost = float("inf")
        best_child = None
        for (child, edge_cost) in node.children:
            c_cost = AOStar(child, heuristic) + edge_cost
            if c_cost < best_cost:
                best_cost = c_cost
                best_child = child
        node.best_choice = [best_child]
        node.cost = best_cost
    elif node.node_type == "AND":
        total = 0
        chosen = []
        for (child, edge_cost) in node.children:
            c_cost = AOStar(child, heuristic) + edge_cost
            total += c_cost
            chosen.append(child)
        node.best_choice = chosen
        node.cost = total
    node.solved = True
    return node.cost

heuristic = {
    "C": 3, "D": 2, "E": 5,
    "G": 1, "H": 4, "I": 2, "J": 3, "K": 2
}

A = Node("A", "AND")
B = Node("B", "OR")
C = Node("C")
D = Node("D")
E = Node("E")
F = Node("F", "AND")
G = Node("G")
H = Node("H")
I = Node("I", "OR")
J = Node("J")
K = Node("K")

A.add_child(B, 1)
A.add_child(F, 2)
A.add_child(I, 1)
B.add_child(C, 2)
B.add_child(D, 3)
B.add_child(E, 1)
F.add_child(G, 2)
F.add_child(H, 3)
I.add_child(J, 2)
I.add_child(K, 1)

root = A
total_cost = AOStar(root, heuristic)

Gx = nx.DiGraph()
def add_edges_to_graph(node):
    Gx.add_node(node.name, node_obj=node, type=node.node_type, cost=node.cost)
    for child, ec in node.children:
        Gx.add_edge(node.name, child.name, cost=ec)
        add_edges_to_graph(child)
add_edges_to_graph(root)

solution_nodes = set()
solution_edges = set()
def collect_solution(node):
    solution_nodes.add(node.name)
    if node.best_choice:
        for child in node.best_choice:
            solution_edges.add((node.name, child.name))
            collect_solution(child)
collect_solution(root)

def hierarchy_pos(G, root, width=2., vert_gap=0.6, vert_loc=0., xcenter=0.5):
    pos = {root: (xcenter, vert_loc)}
    children = list(G.successors(root))
    if len(children) == 0:
        return pos
    dx = width / len(children)
    nextx = xcenter - width/2 - dx/2
    for child in children:
        nextx += dx
        pos.update(hierarchy_pos(G, child, width=dx, vert_gap=vert_gap,
                                 vert_loc=vert_loc-vert_gap, xcenter=nextx))
    return pos

pos = hierarchy_pos(Gx, root.name, width=3., vert_gap=0.8, vert_loc=0, xcenter=0.5)

plt.figure(figsize=(10, 8))
ax = plt.gca()

node_colors = ["lightgreen" if n in solution_nodes else "lightblue" for n in Gx.nodes()]
labels = {n_name: f"{n_name}\n{data['type']}\n{data['cost']:.1f}" for n_name, data in Gx.nodes(data=True)}

nx.draw_networkx_nodes(Gx, pos, node_color=node_colors, node_size=2200, edgecolors="black")
nx.draw_networkx_labels(Gx, pos, labels=labels, font_size=10, font_weight="bold")

nx.draw_networkx_edges(Gx, pos, edgelist=Gx.edges(), edge_color="grey", arrows=True, connectionstyle="arc3,rad=0.08", width=1.2)
if solution_edges:
    nx.draw_networkx_edges(Gx, pos, edgelist=list(solution_edges), edge_color="red", width=3.0, arrows=True, connectionstyle="arc3,rad=0.08")

edge_labels = nx.get_edge_attributes(Gx, 'cost')
nx.draw_networkx_edge_labels(Gx, pos, edge_labels=edge_labels, font_size=9)

def draw_and_connectors(node):
    if node.node_type == "AND" and len(node.children) > 1:
        parent_pos = pos[node.name]
        child_names = [child.name for (child, _) in node.children]
        child_positions = [pos[c] for c in child_names]
        
        parent_y = parent_pos[1]
        children_y = child_positions[0][1]
        arc_y = (parent_y + children_y) / 2
        
        xs = [p[0] for p in child_positions]
        min_x, max_x = min(xs), max(xs)
        
        verts = [(min_x, arc_y), ((min_x + max_x) / 2, arc_y - 0.1), (max_x, arc_y)]
        codes = [Path.MOVETO, Path.CURVE3, Path.CURVE3]
        path = Path(verts, codes)
        
        is_solution_branch = node.name in solution_nodes and all(c in solution_nodes for c in child_names)
        line_color = "red" if is_solution_branch else "black"
        line_width = 3.0 if is_solution_branch else 1.5
        
        patch = PathPatch(path, facecolor="none", lw=line_width, edgecolor=line_color)
        ax.add_patch(patch)

    for child, _ in node.children:
        draw_and_connectors(child)

draw_and_connectors(root)

legend_items = [
    Patch(facecolor="lightgreen", edgecolor="black", label="Solution Nodnode_colors = ["lightgreen" if n in solution_nodes else "lightblue" for n in Gx.nodes()]
labels = {n_name: f"{n_name}\n{data['type']}\n{data['cost']:.1f}" for n_name, data in Gx.nodes(data=True)}

nx.draw_networkx_nodes(Gx, pos, node_color=node_colors, node_size=2200, edgecolors="black")
nx.draw_networkx_labels(Gx, pos, labels=labels, font_size=10, font_weight="bold")

nx.draw_networkx_edges(Gx, pos, edgelist=Gx.edges(), edge_color="grey", arrows=True, connectionstyle="arc3,rad=0.08", width=1.2)
if solution_edges:
    nx.draw_networkx_edges(Gx, pos, edgelist=list(solution_edges), edge_color="red", width=3.0, arrows=True, connectionstyle="arc3,rad=0.08")

edge_labels = nx.get_edge_attributes(Gx, 'cost')
nx.draw_networkx_edge_labels(Gx, pos, edge_labels=edge_labels, font_size=9)

def draw_and_connectors(node):
    if node.node_type == "AND" and len(node.children) > 1:
        parent_pos = pos[node.name]
        child_names = [child.name for (child, _) in node.children]
        child_positions = [pos[c] for c in child_names]
        
        parent_y = parent_pos[1]
        children_y = child_positions[0][1]
        arc_y = (parent_y + children_y) / 2
        
        xs = [p[0] for p in child_positions]
        min_x, max_x = min(xs), max(xs)
        
        verts = [(min_x, arc_y), ((min_x + max_x) / 2, arc_y - 0.1), (max_x, arc_y)]
        codes = [Path.MOVETO, Path.CURVE3, Path.CURVE3]
        path = Path(verts, codes)
        
        is_solution_branch = node.name in solution_nodes and all(c in solution_nodes for c in child_names)
        line_color = "red" if is_solution_branch else "black"
        line_width = 3.0 if is_solution_branch else 1.5
        
        patch = PathPatch(path, facecolor="none", lw=line_width, edgecolor=line_color)
        ax.add_patch(patch)

    for child, _ in node.children:
        draw_and_connectors(child)

draw_and_connectors(root)

legend_items = [
    Patch(facecolor="lightgreen", edgecolor="black", label="Solution Node"),
    Patch(facecolor="lightblue", edgecolor="black", label="Other Node"),
    Patch(facecolor="none", edgecolor="red", lw=3, label="Solution Path"),
    Patch(facecolor="none", edgecolor="black", lw=1.5, label="AND Connector")
]
plt.legend(handles=legend_items, loc="lower center", bbox_to_anchor=(0.5, -0.15), ncol=2)

plt.title(f"AO* Graph — root={root.name}  (total cost = {total_cost:.2f})", fontsize=14)
plt.axis("off")
plt.tight_layout()
plt.show()e"),
    Patch(facecolor="lightblue", edgecolor="black", label="Other Node"),
    Patch(facecolor="none", edgecolor="red", lw=3, label="Solution Path"),
    Patch(facecolor="none", edgecolor="black", lw=1.5, label="AND Connector")
]
plt.legend(handles=legend_items, loc="lower center", bbox_to_anchor=(0.5, -0.15), ncol=2)

plt.title(f"AO* Graph — root={root.name}  (total cost = {total_cost:.2f})", fontsize=14)
plt.axis("off")
plt.tight_layout()
plt.show()