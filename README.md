# Automated-Budget-Management-System

A robust, Object-Oriented Python application for managing personal finances. This project allows users to create budget categories, track individual ledgers, securely transfer funds between categories, and visually analyze spending habits through dynamically generated ASCII bar charts.

## 🚀 Features

* **Object-Oriented Design:** The core functionality is built around a `Category` class, ensuring that each budget category (e.g., Food, Clothing, Auto) securely manages its own independent ledger and balance.
* **Smart Ledger System:** Tracks all deposits and withdrawals as dictionaries containing the amount and a description. It automatically prevents overdrafts by verifying available funds before processing withdrawals or transfers.
* **Receipt-Style Formatting:** Printing a category object automatically formats its ledger into a visually pleasing, aligned receipt, complete with a centered title and a calculated total balance.
* **Visual Spend Chart:** The `create_spend_chart` function analyzes multiple categories, calculates the percentage of total expenses each category represents, and constructs a vertical ASCII bar chart to visualize your spending habits.
* **Zero Dependencies:** Built entirely with standard Python, utilizing formatting strings and list comprehensions without the need for external data science or plotting libraries.

## 🧠 How the System Works

1. **Category Management:** You instantiate objects for different budget areas. Each object starts with an empty ledger list.
2. **Transactions:** When you `deposit()` or `withdraw()`, the app logs the transaction. Withdrawals are stored as negative numbers.
3. **Transfers:** The `transfer()` method safely withdraws funds from the origin category and deposits them into the target category, logging custom descriptions in both ledgers simultaneously.
4. **Chart Generation:** The `create_spend_chart()` takes a list of categories, isolates the negative ledger entries (money spent), calculates the relative percentages rounded down to the nearest 10, and iteratively builds a formatted string representing a bar chart with `o` markers and vertically aligned category names.

## 🛠️ Requirements & Running

This project requires **Python 3.x**.

1. Clone the repository or download the `budget_app.py` file.
2. Open your terminal or command prompt.
3. Run the script using:

```bash
python budget_app.py
```

## 💻 Code Example & Usage

You can use the classes and functions directly in your Python environment:

```python
# Create categories
food = Category("Food")
clothing = Category("Clothing")

# Add transactions
food.deposit(1000, "initial deposit")
food.withdraw(10.15, "groceries")
food.withdraw(15.89, "restaurant and more food for dessert")

# Transfer between categories
food.transfer(50, clothing)
clothing.withdraw(25.55, "new shirt")

# Print the receipt for the Food category
print(food)

# Generate and print the spend chart
categories = [food, clothing]
print(create_spend_chart(categories))
```

**Expected Output Example for `print(food)`:**
```text
*************Food*************
initial deposit        1000.00
groceries               -10.15
restaurant and more foo -15.89
Transfer to Clothing    -50.00
Total: 923.96
```

## 🤝 Contributing

Contributions are welcome! If you want to enhance this project—such as adding a feature to save/load ledgers to a JSON or CSV file, or building a command-line interface (CLI) to make it interactive—feel free to fork the repository and open a Pull Request.
