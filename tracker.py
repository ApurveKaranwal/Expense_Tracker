import csv
import datetime
import os

fname = "expenses.csv"

def main():
    while True:
        print('''\nWhat you wanna do today?
1) Add Expense
2) View Expense
3) Total Expense
4) Category-wise Expense
5) Delete Expense
6) Exit''')

        choice = int(input("Enter Choice: "))

        if choice == 1:
            add_expense()
        elif choice == 2:
            view_expense()
        elif choice == 3:
            total_expense()
        elif choice == 4:
            category_expense()
        elif choice == 5:
            delete_expense()
        elif choice == 6:
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


def add_expense():
    date = datetime.date.today()
    Category = input("Enter Category (like: food, clothing...): ")
    Amount = input("Enter Amount: ")
    Note = input("Enter any Note (like: spend on pizza...): ")

    with open(fname, 'a', newline='') as f:
        fieldnames = ["Date", "Category", "Amount", "Note"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if os.stat(fname).st_size == 0:
            writer.writeheader()
        writer.writerow({"Date": date, "Category": Category, "Amount": Amount, "Note": Note})
    print("✅ Expense added successfully!")


def view_expense():
    if not os.path.exists(fname) or os.stat(fname).st_size == 0:
        print("⚠️ No expenses found!")
        return

    with open(fname, 'r') as f1:
        reader = csv.DictReader(f1)
        print("\nDate\t\tCategory\tAmount\tNote")
        print("-" * 50)
        for row in reader:
            print(f"{row['Date']}\t{row['Category']}\t{row['Amount']}\t{row['Note']}")


def category_expense():
    totals = {}
    if not os.path.exists(fname) or os.stat(fname).st_size == 0:
        print("⚠️ No expenses found!")
        return

    with open(fname, 'r') as f2:
        reader = csv.DictReader(f2)
        for row in reader:
            category = row["Category"]
            amount = float(row['Amount'])
            totals[category] = totals.get(category, 0) + amount

    print("\nCategory Totals:")
    for cat, total in totals.items():
        print(f"{cat}: ₹{total:.2f}")


def total_expense():
    total = 0
    if not os.path.exists(fname) or os.stat(fname).st_size == 0:
        print("⚠️ No expenses found!")
        return

    with open(fname, 'r') as f3:
        reader = csv.DictReader(f3)
        for row in reader:
            amt = float(row["Amount"])
            total += amt
    print(f"\n💰 Total Expense: ₹{total:.2f}")


def delete_expense():
    if not os.path.exists(fname) or os.stat(fname).st_size == 0:
        print("⚠️ No expenses found to delete!")
        return

    view_expense()
    note_to_delete = input("\nEnter the Note or keyword of the expense you want to delete: ").strip()

    rows = []
    deleted = False

    with open(fname, 'r', newline='') as file:
        reader = csv.DictReader(file)
        fieldnames = reader.fieldnames
        for row in reader:
            if note_to_delete.lower() not in row['Note'].lower():
                rows.append(row)
            else:
                deleted = True

    with open(fname, 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    if deleted:
        print("✅ Expense deleted successfully!")
    else:
        print("⚠️ No matching record found!")


if __name__ == "__main__":
    main()
