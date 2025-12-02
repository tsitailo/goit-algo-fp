import heapq

class Graph:
    def __init__(self):
        self.edges = {}
        self.nodes = set()

    def add_edge(self, u, v, weight):
        """Додає ребро між вершинами u та v з вагою weight.
        Граф вважаємо неорієнтованим для цього прикладу."""
        if u not in self.edges:
            self.edges[u] = []
        if v not in self.edges:
            self.edges[v] = []
        
        self.edges[u].append((v, weight))
        self.edges[v].append((u, weight))
        
        self.nodes.add(u)
        self.nodes.add(v)

def dijkstra(graph, start_node):
    """
    Алгоритм Дейкстри для знаходження найкоротших шляхів.
    Використовує бінарну купу (heapq) для оптимізації.
    """
    # Ініціалізація відстаней: нескінченність для всіх, 0 для початкової
    shortest_paths = {node: float('inf') for node in graph.nodes}
    shortest_paths[start_node] = 0

    # Черга з пріоритетом (бінарна купа). Зберігає кортежі (відстань, вершина).
    # Починаємо з початкової вершини з відстанню 0.
    priority_queue = [(0, start_node)]

    while priority_queue:
        # Витягуємо вершину з найменшою відстанню (O(log V))
        current_distance, current_node = heapq.heappop(priority_queue)

        # Якщо ми витягли шлях, довший за той, що вже знайшли раніше - пропускаємо.
        # Це трапляється, якщо в купі лежать старі записи про цю вершину.
        if current_distance > shortest_paths[current_node]:
            continue

        # Перевіряємо всіх сусідів поточної вершини
        for neighbor, weight in graph.edges.get(current_node, []):
            distance = current_distance + weight

            # Релаксація: якщо знайдено коротший шлях до сусіда
            if distance < shortest_paths[neighbor]:
                shortest_paths[neighbor] = distance
                # Додаємо нову відстань у купу (O(log V))
                heapq.heappush(priority_queue, (distance, neighbor))

    return shortest_paths

if __name__ == "__main__":
    # Створення графа
    g = Graph()
    
    # Додавання вершин та ребер (приклад карти міст або маршрутів)
    g.add_edge('A', 'B', 4)
    g.add_edge('A', 'C', 2)
    g.add_edge('B', 'C', 5)
    g.add_edge('B', 'D', 10)
    g.add_edge('C', 'E', 3)
    g.add_edge('E', 'D', 4)
    g.add_edge('D', 'F', 11)

    print("Граф створено (вершини та ваги ребер задані в коді).")

    start_vertex = 'A'
    print(f"Обчислення найкоротших шляхів від вершини '{start_vertex}':")
    
    # Запуск алгоритму
    paths = dijkstra(g, start_vertex)

    # Виведення результатів
    for node, distance in sorted(paths.items()):
        print(f"Відстань від {start_vertex} до {node}: {distance}")

    # Приклад відновлення візуального шляху A -> D через E
    # A -> C (2) -> E (3) -> D (4) = 9 (Це менше ніж A->B->D = 14)
