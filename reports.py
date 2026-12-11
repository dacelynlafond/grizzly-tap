import matplotlib.pyplot as plt

DAYS_IN_MONTH = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
WEEKDAYS = ["Sat", "Sun", "Mon", "Tue", "Wed", "Thu", "Fri"]   # January 1, 2000 was a Saturday

# Adds up the quantity sold for each item and returns a dictionary
def units_by_item(sales_list):
    totals = {}
    for sale in sales_list:
        item = sale["item"]
        if item in totals:
            totals[item] += sale["quantity"]
        else:
            totals[item] = sale["quantity"]
    return totals

# Adds up the revenue for each date and returns a dictionary
def revenue_by_day(sales_list):
    totals = {}
    for sale in sales_list:
        date = sale["date"]
        if date in totals:
            totals[date] += sale["total"]
        else:
            totals[date] = sale["total"]
    return totals

# Returns the weekday ("Mon", "Tue", ...) for a date written as YYYY-MM-DD
# It counts the days since January 1, 2000 (a Saturday), then uses the remainder after dividing by 7
def get_weekday(date):
    parts = date.split("-")
    year = int(parts[0])
    month = int(parts[1])
    day = int(parts[2])

    days = 0

    # Add every full year since 2000
    for y in range(2000, year):
        if y % 4 == 0:
            days = days + 366
        else:
            days = days + 365

    # Add every full month so far this year
    for m in range(1, month):
        days = days + DAYS_IN_MONTH[m - 1]
        if m == 2 and year % 4 == 0:
            days = days + 1   # leap year

    # Add the days so far this month (the 1st adds 0)
    days = days + day - 1

    return WEEKDAYS[days % 7]

# Makes a dictionary of date -> "yes" or "no" saying if that date was a game day
def game_day_by_date(sales_list):
    result = {}
    for sale in sales_list:
        if sale["game_day"] == "yes":
            result[sale["date"]] = "yes"
        elif sale["date"] not in result:
            result[sale["date"]] = "no"
    return result

# Shows two charts (revenue by day, units sold by item) and saves them as .png files
def show_charts(sales_list):
    if len(sales_list) == 0:
        print("No sales recorded yet. Nothing to chart.")
        return

    # Chart 1: revenue by day, with weekday labels and game days in orange
    daily = revenue_by_day(sales_list)
    game_days = game_day_by_date(sales_list)
    dates = sorted(daily.keys())

    # Keep only the 7 most recent dates
    if len(dates) > 7:
        dates = dates[-7:]

    labels = []
    game_x = []
    game_y = []
    normal_x = []
    normal_y = []
    for i in range(len(dates)):
        date = dates[i]
        # Turns "2026-11-14" into "Sat"
        weekday = get_weekday(date)
        labels.append(weekday + "\n" + date[5:])

        if game_days[date] == "yes":
            game_x.append(i)
            game_y.append(daily[date])
        else:
            normal_x.append(i)
            normal_y.append(daily[date])

    plt.bar(game_x, game_y, color="orange", label="Game day")
    plt.bar(normal_x, normal_y, color="steelblue", label="Normal day")
    plt.xticks(range(len(dates)), labels)
    plt.title("Revenue by Day, " + dates[0] + " to " + dates[-1])
    plt.xlabel("Date")
    plt.ylabel("Revenue ($)")
    plt.legend()
    plt.tight_layout()
    plt.savefig("revenue_by_day.png")
    plt.show()
    plt.close()

    # Chart 2: units sold by item, game day vs normal day side by side
    game_sales = []
    normal_sales = []
    for sale in sales_list:
        if sale["game_day"] == "yes":
            game_sales.append(sale)
        else:
            normal_sales.append(sale)

    all_units = units_by_item(sales_list)
    game_units = units_by_item(game_sales)
    normal_units = units_by_item(normal_sales)

    item_names = list(all_units.keys())
    game_values = []
    normal_values = []
    game_positions = []
    normal_positions = []
    for i in range(len(item_names)):
        name = item_names[i]

        # If an item had no sales on that kind of day, count it as 0
        if name in game_units:
            game_values.append(game_units[name])
        else:
            game_values.append(0)

        if name in normal_units:
            normal_values.append(normal_units[name])
        else:
            normal_values.append(0)

        # Shift the bars left and right so they sit side by side
        game_positions.append(i - 0.2)
        normal_positions.append(i + 0.2)

    plt.bar(game_positions, game_values, width=0.4, color="orange", label="Game day")
    plt.bar(normal_positions, normal_values, width=0.4, color="steelblue", label="Normal day")
    plt.xticks(range(len(item_names)), item_names, rotation=45, ha="right")
    plt.title("Units Sold by Item, Game Day vs Normal Day (All Orders)")
    plt.xlabel("Item")
    plt.ylabel("Units Sold")
    plt.legend()
    plt.tight_layout()
    plt.savefig("units_by_item.png")
    plt.show()
    plt.close()

    print("Charts saved: units_by_item.png and revenue_by_day.png")


# Prints a summary of all recorded sales
def show_sales_report(sales_list):
    if len(sales_list) == 0:
        print("No sales recorded yet. Record some orders first.")
        return

    # Total revenue, game day revenue, and normal day revenue
    total_revenue = 0
    game_revenue = 0
    normal_revenue = 0
    for sale in sales_list:
        total_revenue += sale["total"]
        if sale["game_day"] == "yes":
            game_revenue += sale["total"]
        else:
            normal_revenue += sale["total"]

    order_count = len(sales_list)
    average_order = total_revenue / order_count

    # Find the top seller
    units = units_by_item(sales_list)
    top_item = ""
    top_units = 0
    for item in units:
        if units[item] > top_units:
            top_item = item
            top_units = units[item]

    print("\n--- Grizzly Tap Sales Report ---")
    print(f"Orders recorded:   {order_count}")
    print(f"Total revenue:     ${total_revenue:.2f}")
    print(f"Average per order: ${average_order:.2f}")
    print(f"Top seller:        {top_item} ({top_units} sold)")
    print(f"Game day revenue:  ${game_revenue:.2f}")
    print(f"Normal day revenue: ${normal_revenue:.2f}")

    print("\nUnits sold by item:")
    for item in units:
        print(f"   {item}: {units[item]}")