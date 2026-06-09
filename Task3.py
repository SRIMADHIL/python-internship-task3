import csv
from datetime import datetime

def add_expense(desc, amount, category):
    with open("expenses.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([desc, amount, category, datetime.now().strftime("%Y-%m-%d")])
    print("Expense Added Successfully!")

def view_expenses():
    print("\nAll Expenses:")
    with open("expenses.csv", "r") as f:
        reader = csv.reader(f)
        for row in reader:
            print(row)

def search_category(category):
    print(f"\nExpenses in {category}:")
    with open("expenses.csv", "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[2].lower() == category.lower():
                print(row)

def category_total():
    totals = {}
    with open("expenses.csv", "r") as f:
        reader = csv.reader(f)
        for row in reader:
            category = row[2]
            amount = int(row[1])

            if category in totals:
                totals[category] += amount
            else:
                totals[category] = amount

    print("\nTotal Spending Per Category:")
    for cat, total in totals.items():
        print(cat, ":", total)

def monthly_total(month):
    total = 0
    with open("expenses.csv", "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[3].startswith(month):
                total += int(row[1])

    print("\nMonthly Total Spending:", total)

# Sample Data
add_expense("Lunch", 200, "Food")
add_expense("Bus Ticket", 50, "Travel")
add_expense("Shopping", 500, "Shopping")

view_expenses()
search_category("Food")
category_total()
monthly_total(datetime.now().strftime("%Y-%m"))
