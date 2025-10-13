import csv
import datetime
import os
fname="expenses.csv"

def main():
    print('''what you wanna do today?
1)Add Expense
2)View Expense
3)Total Expense
4)Category wise Expense
5)Exit''')
    choice=int(input("Enter Choice: "))
    if choice==1:
        add_expense()
    if choice==2:
        view_expense()
    if choice==3:
        total_expense()
    if choice==4:
        catergory_expense()
    #if choice==5:
        #exit


def add_expense():
    date=datetime.date.today()
    Category=input("Enter Category (like: food, clothing...): ")
    Amount=input("Enter Amount: ")
    Note=input("Enter any Note(like: spend on pizza...): ")

    with open(fname,'a',newline='') as f:
        fieldnames=["Date","Category","Amount","Note"]
        writer=csv.DictWriter(f,fieldnames=fieldnames)
        if os.stat(fname).st_size == 0:
            writer.writeheader()
        writer.writerow({"Date":date,"Category":Category,"Amount":Amount,"Note":Note})


def view_expense():
    with open(fname,'r') as f1:
        reader=csv.DictReader(f1)
        for row in reader:
            print(row['Date'], row['Category'],row['Amount'],row['Note'])

def catergory_expense():
    totals={}
    with open(fname,'r') as f2:
        reader=csv.DictReader(f2)
        for row in reader:
            category=row["Category"]
            amount=float(row['Amount'])
            totals[category]=totals.get(category,0)+amount
        print("Category total: ",totals)


def total_expense():
    total=0
    with open(fname,'r',) as f3:
        reader=csv.DictReader(f3)
        for row in reader:
            amt=float(row["Amount"])
            total+=amt
        print(f"Total Amount: {total} ")


if __name__ == "__main__":
    main()