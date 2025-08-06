import matplotlib.pyplot as plt
from collections import deque

# Define the tree as adjacency list
tree = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': []
}

start = 'A'
goal = 'G'

def bfs(tree, start, goal):
    visited = set()
    queue = deque([start])
    parent = {start: None}

    while queue:
        current = queue.popleft()
        visited.add(current)

        if current == goal:
            break

        for neighbor in tree[current]:
            if neighbor not in visited and neighbor not in queue:
                parent[neighbor] = current
                queue.append(neighbor)

    # Reconstruct path
    path = []
    if goal in parent:
        curr = goal
        while curr is not None:
            path.append(curr)
            curr = parent[curr]
        path.reverse()
    return path, visited

path, visited = bfs(tree, start, goal)

# Assign manual (x, y) positions to each node for plotting
positions = {
    'A': (0, 3),
    'B': (-1.5, 2),
    'C': (1.5, 2),
    'D': (-2, 1),
    'E': (-1, 1),
    'F': (1.5, 1),
    'G': (-1, 0)
}

# Draw the tree
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patheffects import withStroke

def draw_tree(tree, path, visited, positions, start, goal):
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_title("Breadth First Search Tree Traversal", fontsize=16, fontweight='bold')
    ax.axis('off')

    # Draw arrows (edges)
    for parent, children in tree.items():
        for child in children:
            x0, y0 = positions[parent]
            x1, y1 = positions[child]

            is_path_edge = any(path[i] == parent and path[i + 1] == child for i in range(len(path) - 1))

            # Add arrow
            ax.annotate("",
                        xy=(x1, y1), xycoords='data',
                        xytext=(x0, y0), textcoords='data',
                        arrowprops=dict(
                            arrowstyle="Fancy,tail_width=0.5",
                            color='royalblue' if is_path_edge else 'gray',
                            lw=2.8 if is_path_edge else 1,
                            linestyle='-' if is_path_edge else '--',
                            alpha=0.8,
                        ))

    # Draw nodes
    for node, (x, y) in positions.items():
        if node == start:
            color = '#34c759'
            label = f"{node}\nStart"
        elif node == goal:
            color = '#ff3b30'
            label = f"{node}\nGoal"
        elif node in path:
            color = '#007aff'
            label = f"{node}\nPath"
        elif node in visited:
            color = '#5ac8fa'
            label = f"{node}\nVisited"
        else:
            color = '#8e8e93'
            label = f"{node}"

        # Draw circle with shadow
        circle = plt.Circle((x, y), 0.23, color=color, zorder=3,
                            path_effects=[withStroke(linewidth=3, foreground='black')])
        ax.add_patch(circle)

        # Text with bold shadow
        ax.text(x, y, label, ha='center', va='center',
                fontsize=10, fontweight='bold', color='white',
                path_effects=[withStroke(linewidth=1.5, foreground='black')],
                zorder=4)

    # Set bounds and layout
    all_x = [pos[0] for pos in positions.values()]
    all_y = [pos[1] for pos in positions.values()]
    x_margin = 1
    y_margin = 1
    ax.set_xlim(min(all_x) - x_margin, max(all_x) + x_margin)
    ax.set_ylim(min(all_y) - y_margin, max(all_y) + y_margin)
    ax.set_aspect('equal', adjustable='box')

    # Legend
    legend_patches = [
        mpatches.Patch(color='#34c759', label='Start Node'),
        mpatches.Patch(color='#ff3b30', label='Goal Node'),
        mpatches.Patch(color='#007aff', label='Path Node'),
        mpatches.Patch(color='#5ac8fa', label='Visited Node'),
        mpatches.Patch(color='#8e8e93', label='Unvisited Node'),
    ]
    ax.legend(handles=legend_patches, loc='lower right', fontsize=10, frameon=True)

    plt.tight_layout()
    plt.show()

draw_tree(tree, path, visited, positions, start, goal)
