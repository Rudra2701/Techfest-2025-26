import sqlite3
from datetime import datetime
import random

conn = sqlite3.connect("bankin database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    acc_no TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    pin TEXT NOT NULL,
    balance REAL NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    acc_no TEXT,
    type TEXT,
    amount REAL,
    timestamp TEXT
)
""")
conn.commit()

def create_account():
    name = input("Enter your name: ")
    pin = input("Set a 4-digit PIN: ")
    deposit = float(input("Initial deposit amount (Do not use commas(,)) : "))
    acc_no = f"AC{random.randint(1000, 8499)}"
    cursor.execute("SELECT acc_no FROM accounts WHERE acc_no = ?", (acc_no,))
    while cursor.fetchone():
        acc_no = f"AC{random.randint(1000, 8499)}"

    cursor.execute("INSERT INTO accounts VALUES (?, ?, ?, ?)", (acc_no, name, pin, deposit))
    cursor.execute("INSERT INTO transactions (acc_no, type, amount, timestamp) VALUES (?, 'create', ?, ?)",
                   (acc_no, deposit, datetime.now().isoformat()))
    conn.commit()
    print(f" Account created! Your account number is {acc_no}")

def login():
    acc_no = input("Enter account number: ")
    pin = input("Enter PIN: ")
    cursor.execute("SELECT * FROM accounts WHERE acc_no = ? AND pin = ?", (acc_no, pin))
    account = cursor.fetchone()
    if account:
        print(f" Welcome back, {account[1]}!")
        return acc_no
    else:
        print(" Invalid credentials.")
        return None

def deposit(acc_no):
    amount = float(input("Enter amount to deposit: "))
    cursor.execute("UPDATE accounts SET balance = balance + ? WHERE acc_no = ?", (amount, acc_no))
    cursor.execute("INSERT INTO transactions (acc_no, type, amount, timestamp) VALUES (?, 'deposit', ?, ?)",
                   (acc_no, amount, datetime.now().isoformat()))
    conn.commit()
    print(f" ₹{amount} deposited.")

def withdraw(acc_no):
    amount = float(input("Enter amount to withdraw: "))
    cursor.execute("SELECT balance FROM accounts WHERE acc_no = ?", (acc_no,))
    balance = cursor.fetchone()[0]
    if amount <= balance:
        cursor.execute("UPDATE accounts SET balance = balance - ? WHERE acc_no = ?", (amount, acc_no))
        cursor.execute("INSERT INTO transactions (acc_no, type, amount, timestamp) VALUES (?, 'withdraw', ?, ?)",
                       (acc_no, amount, datetime.now().isoformat()))
        conn.commit()
        print(f" ₹{amount} withdrawn.")
    else:
        print(" Insufficient balance.")

def show_balance(acc_no):
    cursor.execute("SELECT balance FROM accounts WHERE acc_no = ?", (acc_no,))
    balance = cursor.fetchone()[0]
    print(f" Current balance: ₹{balance}")

def show_history(acc_no):
    cursor.execute("SELECT type, amount, timestamp FROM transactions WHERE acc_no = ? ORDER BY timestamp DESC", (acc_no,))
    history = cursor.fetchall()
    print("Transaction History:")
    for t in history:
        print(f" - {t[0].capitalize()} ₹{t[1]} on {t[2][:19]}")

def main():
    print("\nWelcome to Bank for India or Bankin [UPDATE 3]")
    print("Licensed under APACHE License Version 2 ")
    print("Created by the 8th B Tech fest group ")
    print("A database file will be created on the folder in which this program is. Deleting it may cause issues or bugs in the app") 
    print("Type 'exit' anytime to quit.\n")

    while True:
        print("\nAvailable commands:")
        print("  create   - Create a new account")
        print("  login    - Log in to your account")
        print("  exit     - Exit the app")
        cmd = input("bankin> ").strip().lower()

        if cmd == "exit":
            print("Goodbye from Bankin!")
            break
        elif cmd == "create":
            create_account()
        elif cmd == "login":
            acc_no = login()
            if acc_no:
                while True:
                    print("\nAccount Menu:")
                    print("  deposit   - Deposit money")
                    print("  withdraw  - Withdraw money")
                    print("  balance   - Show balance")
                    print("  history   - Show transaction history")
                    print("  logout    - Log out")
                    sub_cmd = input("bankin> ").strip().lower()
                    if sub_cmd == "logout":
                        print("Logged out.")
                        break
                    elif sub_cmd == "deposit":
                        deposit(acc_no)
                    elif sub_cmd == "withdraw":
                        withdraw(acc_no)
                    elif sub_cmd == "balance":
                        show_balance(acc_no)
                    elif sub_cmd == "history":
                        show_history(acc_no)
                    else:
                        print(" Unknown command.")
        else:
            print(" Unknown command.")

if __name__ == "__main__":
    main()
'''
   Copyright 2025 Abhir Borawake, Rudra Shivhare

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
'''