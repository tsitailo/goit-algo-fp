import turtle
import math

def draw_tree(t, branch_len, level):
    """
    Рекурсивна функція для малювання дерева Піфагора.
    
    :param t: об'єкт turtle
    :param branch_len: довжина гілки
    :param level: поточний рівень рекурсії
    """
    if level == 0:
        return

    # Малюємо стовбур
    t.forward(branch_len)
    
    # Кут розгалуження (класично 45 градусів для симетричного дерева)
    angle = 45
    
    # Обчислюємо довжину нових гілок.
    # У класичному дереві Піфагора гілки утворюють рівнобедрений прямокутний трикутник,
    # тому коефіцієнт зменшення = 1 / sqrt(2) ≈ 0.707.
    new_len = branch_len * (1 / math.sqrt(2))

    # Права гілка
    t.right(angle)
    draw_tree(t, new_len, level - 1)
    
    # Повертаємося назад і повертаємо наліво
    t.left(2 * angle)  # 45 (відновити прямий) + 45 (повернути вліво)
    
    # Ліва гілка
    draw_tree(t, new_len, level - 1)
    
    # Повертаємося у вихідне положення для цього вузла
    t.right(angle)
    t.backward(branch_len)

def main():
    # Отримання рівня рекурсії від користувача
    try:
        recursion_level = int(input("Введіть рівень рекурсії (рекомендовано 5-10): "))
    except ValueError:
        print("Будь ласка, введіть ціле число.")
        return

    # Налаштування екрану
    screen = turtle.Screen()
    screen.title("Фрактал 'Дерево Піфагора'")
    screen.bgcolor("white")

    # Налаштування черепашки
    t = turtle.Turtle()
    t.speed(0)  # Максимальна швидкість
    t.color("brown")
    t.left(90)  # Повертаємо черепашку головою вгору
    t.up()
    t.goto(0, -200) # Переміщуємо на низ екрану
    t.down()

    print("Малюємо дерево...")
    # Початкова довжина стовбура
    initial_length = 100 
    
    draw_tree(t, initial_length, recursion_level)
    
    print("Готово! Клацніть на вікно з малюнком, щоб закрити його.")
    screen.exitonclick()

if __name__ == "__main__":
    main()
