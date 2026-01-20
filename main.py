from utils import clear_screen
from planner import calculate_distribution, categories
from ui import show_header, get_float_input, show_summary

def main():
    clear_screen()
    show_header()

    monthly_income = get_float_input("Enter your monthly income: ")
    budget = calculate_distribution(monthly_income)
    expenses = {}

    while True:
        clear_screen()
        show_header()
        show_summary(budget, expenses)

        category = input(
            "\nCategory (savings/needs/wants) or 'exit': "
        ).lower()

        if category == "exit":
            break

        if category not in categories:
            print("Invalid category.")
            input("Press Enter to continue...")
            continue

        amount = get_float_input(f"Expense amount for {category}: ")
        expenses[category] = expenses.get(category, 0) + amount


if __name__ == "__main__":
    main()