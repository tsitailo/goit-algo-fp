from collections import deque
from given_code import Node, draw_tree

def generate_color_gradient(n_steps, start_hex="#1296F0", end_hex="#E0F7FA"):
    """
    Генерує список із n_steps кольорів у форматі HEX від start_hex до end_hex.
    """
    def hex_to_rgb(h):
        return tuple(int(h.lstrip('#')[i:i+2], 16) for i in (0, 2, 4))

    def rgb_to_hex(rgb):
        return '#%02x%02x%02x' % rgb

    start_rgb = hex_to_rgb(start_hex)
    end_rgb = hex_to_rgb(end_hex)

    colors = []
    for i in range(n_steps):
        # Лінійна інтерполяція для кожного каналу (R, G, B)
        t = i / (n_steps - 1) if n_steps > 1 else 0
        r = int(start_rgb[0] + (end_rgb[0] - start_rgb[0]) * t)
        g = int(start_rgb[1] + (end_rgb[1] - start_rgb[1]) * t)
        b = int(start_rgb[2] + (end_rgb[2] - start_rgb[2]) * t)
        colors.append(rgb_to_hex((r, g, b)))
    
    return colors

def count_nodes(node):
    """Допоміжна функція для підрахунку кількості вузлів (щоб знати к-сть кольорів)."""
    if not node:
        return 0
    return 1 + count_nodes(node.left) + count_nodes(node.right)

def reset_colors(node, default_color="skyblue"):
    """Скидає кольори дерева до початкового стану."""
    if not node:
        return
    node.color = default_color
    reset_colors(node.left, default_color)
    reset_colors(node.right, default_color)

# 1. Обхід у глибину (Depth-First Search)
def dfs_visualize(root):
    if not root:
        return

    # Підраховуємо вузли для генерації градієнта
    total_nodes = count_nodes(root)
    colors = generate_color_gradient(total_nodes, start_hex="#003366", end_hex="#99CCFF") # Від темно-синього до світлого

    # Використовуємо стек для ітеративного обходу
    stack = [root]
    step = 0
    
    visited_order = []

    while stack:
        node = stack.pop()
        
        # Фарбуємо вузол
        node.color = colors[step]
        step += 1
        visited_order.append(node.val)

        # Додаємо дітей у стек. 
        # Щоб лівий оброблявся першим (як у класичному Pre-order),
        # спочатку кладемо правого, потім лівого.
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    
    print(f"Порядок DFS: {visited_order}")
    draw_tree(root, title="DFS (Depth-First Search) Visualization")

# 2. Обхід у ширину (Breadth-First Search)
def bfs_visualize(root):
    if not root:
        return

    total_nodes = count_nodes(root)
    colors = generate_color_gradient(total_nodes, start_hex="#660033", end_hex="#FF99CC") # Від темно-бордового до рожевого

    # Використовуємо чергу (deque) для ітеративного обходу
    queue = deque([root])
    step = 0
    
    visited_order = []

    while queue:
        node = queue.popleft()
        
        # Фарбуємо вузол
        node.color = colors[step]
        step += 1
        visited_order.append(node.val)

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    print(f"Порядок BFS: {visited_order}")
    draw_tree(root, title="BFS (Breadth-First Search) Visualization")


if __name__ == "__main__":
    # Створення дерева вручну (для наочності структури)
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)
    root.right.right = Node(2) 
    # Додамо ще трохи глибини
    root.left.left.left = Node(7)
    root.right.right.right = Node(8)

    print("Запуск візуалізації DFS...")
    # Запускаємо DFS
    dfs_visualize(root)

    # Скидаємо кольори перед наступним запуском
    reset_colors(root)

    print("Запуск візуалізації BFS...")
    # Запускаємо BFS
    bfs_visualize(root)
