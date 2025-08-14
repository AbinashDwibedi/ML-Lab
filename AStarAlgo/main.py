import matplotlib.pyplot as plt
import heapq

graph = {
    'S': [('B', 4), ('C', 3)],
    'B': [('F', 5), ('E', 12)],
    'F': [('G', 16)],
    'E': [('G', 5)],
    'C': [('E', 10), ('D', 7)],
    'D': [('E', 2)],
    'G': []
}

h = {
    'S': 10,
    'B': 8,
    'C': 5,
    'D': 3,
    'E': 2,
    'F': 6,
    'G': 0
}

# --- A* Algorithm ---
def a_star(start, goal):
    open_list = []
    heapq.heappush(open_list, (h[start], 0, start, [start]))
    closed = set()
    tree_edges = []

    while open_list:
        f, g, node, path = heapq.heappop(open_list)
        if node in closed:
            continue
        closed.add(node)

        if node == goal:
            return path, tree_edges

        for neighbor, cost in graph[node]:
            if neighbor not in closed:
                new_g = g + cost
                new_f = new_g + h[neighbor]
                heapq.heappush(open_list, (new_f, new_g, neighbor, path + [neighbor]))
                tree_edges.append((node, neighbor, cost))

    return None, tree_edges

# Run A*
path, tree_edges = a_star('S', 'G')
print("\nPath found:", " -> ".join(path))

# Calculate g-cost for each node in the path
path_costs = {}
total_cost = 0
for i in range(len(path)):
    if i > 0:
        for neigh, cost in graph[path[i-1]]:
            if neigh == path[i]:
                total_cost += cost
                break
    path_costs[path[i]] = total_cost

pos = {
    'S': (0, 0),
    'B': (-3, -3),
    'C': (3, -3),
    'F': (-4, -6),
    'E': (0, -6), 
    'D': (4, -6),
    'G': (0, -9)
}

# --- Draw ---
plt.figure(figsize=(8, 6))

for parent, child, cost in tree_edges:
    px, py = pos[parent]
    cx, cy = pos[child]
    mx, my = (px + cx) / 2, (py + cy) / 2

    # Highlight path edges
    if parent in path and child in path and path.index(child) == path.index(parent) + 1:
        edge_color = 'red'
        lw = 3
    else:
        edge_color = 'gray'
        lw = 2

    plt.plot([px, mx], [py, my], color=edge_color, linewidth=lw)
    plt.text(mx, my, str(cost), color='black', fontsize=9,
             ha='center', va='center', bbox=dict(facecolor='white', edgecolor='none', pad=0.5))

    dx, dy = cx - mx, cy - my
    plt.arrow(mx, my, dx, dy, length_includes_head=True,
              head_width=0.35, head_length=0.45,
              fc=edge_color, ec=edge_color, linewidth=lw)

# Draw nodes
for node, (x, y) in pos.items():
    if node == 'S':
        color = 'lightgreen'
    elif node == 'G':
        color = 'gold'
    else:
        color = 'lightblue'
    plt.scatter(x, y, s=1400, c=color, edgecolors='black', zorder=3)
    plt.text(x, y, node, ha='center', va='center', fontsize=10, fontweight='bold')

    # Show only total path cost (g) for path nodes
    if node in path_costs:
        plt.text(x, y - 0.4, f"cost={path_costs[node]}",
                 ha='center', va='top', fontsize=14, color='black')

plt.axis('off')
plt.title("A* Search Tree (Path Costs Only)", fontsize=14)
plt.show()
