import json
import os
from datetime import datetime
from logger import log_info

DATA_FILE = os.path.join(os.path.dirname(__file__), "data.json")

def load_data():
    if not os.path.exists(DATA_FILE):
        # create empty data file
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump({}, f)
        return {}
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        # if file is corrupted or unreadable, return empty dict
        return {}

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def deposit(account, amount):
    data = load_data()
    data[account]["balance"] += amount
    data[account]["history"].append({
        "type": "deposit",
        "amount": amount,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    save_data(data)
    # update balance logic here
    balance = data[account]["balance"]
    # record transaction (e.g., append to history)
    return float(balance)

def withdraw(account, amount):
    data = load_data()
    current_balance = data[account]["balance"]
    if amount > current_balance:
        raise Exception("Insufficient funds")
    new_balance = current_balance - amount
    data[account]["balance"] = new_balance
    data[account]["history"].append({
        "type": "withdrawal",
        "amount": amount,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    save_data(data)
    # record transaction
    return float(new_balance)

def view_history(account_number):
    data = load_data()
    return data[account_number]["history"]

def export_history(account_number, file_format="txt"):
    customers = load_data()
    if account_number not in customers:
        raise KeyError("Account not found.")
    history = customers[account_number].get("history", [])
    if not history:
        print("No transactions to export.")
        return
    filename = f"transactions_{account_number}.{file_format}"
    with open(filename, "w", encoding="utf-8") as f:
        for t in history:
            f.write(f"{t['timestamp']} - {t['type'].title()}: ${t['amount']}\n")
    print(f"Transaction history exported to {filename}")

