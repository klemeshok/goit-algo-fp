# Лемешок Костянтин. Фінальний проєкт з курсу "Алгоритми та структури даних"

# Завдання 2. Рекурсія. Створення фрактала “дерево Піфагора” за допомогою рекурсії

# Необхідно написати програму на Python, яка використовує рекурсію для створення фрактала “дерево Піфагора”. Програма має візуалізувати фрактал “дерево Піфагора”, і користувач повинен мати можливість вказати рівень рекурсії.

# Критерії прийняття
# - Код виконується. Програма візуалізує фрактал “дерево Піфагора”.
# - Користувач має можливість вказати рівень рекурсії.


import turtle

def draw_pythagoras_tree(t, branch_len, level):
    """
    Recursively draws a Pythagoras tree fractal.
    Args:
        t (turtle.Turtle): The turtle object used for drawing.
        branch_len (float): The length of the current branch.
        level (int): The current depth of recursion.
    """
    # Base case: if level is 0, stop drawing
    if level == 0:
        return

    # Draw the main branch (trunk)
    t.forward(branch_len)

    # Prepare 45 degrees angle for the right branch
    t.right(45)
    
    # Recursive call for the right branch. Branch length decreases by sqrt(2)/2 approx 0.7 to form a right triangle geometry
    draw_pythagoras_tree(t, branch_len * 0.7, level - 1)

    # Prepare for the left branch. Rotate 90 degrees left (45 to compensate right turn + 45 for left turn)
    t.left(90)
    
    # Recursive call for the left branch
    draw_pythagoras_tree(t, branch_len * 0.7, level - 1)

    # Return to the original orientation
    t.right(45)
    
    # Return to the starting position of this node (backtrack)
    t.backward(branch_len)

def main():

    try:
        recursion_level = int(input("Enter recursion level (recommended 5-10): "))
    except ValueError:
        print("Invalid input. Using default level 7.")
        recursion_level = 7

    # Setup Screen
    window = turtle.Screen()
    window.bgcolor("white")
    window.title("Pythagoras Tree Fractal")

    # Setup Turtle
    t = turtle.Turtle()
    t.speed(0)
    t.color("brown")
    t.left(90)  # Point upwards
    t.up()
    t.goto(0, -250) # Move to bottom center
    t.down()

    # Draw Fractal
    print(f"Drawing Pythagoras Tree with level {recursion_level}...")
    
    # Initial branch length of 100 pixels
    draw_pythagoras_tree(t, 100, recursion_level)

    print("Done! Click on the window to exit.")
    window.exitonclick()

if __name__ == "__main__":
    main()