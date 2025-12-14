# Лемешок Костянтин. Фінальний проєкт з курсу "Алгоритми та структури даних"

# Завдання 4. Візуалізація піраміди

# Наступний код виконує побудову бінарних дерев. Виконайте аналіз коду, щоб зрозуміти, як він працює.

# import uuid

# import networkx as nx
# import matplotlib.pyplot as plt


# class Node:
#   def __init__(self, key, color="skyblue"):
#     self.left = None
#     self.right = None
#     self.val = key
#     self.color = color # Додатковий аргумент для зберігання кольору вузла
#     self.id = str(uuid.uuid4()) # Унікальний ідентифікатор для кожного вузла


# def add_edges(graph, node, pos, x=0, y=0, layer=1):
#   if node is not None:
#     graph.add_node(node.id, color=node.color, label=node.val) # Використання id та збереження значення вузла
#     if node.left:
#       graph.add_edge(node.id, node.left.id)
#       l = x - 1 / 2 ** layer
#       pos[node.left.id] = (l, y - 1)
#       l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
#     if node.right:
#       graph.add_edge(node.id, node.right.id)
#       r = x + 1 / 2 ** layer
#       pos[node.right.id] = (r, y - 1)
#       r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
#   return graph


# def draw_tree(tree_root):
#   tree = nx.DiGraph()
#   pos = {tree_root.id: (0, 0)}
#   tree = add_edges(tree, tree_root, pos)

#   colors = [node[1]['color'] for node in tree.nodes(data=True)]
#   labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)} # Використовуйте значення вузла для міток

#   plt.figure(figsize=(8, 5))
#   nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
#   plt.show()


# # Створення дерева
# root = Node(0)
# root.left = Node(4)
# root.left.left = Node(5)
# root.left.right = Node(10)
# root.right = Node(1)
# root.right.left = Node(3)

# # Відображення дерева
# draw_tree(root)

# Використовуючи як базу цей код, побудуйте функцію, що буде візуалізувати бінарну купу.
# Примітка. Суть завдання полягає у створенні дерева із купи.

# Критерії прийняття
# - Код виконується. Функція візуалізує бінарну купу.


import uuid
import networkx as nx
import matplotlib.pyplot as plt
import heapq

class Node:
    def __init__(self, key, color="skyblue"):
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

def draw_tree(tree_root):
    """
    Main function to draw the tree structure using NetworkX and Matplotlib.
    """
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors) # type: ignore
    plt.show()

# --- New logic ---

def heap_to_tree(heap_list, index=0):
    """
    Recursively converts a binary heap (list) into a tree of Nodes.
    Args:
        heap_list (list): The list representing the heap.
        index (int): The current index in the list.
    Returns:
        Node: The root node of the constructed tree (or subtree).
    """
    if index >= len(heap_list):
        return None

    # Create Node for current element
    new_node = Node(heap_list[index])

    # Recursively create the left child (index 2*i + 1)
    left_index = 2 * index + 1
    new_node.left = heap_to_tree(heap_list, left_index) # type: ignore

    # Recursively create the right child (index 2*i + 2)
    right_index = 2 * index + 2
    new_node.right = heap_to_tree(heap_list, right_index) # type: ignore

    return new_node

def draw_heap(heap_list):
    """
    Visualizes a binary heap represented as a list.
    """
    if not heap_list:
        print("Heap is empty.")
        return

    # Convert the heap list into a tree of Node objects
    root_node = heap_to_tree(heap_list)
    
    # Draw the tree
    draw_tree(root_node)

if __name__ == "__main__":
    # Create list of numbers
    data = [10, 5, 20, 2, 4, 30, 15, 1, 3]
    
    # Transform list into a heap
    heapq.heapify(data)
    print(f"Binary Heap (array representation): {data}")
    
    draw_heap(data)