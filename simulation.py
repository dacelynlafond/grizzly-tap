import matplotlib.pyplot as plt
import random

HOURS_OPEN = 5              # service hours, 4 pm to 9 pm
NORMAL_MIN = 10             # fewest customers in one hour on a normal night
NORMAL_MAX = 40             # most customers in one hour on a normal night
GAME_MIN = 40               # fewest customers in one hour on game day
GAME_MAX = 100              # most customers in one hour on game day
CUSTOMERS_PER_SERVER = 15   # customers one server can handle in an hour
TRIALS = 10000              # number of nights to simulate
GOOD_ENOUGH = 0.5           # max average short-staffed hours we accept per night
SERVER_OPTIONS = [2, 3, 4, 5, 6, 7]


def simulate_short_hours(min_customers, max_customers, servers):
    """Simulate one night. Return the number of hours we were short-staffed."""
    short_hours = 0
    capacity = servers * CUSTOMERS_PER_SERVER
    for hour in range(HOURS_OPEN):
        customers = random.randint(min_customers, max_customers)
        if customers > capacity:
            short_hours = short_hours + 1
    return short_hours


def simulate_items(min_customers, max_customers):
    """Simulate one night. Return the number of food/drink items ordered."""
    items = 0
    for hour in range(HOURS_OPEN):
        customers = random.randint(min_customers, max_customers)
        for customer in range(customers):
            items = items + random.randint(1, 3)   # each customer orders 1 to 3 items
    return items


def average_short_hours(min_customers, max_customers, servers):
    """Simulate many nights. Return the average short-staffed hours per night."""
    total = 0
    for trial in range(TRIALS):
        total = total + simulate_short_hours(min_customers, max_customers, servers)
    return total / TRIALS


def average_items(min_customers, max_customers):
    """Simulate many nights. Return the average items ordered per night."""
    total = 0
    for trial in range(TRIALS):
        total = total + simulate_items(min_customers, max_customers)
    return total / TRIALS


def best_servers(results):
    """Return the fewest servers whose short-staffed hours are good enough (0 if none)."""
    for i in range(len(SERVER_OPTIONS)):
        if results[i] < GOOD_ENOUGH:
            return SERVER_OPTIONS[i]
    return 0


def run_simulation(inventory):
    """Compare a normal night to a game day for staffing and food."""
    print("\nSimulating", TRIALS, "normal nights and", TRIALS, "game days...")

    # Part 1: staffing
    normal_results = []
    game_results = []
    print("\nAverage hours short-staffed per night")
    print("Servers   Normal night   Game day")
    for servers in SERVER_OPTIONS:
        normal_avg = average_short_hours(NORMAL_MIN, NORMAL_MAX, servers)
        game_avg = average_short_hours(GAME_MIN, GAME_MAX, servers)
        normal_results.append(normal_avg)
        game_results.append(game_avg)
        print("  ", servers, "         ", round(normal_avg, 2), "         ", round(game_avg, 2))

    normal_servers = best_servers(normal_results)
    game_servers = best_servers(game_results)

    # Part 2: food
    normal_items = average_items(NORMAL_MIN, NORMAL_MAX)
    game_items = average_items(GAME_MIN, GAME_MAX)

    print("\nAverage items ordered per night")
    print("Normal night:", round(normal_items), "items")
    print("Game day:    ", round(game_items), "items")
    print("A game day needs about", round(game_items / normal_items, 1), "times the food of a normal night.")

    # Part 3: do we have enough stock on hand for a game day?
    total_stock = 0
    for item in inventory:
        total_stock = total_stock + inventory[item]["quantity"]

    print("\nTotal items in stock right now:", total_stock)
    if total_stock >= game_items:
        print("Current stock covers a game day.")
    else:
        short = round(game_items - total_stock)
        print("WARNING: current stock is about", short, "items short for a game day. Restock before game day!")

    # Recommendations
    print("\n--- Recommendation ---")
    if normal_servers == 0 or game_servers == 0:
        print("Some options were not good enough. Test more servers.")
    else:
        print("Normal night: schedule", normal_servers, "servers.")
        print("Game day: schedule", game_servers, "servers (" + str(game_servers - normal_servers) + " more than a normal night).")

    # Chart 1: staffing, normal night vs game day
    plt.figure()
    plt.plot(SERVER_OPTIONS, normal_results, marker="o", color="steelblue", label="Normal night")
    plt.plot(SERVER_OPTIONS, game_results, marker="o", color="orange", label="Game day")
    plt.title("Hours Short-Staffed by Number of Servers")
    plt.xlabel("Number of Servers")
    plt.ylabel("Avg Hours Short-Staffed")
    plt.legend()
    plt.savefig("simulation_results.png")
    plt.show()
    plt.close()

    print("Chart saved: simulation_results.png")