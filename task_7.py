import random
import matplotlib.pyplot as plt

def simulate_dice_rolls(num_simulations):
    """
    Симулює кидки двох кубиків задану кількість разів.
    Повертає словник з кількістю випадінь кожної суми.
    """
    counts = {sum_val: 0 for sum_val in range(2, 13)}

    for _ in range(num_simulations):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        total = die1 + die2
        counts[total] += 1

    return counts

def get_analytical_probabilities():
    """
    Повертає словник з теоретичними ймовірностями для сум від 2 до 12.
    Всього комбінацій 6 * 6 = 36.
    """
    probabilities = {
        2: 1/36,  # (1,1)
        3: 2/36,  # (1,2), (2,1)
        4: 3/36,  # (1,3), (2,2), (3,1)
        5: 4/36,  # (1,4), (2,3), (3,2), (4,1)
        6: 5/36,  # (1,5), (2,4), (3,3), (4,2), (5,1)
        7: 6/36,  # (1,6), (2,5), (3,4), (4,3), (5,2), (6,1)
        8: 5/36,  # (2,6), (3,5), (4,4), (5,3), (6,2)
        9: 4/36,  # (3,6), (4,5), (5,4), (6,3)
        10: 3/36, # (4,6), (5,5), (6,4)
        11: 2/36, # (5,6), (6,5)
        12: 1/36  # (6,6)
    }
    return probabilities

def main():
    num_simulations = 1_000_000  # Кількість симуляцій (чим більше, тим точніше)
    
    # 1. Виконання симуляції
    results = simulate_dice_rolls(num_simulations)
    
    # 2. Обчислення ймовірностей Монте-Карло
    monte_carlo_probs = {k: v / num_simulations for k, v in results.items()}
    
    # 3. Отримання теоретичних ймовірностей
    analytical_probs = get_analytical_probabilities()

    # 4. Вивід результатів у вигляді таблиці
    print(f"{'Сума':<5} | {'Монте-Карло':<12} | {'Теоретична':<12} | {'Різниця':<10}")
    print("-" * 45)
    for sum_val in range(2, 13):
        mc_prob = monte_carlo_probs[sum_val]
        an_prob = analytical_probs[sum_val]
        diff = abs(mc_prob - an_prob)
        print(f"{sum_val:<5} | {mc_prob:.4f}       | {an_prob:.4f}       | {diff:.4f}")

    # 5. Побудова графіка для порівняння (за бажанням)
    sums = list(range(2, 13))
    mc_values = [monte_carlo_probs[s] * 100 for s in sums]
    an_values = [analytical_probs[s] * 100 for s in sums]

    plt.figure(figsize=(10, 6))
    plt.plot(sums, an_values, label='Теоретична ймовірність', color='blue', marker='o', linestyle='-', linewidth=2)
    plt.bar(sums, mc_values, label='Монте-Карло', color='orange', alpha=0.6)
    
    plt.xlabel('Сума на кубиках')
    plt.ylabel('Ймовірність (%)')
    plt.title(f'Порівняння ймовірностей (Симуляцій: {num_simulations})')
    plt.xticks(sums)
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()

if __name__ == "__main__":
    main()
