expenses = []

def add_expense(name,amount):
    expense ={"name":name,"amount":amount}
    expenses.append(expense)

def total_expenses():
    total = 0
    for e in expenses:
        total +=e["amount"]
    return total

def show_expenses():
    for e in expenses:
        print(f"{e['name']} : ${e['amount']}")

add_expense("Tea",20)
add_expense("Bus",35)
print(expenses)
show_expenses()
print("Total:",total_expenses())        