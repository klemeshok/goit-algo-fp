# Лемешок Костянтин. Фінальний проєкт з курсу "Алгоритми та структури даних"

# Завдання 7. Використання методу Монте-Карло

# Необхідно написати програму на Python, яка імітує велику кількість кидків кубиків, обчислює суми чисел, які випадають на кубиках, і визначає ймовірність кожної можливої суми.
# Створіть симуляцію, де два кубики кидаються велику кількість разів. Для кожного кидка визначте суму чисел, які випали на обох кубиках. Підрахуйте, скільки разів кожна можлива сума (від 2 до 12) з’являється у процесі симуляції. Використовуючи ці дані, обчисліть імовірність кожної суми.
# На основі проведених імітацій створіть таблицю або графік, який відображає ймовірності кожної суми, виявлені за допомогою методу Монте-Карло.

# Порівняйте отримані за допомогою методу Монте-Карло результати з аналітичними розрахунками.

# Критерії прийняття
# - Програмно реалізовано алгоритм для моделювання кидання двох ігрових кубиків і побудови таблиці сум та їх імовірностей за допомогою методу Монте-Карло.
# - Код виконується та імітує велику кількість кидків кубиків, обчислює суми чисел, які випадають на кубиках, підраховує, скільки разів кожна можлива сума з’являється у процесі симуляції, і визначає ймовірність кожної можливої суми.
# - Створено таблицю або графік, який відображає ймовірності кожної суми, виявлені за допомогою методу Монте-Карло.
# - Зроблено висновки щодо правильності розрахунків шляхом порівняння отриманих за допомогою методу Монте-Карло результатів та результатів аналітичних розрахунків. Висновки оформлено у вигляді файлу readme.md фінального завдання.


import random
import matplotlib.pyplot as plt

def simulate_dice_rolls(num_simulations):
    """
    Simulates rolling two dice a specific number of times.
    Args:
        num_simulations (int): Total number of rolls to simulate.
    Returns:
        dict: A dictionary where keys are sums (2-12) and values are 
              the calculated probabilities based on the simulation.
    """
    counts = {s: 0 for s in range(2, 13)}

    for _ in range(num_simulations):
        roll_one = random.randint(1, 6)
        roll_two = random.randint(1, 6)
        total_sum = roll_one + roll_two
        counts[total_sum] += 1

    probabilities = {k: count / num_simulations for k, count in counts.items()}
    return probabilities

def get_analytical_probabilities():
    """
    Calculates the theoretical probabilities for the sum of two dice.
    Total combinations = 6 * 6 = 36.
    """

    probabilities = {}
    total_combinations = 36
    
    # Frequency of sums: 
    counts = {
        2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 7: 6, 
        8: 5, 9: 4, 10: 3, 11: 2, 12: 1
    }

    for s, count in counts.items():
        probabilities[s] = count / total_combinations
        
    return probabilities

def plot_comparison(simulated, analytical):
    """
    Plots a bar chart comparing simulated and analytical probabilities.
    """
    sums = list(range(2, 13))
    sim_vals = [simulated[s] * 100 for s in sums]
    ana_vals = [analytical[s] * 100 for s in sums]

    x = range(len(sums))
    width = 0.35

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar([i - width/2 for i in x], sim_vals, width, label='Monte Carlo', color='skyblue')
    ax.bar([i + width/2 for i in x], ana_vals, width, label='Analytical', color='orange', alpha=0.7)

    ax.set_xlabel('Sum of Dice')
    ax.set_ylabel('Probability (%)')
    ax.set_title('Dice Sum Probabilities: Monte Carlo vs Analytical')
    ax.set_xticks(x)
    ax.set_xticklabels(sums) # type: ignore
    ax.legend()
    ax.grid(axis='y', linestyle='--', alpha=0.7)
    
    plt.show()

if __name__ == "__main__":
    num_simulations = 1_000_000
    
    simulated_probs = simulate_dice_rolls(num_simulations)
    analytical_probs = get_analytical_probabilities()

    print(f"{'Sum':<5} | {'Monte Carlo (%)':<20} | {'Analytical (%)':<20} | {'Diff (%)':<10}")
    print("-" * 65)
    
    for s in range(2, 13):
        mc_pct = simulated_probs[s] * 100
        an_pct = analytical_probs[s] * 100
        diff = abs(mc_pct - an_pct)
        print(f"{s:<5} | {mc_pct:<20.4f} | {an_pct:<20.4f} | {diff:<10.4f}")

    plot_comparison(simulated_probs, analytical_probs)