import json
import os

DATA = "Customer1_details.json"


def load_accounts(filepath: str = DATA) -> dict:
    if not os.path.exists(filepath):
        return {}
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read().strip()
    return json.loads(content) if content else {}


def save_accounts(accounts_data: dict, filepath: str = DATA) -> None:
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(accounts_data, f, indent=4)


class Bank_Account:
    def __init__(self, acc_id: str, owner: str, balance: float = 0):
        self.acc_id = acc_id
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float = 0):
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

    def to_dict(self) -> dict:
        return {
            "owner": self.owner,
            "balance": self.balance,
        }

    @classmethod
    def from_dict(cls, acc_id: str, data: dict) -> "Bank_Account":
        return cls(
            acc_id=acc_id,
            owner=data.get("owner", ""),
            balance=data.get("balance", 0),
        )


class Bank_system:  # a complete different system that checks and switches new members
    def __init__(self, filepath: str = DATA):
        self.filepath = filepath
        self.records = load_accounts(self.filepath)

    def get_or_create(self, acc_id: str, owner: str = "", balance: float = 0.0) -> Bank_Account:
        if acc_id in self.records:
            raise ValueError(f"Account {acc_id} already exists.")
        account = Bank_Account(acc_id, owner, balance)
        self.records[acc_id] = account.to_dict()
        save_accounts(self.records, self.filepath)
        return account

    def deposit(self, acc_id: str, amount: float) -> Bank_Account:
        account = self.get_or_create(acc_id)
        account.deposit(amount)
        self.records[acc_id] = account.to_dict()
        save_accounts(self.records, self.filepath)
        return account

    def withdraw(self, acc_id: str, amount: float) -> Bank_Account:
        account = self.get_or_create(acc_id)
        account.withdraw(amount)
        self.records[acc_id] = account.to_dict()
        save_accounts(self.records, self.filepath)
        return account
