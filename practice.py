import matplotlib.pyplot as plt

# Define tree as adjacency list (undirected)
tree = {
    1: [2, 3],
    2: [1, 4, 5],
    3: [1, 6, 7],
    4: [2],
    5: [2, 8, 9],
    6: [3],
    7: [3],
    8: [5],
    9: [5]
}

start = 8
end = 7

# DFS to find path from start to end
def find_path(tree, start, end, path=[]):
    path = path + [start]
    if start == end:
        return path
    for node in tree.get(start, []):
        if node not in path:
            new_path = find_path(tree, node, end, path)
            if new_path:
                return new_path
    return None

path = find_path(tree, start, end)
print("Unique path:", path)

# --- For plotting ---

# Assign positions manually or automatically (simple layout)
positions = {
    1: (0, 3),
    2: (-1, 2),
    3: (1, 2),
    4: (-2, 1),
    5: (0, 1),
    6: (2, 1),
    7: (2, 0),
    8: (-1, 0),
    9: (1, 0)
}

plt.figure(figsize=(8,6))

# Draw all edges
for node, neighbors in tree.items():
    for nbr in neighbors:
        # To avoid double drawing, draw only if nbr > node
        if nbr > node:
            x_values = [positions[node][0], positions[nbr][0]]
            y_values = [positions[node][1], positions[nbr][1]]
            plt.plot(x_values, y_values, 'gray', linewidth=1)

# Draw nodes
for node, (x, y) in positions.items():
    color = 'orange' if node in path else 'lightgray'
    size = 300 if node in path else 100
    plt.scatter(x, y, s=size, c=color, zorder=5)
    plt.text(x, y+0.1, str(node), fontsize=12, ha='center')

# Highlight edges on the path in red
for i in range(len(path)-1):
    n1, n2 = path[i], path[i+1]
    x_values = [positions[n1][0], positions[n2][0]]
    y_values = [positions[n1][1], positions[n2][1]]
    plt.plot(x_values, y_values, 'red', linewidth=3)

# Highlight start and end nodes
plt.scatter(*positions[start], s=400, c='green', label='Start', zorder=6)
plt.scatter(*positions[end], s=400, c='blue', label='End', zorder=6)

plt.title(f"Unique path in tree from {start} to {end}")
plt.axis('off')
plt.legend()
plt.show()
