import heapq
from given_code import Node, draw_tree

def build_heap_tree(heap_list, index=0):
    """
    Рекурсивно перетворює масив купи в дерево вузлів Node.
    :param heap_list: список елементів купи
    :param index: поточний індекс у списку
    :return: посилання на корінь (об'єкт Node)
    """
    # Якщо індекс виходить за межі масиву, вузла не існує
    if index >= len(heap_list):
        return None

    # Створюємо вузол з поточного елемента
    current_node = Node(heap_list[index])

    # Рекурсивно створюємо лівого та правого нащадка
    # Формули для індексів у купі:
    # Лівий: 2 * index + 1
    # Правий: 2 * index + 2
    left_index = 2 * index + 1
    right_index = 2 * index + 2

    current_node.left = build_heap_tree(heap_list, left_index)
    current_node.right = build_heap_tree(heap_list, right_index)

    return current_node


def draw_heap(heap_list):
    """
    Функція-обгортка, яка будує дерево зі списку та візуалізує його.
    """
    if not heap_list:
        print("Купа порожня")
        return

    # Будуємо дерево об'єктів Node
    root = build_heap_tree(heap_list)
    
    # Візуалізуємо використовуючи існуючу функцію
    draw_tree(root)


if __name__ == "__main__":
    # Приклад 1: Створюємо Min-Heap за допомогою heapq
    data = [10, 4, 5, 1, 3, 2, 7]
    heapq.heapify(data)  # Перетворює список у купу на місці
    
    print(f"Масив купи: {data}") 
    # Очікується щось на зразок [1, 3, 2, 4, 10, 5, 7] (залежить від реалізації heapify)
    
    print("Візуалізація бінарної купи:")
    draw_heap(data)
