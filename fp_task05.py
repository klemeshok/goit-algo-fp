# Лемешок Костянтин. Фінальний проєкт з курсу "Алгоритми та структури даних"

# Завдання 5. Візуалізація обходу бінарного дерева

# Використовуючи код із завдання 4 для побудови бінарного дерева, необхідно створити програму на Python, яка візуалізує обходи дерева: у глибину та в ширину.
# Вона повинна відображати кожен крок у вузлах з різними кольорами, використовуючи 16-систему RGB (приклад #1296F0). Кольори вузлів мають змінюватися від темних до світлих відтінків, залежно від послідовності обходу. Кожен вузол при його відвідуванні має отримувати унікальний колір, який візуально відображає порядок обходу.
# Примітка. Використовуйте стек та чергу, НЕ рекурсію

# Критерії прийняття
# - Програмно реалізовано алгоритми DFS і BFS для візуалізації обходу дерева в глибину та в ширину. Використано стек та чергу.
# - Кольори вузлів змінюються від темних до світлих відтінків залежно від порядку обходу.


import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

class Node:
    def __init__(self, key, color="#1296F0"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph

def draw_tree(tree_root, title="Binary Tree"):
    """
    Visualizes the binary tree using NetworkX.
    """
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors) # type: ignore
    plt.show()

# --- New Logic for Task 5 ---

def generate_color_gradient(steps):
    """
    Generates a list of hex color codes fading from dark blue to light blue.
    """
    colors = []
    for i in range(steps):
        # Interpolate between Dark Blue (#112288) and Light Blue (#99CCFF)
        r = int(17 + (153 - 17) * (i / max(1, steps - 1)))
        g = int(34 + (204 - 34) * (i / max(1, steps - 1)))
        b = int(136 + (255 - 136) * (i / max(1, steps - 1)))
        colors.append(f"#{r:02X}{g:02X}{b:02X}")
    return colors

def count_nodes(node):
    """
    Helper to count total nodes to prepare the gradient.
    """
    if not node:
        return 0
    return 1 + count_nodes(node.left) + count_nodes(node.right)

def visualize_dfs(root):
    """
    Performs Depth-First Search using a Stack and visualizes the traversal order.
    """
    if not root:
        return

    # Generate colors
    total_nodes = count_nodes(root)
    colors = generate_color_gradient(total_nodes)
    
    # Use a list as a Stack
    stack = [root]
    visited_order = []
    
    while stack:
        node = stack.pop()
        visited_order.append(node)
        
        # Push Right first, so Left is processed first (LIFO)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    # Assign colors based on order
    for i, node in enumerate(visited_order):
        node.color = colors[i]
        
    draw_tree(root, title=f"DFS Traversal (Stack) - {total_nodes} steps")

def visualize_bfs(root):
    """
    Performs Breadth-First Search using a Queue and visualizes the traversal order.
    """
    if not root:
        return

    # Generate colors
    total_nodes = count_nodes(root)
    colors = generate_color_gradient(total_nodes)
    
    # Use deque as a Queue
    queue = deque([root])
    visited_order = []
    
    while queue:
        node = queue.popleft()
        visited_order.append(node)
        
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    # Assign colors based on order
    for i, node in enumerate(visited_order):
        node.color = colors[i]
        
    draw_tree(root, title=f"BFS Traversal (Queue) - {total_nodes} steps")

if __name__ == "__main__":
    # Create the tree manually
    root = Node(0)
    root.left = Node(4) # type: ignore
    root.right = Node(1) # type: ignore
    root.left.left = Node(5) # type: ignore
    root.left.right = Node(10) # type: ignore
    root.right.left = Node(3) # type: ignore
    
    # Visualize Depth-First Search
    print("Visualizing DFS...")
    visualize_dfs(root)
    
    # Visualize Breadth-First Search
    print("Visualizing BFS...")
    visualize_bfs(root)