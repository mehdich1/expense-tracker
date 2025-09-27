import csv, json, os
import datetime as dt

header = ["date", "category", "amount", "description"]
allowed_categories = ['food', 'transport', 'bills', 'entertainment']
today = dt.date.today()

if not os.path.exists("expenses.csv"):
    with open("expenses.csv", 'w', newline='') as f:
        expenses = csv.DictWriter(f, fieldnames=header)
        expenses.writeheader()

if not os.path.exists("expenses.json"):
    with open("expenses.json", 'w') as f:
        json.dump([], f)

def read_csv():
    with open("expenses.csv", 'r') as f:
        data = list(csv.DictReader(f))
    return [{k: str(v) for k, v in row.items()} for row in data]

def write_csv(expenses):
    with open("expenses.csv", 'w', newline='') as f:
        columns = csv.DictWriter(f, fieldnames=header)
        columns.writeheader()
        columns.writerows(expenses)

def read_json():
    with open("expenses.json", 'r') as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            data =[]
        for row in data:
            row['amount'] = str(row['amount'])
    return data

def write_json(expenses):
    with open("expenses.json", 'w') as f:
        json.dump(expenses, f, indent=4)

def validate_date(date_str):
    try:
        date_str = dt.datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        return None
    if date_str > today:
        print("invalid date. Must not be after today.")
        return None
    else:
        return str(date_str)

def validate_category(category):
    category = category.strip().lower()
    if not category or category not in allowed_categories:
        print("Invalid category. Allowed categories: food, transport, bills, entertainment")
        return None
    else:
        return category

def validate_amount(amount):
    try:
        amount = float(amount.strip())
    except ValueError:
        return None
    if amount > 0:
        return amount
    else:
        return None
    
def add_expense():
    while True:
        date = input("Date (must be in 'YYYY-MM-DD' format): ")
        valid_date = validate_date(date)
        if valid_date is not None:
            break
        else:
            print("Invalid input, try again.")
    while True:
        category = input("Category: ")
        valid_category = validate_category(category)
        if valid_category is not None:
            break
        else:
            print("Invalid input, try again.")
    while True:
        amount = input("Amount: ")
        valid_amount = validate_amount(amount)
        if valid_amount is not None:
            break
        else:
            print("Invalid input, try again.")
    while True:
        description = input("Description: ")
        if description:
            break
        else:
            print("Field must be filled.")
    expense = {'date': valid_date, 'category': valid_category, 'amount': valid_amount, 'description': description}
    data = read_json()
    data.append(expense)
    with open("expenses.csv", 'a', newline='') as f:
        line = csv.DictWriter(f, fieldnames=header)
        line.writerow(expense)
    with open("expenses.json", 'w') as f:
        json.dump(data, f, indent=4)
    print("Expense added successfully.")

def list_expense():
    data = read_json()
    if not data:
        print("No expenses recorded.")
    else:
        print("List of expenses:")
        for index, line in enumerate(data, start=1):
            print(f"""{index}- Date: {line['date']}
   Category: {line['category']}
   Amount: {line['amount']}
   Description: {line['description']}""")
            
def update_expense():
    data = read_json()
    if not data:
        print("No expenses to update.")
        return
    else:
        list_expense()
        while True:
            try:
                choice = int(input("Index of expense you want to update: "))
                if 1 <= choice <= len(data):
                    break
                else:
                    print("Invalid choice, try again.")
            except ValueError:
                print("Not valid index, try again.")
        chosen = data[choice - 1]
        new_date = input(f"New date (leave empty to keep {chosen['date']}): ").strip()
        if new_date:
            valid_date = validate_date(new_date)
            while valid_date is None:
                print("Error, date must be in 'YYYY-MM-DD' format, try again.")
                new_date = input(f"New date (leave empty to keep {chosen['date']}): ")
                valid_date = validate_date(new_date)
            if valid_date is not None:
                chosen['date'] = valid_date
        new_category = input(f"New category (leave empty to keep {chosen['category']}): ").strip()
        if new_category:
            valid_category = validate_category(new_category)
            while valid_category is None:
                print("Invalid category. Allowed categories: food, transport, bills, entertainment")
                new_category = input(f"New category (leave empty to keep {chosen['category']})").strip()
                valid_category = validate_category(new_category)
            if valid_category is not None:
                chosen['category'] = valid_category
        new_amount = input(f"New amount (leave empty to keep {chosen['amount']}): ").strip()
        if new_amount:
            valid_amount = validate_amount(new_amount)
            while valid_amount is None:
                print("Invalid input, amount must be positive and not null.")
                new_amount = input(f"New amount (leave empty to keep {chosen['amount']}): ").strip()
                valid_amount = validate_amount(new_amount)
            if valid_amount is not None:
                chosen['amount'] = valid_amount
        new_description = input(f"New description (leave empty to keep {chosen['description']}): ").strip()
        if new_description:
            chosen['description'] = new_description.strip()
        write_csv(data)
        write_json(data)
        print("Expense updated successfully.")
        
def delete_expense():
    data = read_json()
    if not data:
        print("No expense to delete.")
        return
    else:
        list_expense()
        while True:
            try:
                choice = int(input("Index of expense you want to delete: "))
                if 1 <= choice <= len(data):
                    break
                else:
                    print("Invalid choice, try again.")
            except ValueError:
                print("Invalid index, try again.")
        chosen = data[choice - 1]
        deleted = data.pop(choice - 1)
        print(f"Expense on {deleted['date']} for {deleted['category']} deleted successfully.")
        write_csv(data)
        write_json(data)

while True:
    print("""Menu :
- 'a': To add.
- 'l': To list.
- 'u': To update.
- 'd': To delete.
- 'q': To quit.\n""")
    while True:
        choice = input("Your action : ").strip().lower()
        if choice in ['a', 'l', 'u', 'd', 'q']:
            break
        else:
            print("Invalid action, try again.")
    if choice == 'a':
        add_expense()
    if choice == 'l':
        list_expense()
    if choice == 'u':
        update_expense()
    if choice == 'd':
        delete_expense()
    if choice == 'q':
        while True:
            s = input("Are you sure you want to quit? (Y/n) : ").lower().strip()
            if s in ['y', 'n']:
                break
            else:
                print("Invalid action, try again.")
        if s == 'y':
            print("End of session.")
            break
