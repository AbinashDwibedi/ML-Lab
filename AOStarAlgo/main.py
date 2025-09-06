import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.patches import PathPatch
from matplotlib.path import Path

class Node:
    def __init__(self, name, node_type="OR"):
        self.name = name
        self.node_type = node_type
        self.cost = float("inf")
        self.children = []
        self.solved = False

    def add_child(self, node, cost):
        self.children.append((node, cost))

def AOStar(node, heuristic):
    if node.solved:
        return node.cost
    if not node.children:
        node.cost = heuristic.get(node.name, 0)
        node.solved = True
        return node.cost
    if node.node_type == "OR":
        best_cost = float("inf")
        best_child = None
        for (child, edge_cost) in node.children:
            child_cost = AOStar(child, heuristic) + edge_cost
            if best_cost > child_cost:
                best_cost = child_cost
                best_child = child
        node.best_choice = [best_child]
        node.cost = best_cost
    if node.node_type == "AND":
        total_cost = 0
        chosen_children = []
        for (child, edge_cost) in node.children:
            total_cost += AOStar(child, heuristic) + edge_cost
            chosen_children.append(child)
        node.best_choice = chosen_children
        node.cost = total_cost
    node.solved = True
    return node.cost

# Heuristic values
heuristic = {
    "Boil Water": 2,
    "Add Sugar": 1,
    "Tea Leaves": 3,
    "Tea Bag": 1
}

# Build tree
make_tea = Node("Make Tea", "AND")
boil_water = Node("Boil Water")
add_sugar = Node("Add Sugar")
tea_choice = Node("Choose Tea", "OR")
tea_leaves = Node("Tea Leaves")
tea_bag = Node("Tea Bag")

make_tea.add_child(boil_water, 1)
make_tea.add_child(add_sugar, 1)
make_tea.add_child(tea_choice, 0)
tea_choice.add_child(tea_leaves, 3)
tea_choice.add_child(tea_bag, 1)

# Run AO*
cost = AOStar(make_tea, heuristic)

# Build graph
G = nx.DiGraph()

def add_edges(node):
    for child, edge_cost in node.children:
        G.add_edge(node.name, child.name, cost=edge_cost)
        add_edges(child)

add_edges(make_tea)

# Collect best path edges
best_edges = []
def collect_best_edges(node):
    if hasattr(node, "best_choice"):
        for child in node.best_choice:
            best_edges.append((node.name, child.name))
            collect_best_edges(child)
collect_best_edges(make_tea)

# ----------- TREE LAYOUT FUNCTION -----------
def hierarchy_pos(G, root, width=2., vert_gap=0.4, vert_loc=0, xcenter=0.5):
    pos = {root: (xcenter, vert_loc)}
    children = list(G.successors(root))
    if len(children) != 0:
        dx = width / len(children) 
        nextx = xcenter - width/2 - dx/2
        for child in children:
            nextx += dx
            pos.update(hierarchy_pos(G, child, width=dx, 
                                     vert_gap=vert_gap, 
                                     vert_loc=vert_loc-vert_gap, 
                                     xcenter=nextx))
    return pos

# Get proper tree layout
pos = hierarchy_pos(G, "Make Tea")

# Draw graph
plt.figure(figsize=(8,6))
nx.draw_networkx_nodes(G, pos, node_color="lightblue", node_size=2000, edgecolors="black")
nx.draw_networkx_labels(G, pos, font_size=10, font_weight="bold")
nx.draw_networkx_edges(G, pos, edge_color="grey", arrows=True, connectionstyle="arc3,rad=0.05")
nx.draw_networkx_edge_labels(G, pos, edge_labels=nx.get_edge_attributes(G, 'cost'))

# Highlight best path in red
nx.draw_networkx_edges(G, pos, edgelist=best_edges, edge_color="red", width=2.5, arrows=True)

# ----------- ADD CURVED LINES FOR AND NODES -----------
def draw_and_connectors(node):
    if node.node_type == "AND" and len(node.children) > 1:
        child_names = [child.name for child, _ in node.children]
        xs = [pos[ch][0] for ch in child_names]
        ys = [pos[ch][1] for ch in child_names]
        min_x, max_x = min(xs), max(xs)
        avg_y = sum(ys)/len(ys)
        # Bezier curve path
        verts = [
            (min_x, avg_y),   # left
            ((min_x+max_x)/2, avg_y-0.1),  # control point
            (max_x, avg_y)    # right
        ]
        codes = [Path.MOVETO, Path.CURVE3, Path.CURVE3]
        path = Path(verts, codes)
        patch = PathPatch(path, facecolor="none", lw=2, ls="--", edgecolor="green")
        plt.gca().add_patch(patch)
    for child, _ in node.children:
        draw_and_connectors(child)

draw_and_connectors(make_tea)

plt.title(f"AO* Best Path (Cost = {cost})", fontsize=14, fontweight="bold")
plt.axis("off")
plt.show()
