import matplotlib.pyplot as plt
from collections import deque

# DFS function
def dfs(graph, start, visited=None):
    if visited is None:
        visited = []
    visited.append(start)
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
    return visited

# BFS to get shortest path
def shortest_path(graph, start, goal):
    queue = deque([[start]])
    visited = set()

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)
            for neighbor in graph[node]:
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)
    return None

# Tree layout positions
def hierarchy_pos(graph, root, width=1.0, vert_gap=0.3, vert_loc=0, xcenter=0.5, pos=None, parent=None):
    if pos is None:
        pos = {}
    children = graph.get(root, [])

    if parent is not None:
        children = [c for c in children if c != parent]

    if children:
        dx = width / len(children)
        nextx = xcenter - width / 2 - dx / 2
        for child in children:
            nextx += dx
            pos = hierarchy_pos(graph, child, width=dx, vert_gap=vert_gap,
                                vert_loc=vert_loc - vert_gap, xcenter=nextx,
                                pos=pos, parent=root)
    pos[root] = (xcenter, vert_loc)
    return pos

# Plot tree (supports multiple goal paths)
def plot_tree(graph, dfs_order, paths):
    pos = hierarchy_pos(graph, 'A')
    plt.figure(figsize=(10, 6))

    # path_colors = ['#27ae60', '#e67e22', '#8e44ad', '#f1c40f', '#e74c3c', '#1abc9c']  # Multiple path colors
    path_colors = [ '#1abc9c']  # Mul

    # Draw edges
    for node, neighbors in graph.items():
        for neighbor in neighbors:
            edge_color = '#7f8c8d'
            edge_width = 1

            for idx, path in enumerate(paths):
                if node in path and neighbor in path and abs(path.index(node) - path.index(neighbor)) == 1:
                    edge_color = path_colors[idx % len(path_colors)]
                    edge_width = 3
                    break

            plt.plot([pos[node][0], pos[neighbor][0]], [pos[node][1], pos[neighbor][1]], edge_color, linewidth=edge_width)

    # Draw nodes
    for node in graph.keys():
        node_color = '#3498db' if node in dfs_order else '#bdc3c7'

        for idx, path in enumerate(paths):
            if node in path:
                node_color = path_colors[idx % len(path_colors)]
                break

        plt.scatter(*pos[node], color=node_color, s=700, zorder=3)
        plt.text(pos[node][0], pos[node][1], node, fontsize=12,
                 ha='center', va='center', color='white' if node_color != '#bdc3c7' else 'black', fontweight='bold')

    plt.title("DFS Traversal with Multiple Goal Shortest Paths")
    plt.axis("off")
    plt.show()


# Example graph

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F','G'],
    'D': [],
    'E': ['H'],
    'F': [],
    'G': [],
    'H':[],
}

dfs_order = dfs(graph, 'A')
print("DFS Traversal Order:", dfs_order)

# Multiple goals
goals = ['G', 'F', 'D', 'H']
paths = [shortest_path(graph, 'A', goal) for goal in goals if shortest_path(graph, 'A', goal)]

print("Paths for goals:", paths)

plot_tree(graph, dfs_order, paths)

