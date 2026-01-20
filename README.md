# Personal Finance Planner — 50 / 30 / 20

A minimal command-line personal finance planner built with Python, based on the 50/30/20 budgeting methodology.
This project is intended **exclusively for educational and portfolio purposes**.

---

## Project Description

This application allows users to simulate a basic personal finance planning flow by distributing a monthly income into three categories according to the 50/30/20 rule:

* Needs (Priorities)
* Wants (Desires)
* Savings

Users can register expenses per category and track their spending status in relation to the predefined budget.

This is a **learning-focused project**, designed to practice Python fundamentals, code organization, and logical flow.

---

## Budgeting Methodology: 50 / 30 / 20

| Category           | Percentage | Description                                   |
| ------------------ | ---------- | --------------------------------------------- |
| Needs (Priorities) | 50%        | Essential expenses (housing, food, utilities) |
| Wants (Desires)    | 30%        | Non-essential spending (leisure, shopping)    |
| Savings            | 20%        | Financial goals and reserves                  |

---

## Project Structure

```text
FINANCE_PLANNER/
│
├── main.py        # Application entry point
├── planner.py     # Budget calculation and financial logic
├── ui.py          # User interaction and console output
├── utils.py       # Utility helpers (screen handling, headers)
└── README.md      # Project documentation
```

**Design criterion**

* Logic, UI, and utilities are separated for clarity and maintainability.
* Each file has a single responsibility.

---

## How to Run

### Clone the repository

```bash
git clone https://github.com/your-username/finance-planner.git
cd FINANCE_PLANNER
```

### Run the application

```bash
python main.py
```

---

## Usage Flow

1. Enter your monthly income
2. The application distributes the income using the 50/30/20 rule
3. Register expenses using the following categories:

   * needs
   * wants
   * savings
4. Review spending status per category
5. Exit the program when finished

---

## Security and Responsibility Notice

This software:

* Is **not intended for professional financial planning**
* Must **not** be used for personal, commercial, or corporate financial decision-making
* Does **not** provide financial advice of any kind
* Does **not** store or protect sensitive data
* Runs entirely in-memory during execution

**Any use of this project outside of educational or demonstrative purposes is the sole responsibility of the user.**

---

## Technologies Used

* Python 3
* Python Standard Library
* Command-line interface (CLI)

---

## Limitations

* No persistent storage
* No data validation beyond basic input handling
* No encryption or security mechanisms
* No reporting or historical tracking

---

## Possible Improvements

* Persistent storage (JSON or SQLite)
* Improved input validation
* Unit testing
* Budget reports
* Graphical or web-based interface
* Authentication layer (for learning purposes)

---

## Learning Objectives

This project demonstrates:

* Modular Python code structure
* Separation of concerns
* CLI-based application design
* Basic financial logic implementation
* Error handling fundamentals
* Portfolio-level documentation standards

---

## Author

Antonella Artoni
Python Developer | IT and Cybersecurity Student

---

## License

This project is licensed under the MIT License.
