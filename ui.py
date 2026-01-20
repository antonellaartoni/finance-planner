from planner import categories, get_financial_status

def show_header():
    print()
    print("=" * 45)
    print("      PERSONAL FINANCE PLANNER -> 50/30/20   ")
    print("=" * 45)
    print()

def get_float_input(message):
    while True:
        try:
            value = float(input(message))
            if value <= 0:
                raise ValueError
            return value
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def show_summary(budget, expenses):
    print(f"\n{'Category':<15} | {'Budget':<15} | {'Spent':<15} | {'Status':<15}")
    print("-" * 70)

    total_budget = 0
    total_spent = 0

    for category in categories:
        category_budget = budget[category]
        category_spent = expenses.get(category, 0)
        status = get_financial_status(category_spent, category_budget)

        total_budget += category_budget
        total_spent += category_spent

        print(
            f"{category:<15} | "
            f"{category_budget:<15.2f} | "
            f"{category_spent:<15.2f} | "
            f"{status:<15}"
        )

    print("-" * 70)
    print(
        f"{'totalIncome':<15} | "
        f"{total_budget:<15.2f} | "
        f"{total_spent:<15.2f}"
    )
