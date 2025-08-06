# Implement depth first search and the find the path from initial state to final state  
# multiple goal and single goal for both
# visualization of depth first search

import matplotlib.pyplot as plt
from collections import deque

def dfs(graph, start, visited=None):
    if visited is None:
        visited = []
    visited.append(start)
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
    return visited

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

def plot_tree(graph, dfs_order, shortest_path_nodes):
    pos = hierarchy_pos(graph, 'A')
    plt.figure(figsize=(10, 6))

    for node, neighbors in graph.items():
        for neighbor in neighbors:
            color = 'g' if shortest_path_nodes and node in shortest_path_nodes and neighbor in shortest_path_nodes and abs(shortest_path_nodes.index(node) - shortest_path_nodes.index(neighbor)) == 1 else 'k'
            width = 3 if color == 'g' else 1
            plt.plot([pos[node][0], pos[neighbor][0]], [pos[node][1], pos[neighbor][1]], color, linewidth=width)

    for node in graph.keys():
        if shortest_path_nodes and node in shortest_path_nodes:
            color = 'green'
        elif node in dfs_order:
            color = 'orange'
        else:
            color = 'lightgray'

        plt.scatter(*pos[node], color=color, s=700, zorder=3)
        plt.text(pos[node][0], pos[node][1], node, fontsize=12,
                 ha='center', va='center', color='white' if color in ['orange', 'green'] else 'black', fontweight='bold')

    plt.title("Depth First Search Traversal and Shortest Path")
    plt.axis("off")
    plt.show()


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

shortest = shortest_path(graph, 'A', 'H')
print("Shortest Path (A → G):", shortest)

plot_tree(graph, dfs_order, shortest)

