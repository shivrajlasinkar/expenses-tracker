from expense_core12 import Expense, save_expenses , load_expenses

my_expenses = []

my_expenses.append(Expense("Chai",15))
my_expenses.append(Expense("Notebook", 100))

try:
    my_expenses.append(Expense("Wrong Entry", -50))
except ValueError as e:
    print("Block invalid expense:",e)
    
save_expenses("expenses.json", my_expenses)
loaded = load_expenses("expenses.json")
print("Loaded from JSON:", loaded)

print("Missing file test:", load_expenses("not_found.json"))