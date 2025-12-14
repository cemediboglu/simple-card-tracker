# Simple Credit Card Spending Tracker - Beginner
# Only uses numpy and basic Python


import numpy as np
from datetime import datetime   # For automatic date stamping of transactions
import json                     # For saving/loading transactions to/from JSON file
import os                       # For checking if JSON file exists

# List to hold all transactions (each transaction is a dictionary)
spendings = []

# Load previous transactions from JSON file if it exists
# This makes data persistent between program runs
if os.path.exists("spending.json"):
    try:
        with open("spending.json", "r", encoding="utf-8") as f:
            loaded_data = json.load(f)
            for item in loaded_data:
                spending = { #no issue if it had different name than below spending dictionary
                    "amount": item["amount"],
                    "category": item["category"],
                    "date": item["date"]
                }
                spendings.append(spending) #no issue if it had different name than below spending dictionary
        print(f"{len(spendings)} previous transactions loaded.")
    except:
        print("Could not load previous data (file may be corrupted).")

# Welcome message
print("Credit Card Spending Tracker")
print("=============================")

# Main menu loop
while True:
    print("\n1 - Add new transaction")
    print("2 - View all transactions")
    print("3 - Full report (NumPy)")
    print("4 - Spending limit check")
    print("5 - Current month report")
    print("6 - Exit")

    choice = input("\nYour choice (1-6): ")

    # Add new transaction with input validation
    if choice == "1":
        try:
            amount = float(input("Amount (TL): "))
            if amount <= 0:
                print("Amount must be positive!")
                continue

            category = input("Category (food, shopping, bills etc): ").strip()
            if category == "":
                category = "Other"
            else:
                category = category.title()

            # Automatic current date for the transaction
            current_date = datetime.now().strftime("%Y-%m-%d")

            # Create transaction dictionary and add to list
            spending = {
                "amount": amount,
                "category": category,
                "date": current_date
            }
            spendings.append(spending)
            print(f"{amount} TL - {category} ({current_date}) added!")

        except ValueError:
            print("Please enter a valid number!")

    # Display all transactions with numbering and formatting
    elif choice == "2":
        if len(spendings) == 0:
            print("\nNo transactions yet.")
        else:
            print(f"\nAll Transactions ({len(spendings)} items):")
            print("-" * 55)
            for i, s in enumerate(spendings, 1):
                print(f"{i}. {s['date']} | {s['amount']:>8.2f} TL → {s['category']}")

    # Full report using NumPy for calculations
    elif choice == "3":
        if len(spendings) == 0:
            print("\nNo data for report.")
        else:
            amounts = np.array([s["amount"] for s in spendings])
            categories = [s["category"] for s in spendings]

            print(f"\nFull Report (NumPy)")
            print("-" * 40)
            print(f"Total Spending     : {amounts.sum():.2f} TL")
            print(f"Average Spending   : {amounts.mean():.2f} TL")
            print(f"Highest Transaction: {amounts.max():.2f} TL")
            print(f"Lowest Transaction : {amounts.min():.2f} TL")
            print(f"Total Transactions : {len(amounts)}")

            # Category breakdown
            unique_categories = np.unique(categories)
            print(f"\nSpending by Category")
            print("-" * 40)
            for cat in unique_categories:
                cat_amounts = amounts[np.array(categories) == cat]
                cat_total = cat_amounts.sum()
                cat_percentage = (cat_total / amounts.sum()) * 100
                print(f"{cat:<15} : {cat_total:>8.2f} TL  ({cat_percentage:5.1f}%)")

            # Highest spending category
            if len(unique_categories) > 0:
                max_cat = None
                max_total = 0
                for cat in unique_categories:
                    cat_total = amounts[np.array(categories) == cat].sum()
                    if cat_total > max_total:
                        max_total = cat_total
                        max_cat = cat

                print(f"\nHighest Spending Category:")
                print(f"  → {max_cat} : {max_total:.2f} TL")

    # Spending limit check
    elif choice == "4":
        if len(spendings) == 0:
            print("No transactions yet for limit check.")
        else:
            try:
                limit = float(input("Enter your monthly spending limit (TL): "))
                if limit <= 0:
                    print("Limit must be positive!")
                else:
                    total_spending = np.array([s["amount"] for s in spendings]).sum()
                    if total_spending > limit:
                        excess = total_spending - limit
                        print(f"\nWARNING! Limit exceeded!")
                        print(f"Total spending : {total_spending:.2f} TL")
                        print(f"Limit          : {limit:.2f} TL")
                        print(f"Excess amount  : {excess:.2f} TL")
                    else:
                        remaining = limit - total_spending
                        print(f"\nCongratulations! You are under the limit.")
                        print(f"Total spending : {total_spending:.2f} TL")
                        print(f"Limit          : {limit:.2f} TL")
                        print(f"Remaining budget: {remaining:.2f} TL")
            except ValueError:
                print("Please enter a valid number!")

    # Current month report
    elif choice == "5":
        if len(spendings) == 0:
            print("\nNo transactions this month.")
        else:
            current_month = datetime.now().strftime("%Y-%m")  # e.g. 2025-12
            monthly_spendings = [s for s in spendings if s["date"].startswith(current_month)]

            if len(monthly_spendings) == 0:
                print(f"\nNo transactions in {current_month}.")
            else:
                amounts = np.array([s["amount"] for s in monthly_spendings])
                print(f"\n{current_month} Monthly Report")
                print("-" * 40)
                print(f"Total spending this month : {amounts.sum():.2f} TL")
                print(f"Number of transactions    : {len(amounts)}")
                print(f"Average transaction       : {amounts.mean():.2f} TL")

    # Exit and save data
    elif choice == "6":
        # Save all transactions to JSON file for persistence
        with open("spending.json", "w", encoding="utf-8") as f:
            json.dump(spendings, f, indent=2, ensure_ascii=False)
        print("Transactions saved to spending.json")
        print("Goodbye! Keep tracking your spending.")
        break

    else:
        print("Invalid choice, please enter 1-6.")