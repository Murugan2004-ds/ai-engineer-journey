import json

expenses = []

def add_expense(name,amount):
    expense ={"name":name,"amount":amount}
    expenses.append(expense)
    save_expenses()

def total_expenses():
    total = 0
    for e in expenses:
        total +=e["amount"]
    return total

def show_expenses():
    for e in expenses:
        print(f"{e['name']} : ${e['amount']}")

def save_expenses():
    with open("expenses.json","w") as f:
        json.dump(expenses,f)
    
def load_expenses():
    try:
        with open("expenses.json","r")as f:
            data = json.load(f)
            expenses.extend(data)
    except FileNotFoundError:
        pass        
load_expenses()

while True:
    print("\n1. Add expense")
    print("2.Show expenses")
    print("3.Show total")
    print("4.Exit")
    choice = input("Choose: ")

    if choice == "1":
        name = input("Enter expense name: ")
        try:
            amount = float(input("Enter expense amount: "))
            add_expense(name,amount)
        except ValueError:
            print("Invalid amount")
              
    elif choice == "2":
        show_expenses()
    elif choice == "3":
        print(f"Total expenses: ${total_expenses()}")
    elif choice == "4":
        break
    else:
        print("Invalid choice") 

                  
       