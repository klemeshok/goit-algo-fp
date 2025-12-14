# Лемешок Костянтин. Фінальний проєкт з курсу "Алгоритми та структури даних"

# Завдання 3. Дерева, алгоритм Дейкстри

# Розробіть алгоритм Дейкстри для знаходження найкоротших шляхів у зваженому графі, використовуючи бінарну купу. Завдання включає створення графа, використання піраміди для оптимізації вибору вершин та обчислення найкоротших шляхів від початкової вершини до всіх інших.

# Критерії прийняття
# - Програмно реалізовано алгоритм Дейкстри для знаходження найкоротшого шляху у графі з використанням бінарної купи (піраміди).
# - У межах реалізації завдання створено граф, використано піраміду для оптимізації вибору вершин та виконано обчислення найкоротших шляхів від початкової вершини до всіх інших.


import heapq

class Graph:
    def __init__(self):
        self.edges = {}

    def add_edge(self, u, v, weight):
        """
        Adds an undirected edge to the graph.
        """
        if u not in self.edges:
            self.edges[u] = []
        if v not in self.edges:
            self.edges[v] = []
            
        self.edges[u].append((v, weight))
        self.edges[v].append((u, weight))

    def dijkstra(self, start_node):
        """
        Finds the shortest paths from the start_node to all other nodes 
        using Dijkstra's algorithm with a Binary Heap (Priority Queue).
        Args:
            start_node: The node to start from.
        Returns:
            dict: A dictionary where keys are nodes and values are the 
                  shortest distances from the start_node.
        """
        # Initialize distances to infinity for all known nodes
        distances = {node: float('inf') for node in self.edges}
        distances[start_node] = 0
        
        # Priority Queue (Binary Heap) to store (distance, node)
        # We start with the source node at distance 0
        min_heap = [(0, start_node)]

        while min_heap:
            # Pop the node with the smallest distance from the heap
            current_dist, current_node = heapq.heappop(min_heap)

            # If we found a shorter path to current_node already, skip
            if current_dist > distances[current_node]:
                continue

            # Check neighbors
            for neighbor, weight in self.edges[current_node]:
                distance = current_dist + weight

                # If a shorter path is found
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    # Push the new shorter distance to the min-heap
                    heapq.heappush(min_heap, (distance, neighbor))

        return distances

if __name__ == "__main__":
    # Create Graph
    g = Graph()
    
    # Add edges (creating a weighted graph)
    g.add_edge('A', 'B', 5)
    g.add_edge('A', 'C', 10)
    g.add_edge('B', 'D', 3)
    g.add_edge('C', 'D', 2)
    g.add_edge('B', 'E', 20)
    g.add_edge('C', 'E', 30)
    g.add_edge('D', 'E', 4)

    # Execute Dijkstra's Algorithm
    start_vertex = 'A'
    shortest_paths = g.dijkstra(start_vertex)

    print(f"Shortest paths from vertex '{start_vertex}':")
    print("-" * 40)
    print(f"{'Vertex':<10} | {'Distance':<10}")
    print("-" * 40)
    
    for vertex, distance in sorted(shortest_paths.items()):
        print(f"{vertex:<10} | {distance:<10}")