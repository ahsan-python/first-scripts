import json
import os
DATA = "Customer1_details.json"
def load_accounts(filepath: str = DATA)->dict:
    if not os.path.exists(filepath):
        return {}
    with open(filepath, "r", encoding="utf-8")as f:
        content = f.read().strip()
    return json.loads(content) if content else {}

def save_accounts(accounts_data: dict,filepath: str = DATA)->None:
    with open(filepath, "w", encoding="utf-8")as f:
        json.dump(accounts_data, f, indent = 4)

class Bank_Account:
    def __init__(self , acc_id : str,owner: str , balance : float = 0):
        self.acc_id = acc_id
        self.owner = owner
        self.balance = balance

    def deposit(self , amount : float = 0):
        if amount > 0:           
            self.balance += amount
            print(f"{amount} deposited. New balance = {self.balance}")
        else:
            print("Invalid deposit amount. Enter a value greater than 0.")

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            print("Invalid withdrawal amount. Add a value greater than 0.")
        elif amount <= self.balance:
            self.balance -= amount
            print(f"{amount} has been withdrawn. New balance: {self.balance}")
        else:
            print("Insufficient funds.")

    def get_balance(self) -> float:
        return self.balance
    def to_dict(self)-> dict:
        return{
               "owner" : self.owner,
               "balance": self.balance,
        }
    @classmethod
    def from_dict(cls , acc_id : str, data : dict)->"Bank_Account":
        return cls(
            acc_id=acc_id,
            balance=data.get("balance",0)
        )
records = load_accounts() # checks data from old regiter and puts them in a register named as registers.
if "ACC1001" in records: 
    customer1 = Bank_Account.from_dict("ACC1001" , records["ACC1001"]) # if old data presents. It stores them in class Bank_Accounts in a form of an object.
else:
    customer1 = Bank_Account("ACC1001" , "Zain" , 5000) " if not present. It creates a new bank Account on zain and gives zain's account a unique ID for representation,
    records["ACC1001"] = customer1.to_dict() # stores the object from records in form of a dictionary.
    save_accounts(records) # saves the new records.
