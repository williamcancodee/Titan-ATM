import json
import os
from datetime import datetime
from logger import log_info

DATA_FILE = os.path.join(os.path.dirname(__file__), "data.json")

def load_data():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def create_account(name, pin, initial_deposit=0):
    data = load_data()
    acc_number = str(len(data) + 1001)
    data[acc_number] = {
        "name": name,
        "pin": pin,
        "balance": initial_deposit,
        "history": []
    }
    save_data(data)
    return acc_number

def verify_pin(account_number, pin):
    data = load_data()
    return account_number in data and data[account_number]["pin"] == pin
