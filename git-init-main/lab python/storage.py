import json
from pathlib import Path

FILE_PATH = Path("expenses.json")

def load_expenses():
    if not FILE_PATH.exists():
        return []
    try:
        with FILE_PATH.open("r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        print("файл сломан")                   
        return []                              

def save_expenses(expenses):
    with FILE_PATH.open("w", encoding="utf-8") as f:
        json.dump(expenses, f, ensure_ascii=False)
