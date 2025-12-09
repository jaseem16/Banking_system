import json
import os
import hashlib
from datetime import datetime

DATABASE = "user_database.json"

class BankSystem:

    def __init__(self):
        if not os.path.exists(DATABASE):
            with open(DATABASE, "w") as f:
                json.dump({}, f)

    def load_users(self):
        with open(DATABASE, "r") as f:
            return json.load(f)

    def save_users(self, data):
        with open(DATABASE, "w") as f:
            json.dump(data, f, indent=4)

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def register(self):
        users = self.load_users()

        username = input("Enter username: ")
        if username in users:
            print("Username already exists!")
            return

        password = input("Enter password: ")
        hashed = self.hash_password(password)

        users[username] = {
            "password": hashed,
            "balance": 0.0,
            "history": []
        }

        self.save_users(users)
        print("Registration successful!")

    def login(self):
        users = self.load_users()

        username = input("Enter username: ")
        password = input("Enter password: ")

        hashed = self.hash_password(password)

        if username in users and users[username]["password"] == hashed:
            print("Login successful!")
            return username
        else:
            print("Invalid credentials!")
            return None

    def deposit(self, user):
        users = self.load_users()

        amount = float(input("Enter deposit amount: "))

        if amount <= 0:
            print("Invalid amount!")
            return

        users[user]["balance"] += amount
        users[user]["history"].append({
            "type": "Deposit",
            "amount": amount,
            "time": str(datetime.now())
        })

        self.save_users(users)
        print(f"Successfully deposited {amount}")

    def withdraw(self, user):
        users = self.load_users()

        amount = float(input("Enter withdrawal amount: "))

        if amount <= 0:
            print("Invalid amount!")
            return

        if amount > users[user]["balance"]:
            print("Insufficient balance!")
            return

        users[user]["balance"] -= amount
        users[user]["history"].append({
            "type": "Withdraw",
            "amount": amount,
            "time": str(datetime.now())
        })

        self.save_users(users)
        print(f"Successfully withdrew {amount}")

    def check_balance(self, user):
        users = self.load_users()
        print(f"Your Balance: {users[user]['balance']}")

    def show_history(self, user):
        users = self.load_users()
        print("\n===== TRANSACTION HISTORY =====")
        for h in users[user]["history"]:
            print(f"{h['type']} | Amount: {h['amount']} | Time: {h['time']}")
