class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        """Додає елемент в кінець списку."""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    def print_list(self):
        """Виводить список на екран."""
        cur_node = self.head
        while cur_node:
            print(cur_node.data, end=" -> ")
            cur_node = cur_node.next
        print("None")

    # 1. Функція реверсування однозв'язного списку
    def reverse(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next  # Зберігаємо посилання на наступний вузол
            current.next = prev       # Змінюємо посилання назад
            prev = current            # Переміщаємо prev вперед
            current = next_node       # Переміщаємо current вперед
        self.head = prev

    # 2. Алгоритм сортування (Сортування злиттям / Merge Sort)
    def sort(self):
        self.head = self._merge_sort(self.head)

    def _merge_sort(self, head):
        if not head or not head.next:
            return head

        # Знаходимо середину списку
        middle = self._get_middle(head)
        next_to_middle = middle.next
        middle.next = None  # Розриваємо список на дві частини

        # Рекурсивно сортуємо обидві частини
        left = self._merge_sort(head)
        right = self._merge_sort(next_to_middle)

        # Зливаємо відсортовані частини
        sorted_list = self._sorted_merge(left, right)
        return sorted_list

    def _get_middle(self, head):
        if not head:
            return head
        slow = head
        fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    def _sorted_merge(self, left, right):
        if not left:
            return right
        if not right:
            return left

        if left.data <= right.data:
            result = left
            result.next = self._sorted_merge(left.next, right)
        else:
            result = right
            result.next = self._sorted_merge(left, right.next)
        return result

    # 3. Функція, що об'єднує два відсортовані списки
    @staticmethod
    def merge_sorted_lists(list1, list2):
        merged_list = LinkedList()
        # Використовуємо допоміжний метод _sorted_merge, який ми вже написали для сортування
        # Але оскільки ми працюємо з об'єктами LinkedList, нам треба витягти head
        merged_head = list1._sorted_merge(list1.head, list2.head)
        merged_list.head = merged_head
        return merged_list


# --- Приклад використання ---
if __name__ == "__main__":
    # Створення та заповнення першого списку
    llist1 = LinkedList()
    llist1.append(10)
    llist1.append(5)
    llist1.append(20)
    llist1.append(3)

    print("Оригінальний список 1:")
    llist1.print_list()

    # 1. Реверсування
    llist1.reverse()
    print("Реверсований список 1:")
    llist1.print_list()

    # 2. Сортування
    llist1.sort()
    print("Відсортований список 1:")
    llist1.print_list()

    # Створення другого списку (вже відсортованого або для сортування)
    llist2 = LinkedList()
    llist2.append(7)
    llist2.append(15)
    llist2.append(1)
    
    print("\nОригінальний список 2:")
    llist2.print_list()
    llist2.sort()
    print("Відсортований список 2:")
    llist2.print_list()

    # 3. Об'єднання двох відсортованих списків
    merged_llist = LinkedList.merge_sorted_lists(llist1, llist2)
    print("\nОб'єднаний відсортований список:")
    merged_llist.print_list()
