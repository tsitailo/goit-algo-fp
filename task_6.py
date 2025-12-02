def greedy_algorithm(items, budget):
    """
    Жадібний алгоритм: обирає страви з найбільшим співвідношенням калорій до вартості.
    """
    # Перетворюємо словник у список для зручності сортування
    item_list = []
    for name, details in items.items():
        ratio = details['calories'] / details['cost']
        item_list.append({
            "name": name,
            "cost": details['cost'],
            "calories": details['calories'],
            "ratio": ratio
        })

    # Сортуємо за спаданням співвідношення (калорії / ціна)
    item_list.sort(key=lambda x: x['ratio'], reverse=True)

    total_calories = 0
    total_cost = 0
    chosen_items = []

    for item in item_list:
        if total_cost + item['cost'] <= budget:
            chosen_items.append(item['name'])
            total_cost += item['cost']
            total_calories += item['calories']

    return chosen_items, total_calories, total_cost


def dynamic_programming(items, budget):
    """
    Алгоритм динамічного програмування: знаходить оптимальний набір для максимізації калорій.
    Використовує підхід 0/1 Knapsack (кожен предмет можна взяти лише один раз).
    """
    # Підготовка даних для індексації
    item_names = list(items.keys())
    costs = [items[name]['cost'] for name in item_names]
    calories = [items[name]['calories'] for name in item_names]
    n = len(items)

    # Створення таблиці DP: K[i][w]
    # i - кількість розглянутих перших предметів
    # w - поточний розмір бюджету
    K = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    # Заповнення таблиці
    for i in range(1, n + 1):
        for w in range(budget + 1):
            item_cost = costs[i - 1]
            item_cal = calories[i - 1]

            if item_cost <= w:
                # Максимум між "не брати предмет" і "взяти предмет"
                K[i][w] = max(K[i - 1][w], K[i - 1][w - item_cost] + item_cal)
            else:
                # Предмет занадто дорогий для поточного бюджету w
                K[i][w] = K[i - 1][w]

    # Відновлення набору обраних предметів (Backtracking)
    selected_items = []
    w = budget
    for i in range(n, 0, -1):
        # Якщо значення змінилося порівняно з рядком вище, значить предмет i був взятий
        if K[i][w] != K[i - 1][w]:
            selected_items.append(item_names[i - 1])
            w -= costs[i - 1]

    max_calories = K[n][budget]
    
    # Вартість обраного набору (можна обчислити окремо або повернути залишок бюджету)
    final_cost = sum(items[item]['cost'] for item in selected_items)

    return selected_items, max_calories, final_cost


if __name__ == '__main__':
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350}
    }

    budget_limit = 100

    print(f"Бюджет: {budget_limit}")
    print("-" * 30)

    # Запуск жадібного алгоритму
    greedy_items, greedy_cal, greedy_cost = greedy_algorithm(items, budget_limit)
    print("Жадібний алгоритм:")
    print(f"Обрані страви: {greedy_items}")
    print(f"Сумарна калорійність: {greedy_cal}")
    print(f"Витрачено коштів: {greedy_cost}")

    print("-" * 30)

    # Запуск динамічного програмування
    dp_items, dp_cal, dp_cost = dynamic_programming(items, budget_limit)
    print("Динамічне програмування:")
    print(f"Обрані страви: {dp_items}")
    print(f"Сумарна калорійність: {dp_cal}")
    print(f"Витрачено коштів: {dp_cost}")
