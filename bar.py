import csv

INVENTORY_FILE = "inventory.csv"
SALES_FILE = "sales.csv"
MAX_AMOUNT = 1000       # biggest whole number we accept for quantities
MAX_MONEY = 500         # biggest price or cost we accept

sales = []

# Main data: each menu item with its price, cost, quantity on hand, and reorder level
inventory = {}   # load_inventory() fills this with the csv data

# Loads inventory.csv into the inventory dictionary and changes text to int or float
def load_inventory():
    with open(INVENTORY_FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            inventory[row["item"]] = {
                    "price": float(row["price"]),
                    "cost": float(row["cost"]),
                    "quantity": int(row["quantity"]),
                    "reorder": int(row["reorder"])}

# Saves the inventory dictionary to inventory.csv
def save_inventory():
    with open(INVENTORY_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["item", "price", "cost", "quantity", "reorder"])
        for item, info in inventory.items():
            writer.writerow([item, info["price"], info["cost"],
                             info["quantity"], info["reorder"]])

# Prints a table of every item in inventory (menu option 1)
def view_inventory():
    print(f"\n{'Item':<20}{'Price':>8}{'Cost':>8}{'Qty':>6}{'Reorder':>9}")
    for item, info in inventory.items():
        print(f"{item:<20}${info['price']:>7.2f}${info['cost']:>7.2f}"
              f"{info['quantity']:>6}{info['reorder']:>9}")

# Loads sales.csv into the sales list
def load_sales():
    with open(SALES_FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            sales.append({
                "date": row["date"],
                "item": row["item"],
                "quantity": int(row["quantity"]),
                "total": float(row["total"]),
                "game_day": row["game_day"]})

# Saves every sale in the sales list to sales.csv
def save_sales():
    with open(SALES_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "item", "quantity", "total", "game_day"])
        for sale in sales:
            writer.writerow([sale["date"], sale["item"], sale["quantity"],
                             sale["total"], sale["game_day"]])

# Keeps asking until the user enters a whole number from 1 to MAX_AMOUNT
def get_positive_int(prompt):
    while True:
        text = input(prompt).strip()
        if text.isdigit() and int(text) > 0 and int(text) <= MAX_AMOUNT:
            return int(text)
        print("Please enter a whole number from 1 to " + str(MAX_AMOUNT) + " (no letters).")

# Keeps asking until the user enters a dollar amount (like 12.50) from 0.01 to MAX_MONEY
def get_positive_float(prompt):
    while True:
        text = input(prompt).strip()
        if text.replace(".", "", 1).isdigit() and float(text) > 0 and float(text) <= MAX_MONEY:
            return float(text)
        print("Please enter a number from 0.01 to " + str(MAX_MONEY) + " (no letters).")

# Returns True if the date is a real calendar date written as YYYY-MM-DD
def is_valid_date(date):
    parts = date.split("-")
    if len(parts) != 3:
        return False
    if len(parts[0]) != 4 or len(parts[1]) != 2 or len(parts[2]) != 2:
        return False
    if not "".join(parts).isdigit():
        return False

    year = int(parts[0])
    month = int(parts[1])
    day = int(parts[2])
    if year < 2000 or month < 1 or month > 12:
        return False

    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if year % 4 == 0:
        days_in_month[1] = 29   # leap year
    return day >= 1 and day <= days_in_month[month - 1]

# Restocks an existing item, or asks for details and adds a new item (menu option 3)
def add_or_update_item():
    item = input("Item name: ").strip().lower()
    if item == "":
        print("Item name cannot be blank. Nothing was changed.")
        return

    if item in inventory:
        amount = get_positive_int("How many to add? ")
        inventory[item]["quantity"] += amount
        print("Restocked.", item, "now has", inventory[item]["quantity"])
    else:
        print("New item! Enter its details.")
        price = get_positive_float("Menu price: $")
        cost = get_positive_float("Cost to make: $")
        quantity = get_positive_int("Starting quantity: ")
        reorder = get_positive_int("Reorder level: ")
        inventory[item] = {"price": price, "cost": cost,
                           "quantity": quantity, "reorder": reorder}
        print("Added", item)

# Records a customer order, checks the input, lowers stock, and adds it to the sales list (menu option 2)
def record_order():
    date = input("Date (YYYY-MM-DD): ").strip()
    if not is_valid_date(date):
        print("Please enter a real date like 2026-11-14. Nothing was recorded.")
        return

    item = input("Item ordered: ").strip().lower()
    if item not in inventory:
        print("That item is not on the menu. Nothing was recorded.")
        return

    quantity = get_positive_int("Quantity ordered: ")

    if quantity > inventory[item]["quantity"]:
        print("Not enough in stock. Only", inventory[item]["quantity"], "left.")
        return

    game_day = input("Was it a game day? (yes/no): ").strip().lower()
    if game_day != "yes" and game_day != "no":
        print("Please enter yes or no. Nothing was recorded.")
        return

    inventory[item]["quantity"] -= quantity
    total = round(quantity * inventory[item]["price"], 2)
    sales.append({"date": date, "item": item, "quantity": quantity,
                  "total": total, "game_day": game_day})
    print(f"Order recorded: {quantity} {item} = ${total:.2f}. {inventory[item]['quantity']} {item} left.")
