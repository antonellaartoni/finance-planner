categories = ("savings", "needs", "wants")


def calculate_distribution(monthly_income):
    return {
        "savings": monthly_income * 0.20,
        "needs": monthly_income * 0.50,
        "wants": monthly_income * 0.30,
    }


def get_financial_status(spent, budget):
    if spent > budget:
        return "Over budget"
    elif spent < budget:
        return "Under budget"
    return "On budget"
