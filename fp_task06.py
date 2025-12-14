# Лемешок Костянтин. Фінальний проєкт з курсу "Алгоритми та структури даних"

# Завдання 6. Жадібні алгоритми та динамічне програмування

# Необхідно написати програму на Python, яка використовує два підходи — жадібний алгоритм та алгоритм динамічного програмування для розв’язання задачі вибору їжі з найбільшою сумарною калорійністю в межах обмеженого бюджету.
# Кожен вид їжі має вказану вартість і калорійність. Дані про їжу представлені у вигляді словника, де ключ — назва страви, а значення — це словник з вартістю та калорійністю.

# items = {
#     "pizza": {"cost": 50, "calories": 300},
#     "hamburger": {"cost": 40, "calories": 250},
#     "hot-dog": {"cost": 30, "calories": 200},
#     "pepsi": {"cost": 10, "calories": 100},
#     "cola": {"cost": 15, "calories": 220},
#     "potato": {"cost": 25, "calories": 350}
# }

# Розробіть функцію greedy_algorithm жадібного алгоритму, яка вибирає страви, максимізуючи співвідношення калорій до вартості, не перевищуючи заданий бюджет.
# Для реалізації алгоритму динамічного програмування створіть функцію dynamic_programming, яка обчислює оптимальний набір страв для максимізації калорійності при заданому бюджеті.

# Критерії прийняття
# - Програмно реалізовано функцію, яка використовує принцип жадібного алгоритму. Код виконується і повертає назви страв, максимізуючи співвідношення калорій до вартості, не перевищуючи заданий бюджет.
# - Програмно реалізовано функцію, яка використовує принцип динамічного програмування. Код виконується і повертає оптимальний набір страв для максимізації калорійності при заданому бюджеті.


def greedy_algorithm(items, budget):
    """
    Selects food items using a greedy approach based on the calorie-to-cost ratio.
    The algorithm calculates the ratio (calories / cost) for each item and 
    iteratively selects the item with the highest ratio that fits into the 
    remaining budget.
    Args:
        items (dict): Dictionary where keys are item names and values are 
                      dictionaries containing 'cost' and 'calories'.
        budget (int): The maximum allowable cost.
    Returns:
        tuple: (list of selected item names, total calories)
    """
    # Convert dict to a list of items with calculated ratio
    item_list = []
    for name, data in items.items():
        item_list.append({
            "name": name,
            "cost": data["cost"],
            "calories": data["calories"],
            "ratio": data["calories"] / data["cost"]
        })

    # Sort items by ratio in descending order
    item_list.sort(key=lambda x: x["ratio"], reverse=True)

    selected_items = []
    total_calories = 0
    remaining_budget = budget

    for item in item_list:
        if item["cost"] <= remaining_budget:
            selected_items.append(item["name"])
            total_calories += item["calories"]
            remaining_budget -= item["cost"]

    return selected_items, total_calories


def dynamic_programming(items, budget):
    """
    Selects food items using dynamic programming (0/1 Knapsack Problem) to 
    maximize total calories within the budget.
    This function guarantees the optimal solution by exploring all possible 
    combinations of items that fit the budget constraints.
    Args:
        items (dict): Dictionary where keys are item names and values are 
                      dictionaries containing 'cost' and 'calories'.
        budget (int): The maximum allowable cost.
    Returns:
        tuple: (list of selected item names, total calories)
    """
    # Extract data into parallel lists for easier indexing
    names = list(items.keys())
    costs = [items[name]["cost"] for name in names]
    calories = [items[name]["calories"] for name in names]
    n = len(names)

    # Initialize DP table
    # dp[i][w] stores the max calories using first i items with budget w
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    # Build the table
    for i in range(1, n + 1):
        for w in range(budget + 1):
            weight = costs[i - 1]
            value = calories[i - 1]

            if weight <= w:
                # Max of (excluding current item, including current item)
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - weight] + value)
            else:
                # Cannot include current item
                dp[i][w] = dp[i - 1][w]

    # Traceback to find which items were selected
    selected_items = []
    w = budget
    total_calories = dp[n][budget]

    for i in range(n, 0, -1):
        # If value came from the top, item was not included
        # If value is different, item was included
        if dp[i][w] != dp[i - 1][w]:
            item_name = names[i - 1]
            selected_items.append(item_name)
            w -= costs[i - 1]

    return selected_items, total_calories


if __name__ == "__main__":
    food_items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350}
    }

    test_budget = 90 # We can change this to test different scenarios

    print(f"Budget: {test_budget}")
    print("-" * 30)

    # Greedy Algorithm Execution
    greedy_selection, greedy_cals = greedy_algorithm(food_items, test_budget)
    print(f"Greedy Algorithm:")
    print(f"Selected: {greedy_selection}")
    print(f"Total Calories: {greedy_cals}")
    
    print("-" * 30)

    # Dynamic Programming Execution
    dp_selection, dp_cals = dynamic_programming(food_items, test_budget)
    print(f"Dynamic Programming:")
    print(f"Selected: {dp_selection}")
    print(f"Total Calories: {dp_cals}")