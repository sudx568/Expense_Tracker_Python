import csv
from collections import defaultdict
from datetime import datetime

FILE_NAME = "expenses.csv"


def add_expense():

    try:

        amount = float(input("Enter Amount: "))
        category = input("Enter Category: ")
        description = input("Enter Description: ")
        date = input("Enter Date (YYYY-MM-DD): ")

        datetime.strptime(date, "%Y-%m-%d")

        with open(FILE_NAME, "a", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([date, category, description, amount])

        print("Expense Added Successfully")

    except ValueError:

        print("Invalid Input")


def view_expenses():

    try:

        with open(FILE_NAME, "r") as file:

            reader = csv.reader(file)

            for row in reader:
                print(row)

    except FileNotFoundError:

        print("No Expense File Found")


def filter_category():

    category = input("Enter Category: ")

    with open(FILE_NAME, "r") as file:

        reader = csv.reader(file)

        for row in reader:

            if len(row) > 1 and row[1].lower() == category.lower():

                print(row)


def filter_date():

    start = input("Start Date (YYYY-MM-DD): ")
    end = input("End Date (YYYY-MM-DD): ")

    start_date = datetime.strptime(start, "%Y-%m-%d")
    end_date = datetime.strptime(end, "%Y-%m-%d")

    with open(FILE_NAME, "r") as file:

        reader = csv.reader(file)

        for row in reader:

            if row[0] == "Date":
                continue

            expense_date = datetime.strptime(row[0], "%Y-%m-%d")

            if start_date <= expense_date <= end_date:

                print(row)


def monthly_summary():

    totals = defaultdict(float)

    total_spending = 0

    with open(FILE_NAME, "r") as file:

        reader = csv.reader(file)

        for row in reader:

            if row[0] == "Date":
                continue

            category = row[1]
            amount = float(row[3])

            totals[category] += amount
            total_spending += amount

    print("Monthly Summary")

    for category, amount in totals.items():

        percent = (amount / total_spending) * 100

        print(
            category,
            "- ₹",
            amount,
            f"({percent:.2f}%)"
        )

    print("Total Spending = ₹", total_spending)


while True:

    print(" EXPENSE TRACKER ")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Filter By Category")
    print("4. Filter By Date Range")
    print("5. Monthly Summary")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        filter_category()

    elif choice == "4":
        filter_date()

    elif choice == "5":
        monthly_summary()

    elif choice == "6":
        print("Program Close")
        break

    else:
        print("Invalid")