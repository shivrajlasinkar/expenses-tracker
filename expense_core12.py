import json

class Expense:
    def __init__(self,title, amount):
        if amount <=0:
            raise ValueError("Amount 0 se bada hona chahiye!")
        
            
        self.title = title 
        self.amount  = amount
    
    def to_dict(self): 
        return {"title":self.title, "amount":self.amount}
    def __str__(self): 
        return f"{self.title} - Rs.{self.amount}"
    
    
def save_expenses(filename, expense_list):
    data = [e.to_dict() for e in expense_list]
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)
            
            
            
def load_expenses(filename):
    try:
        with open(filename,"r") as f:
            return json.load(f)
    except FileNotFoundError:
        return[]
        
        

    
if __name__ == "__main__":
    test_exp = Expense("Chai", 20)
    print("Direct test:", test_exp)
        

        