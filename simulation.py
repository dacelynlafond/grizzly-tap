# simulation.py
# Simulates big game days to answer the business question:
# "How many servers do we need on a big game day?"

import random

HOURS_OPEN = 5              # game day service, 4 pm to 9 pm
MIN_CUSTOMERS = 40          # fewest customers in one hour on game day
MAX_CUSTOMERS = 100         # most customers in one hour on game day
CUSTOMERS_PER_SERVER = 15   # customers one server can handle in an hour
TRIALS = 1000               # number of game days to simulate for each choice


def simulate_game_day(servers):
    """Simulate one game day. Return the number of hours we were short-staffed."""
    short_hours = 0
    capacity = servers * CUSTOMERS_PER_SERVER
    for hour in range(HOURS_OPEN):
        customers = random.randint(MIN_CUSTOMERS, MAX_CUSTOMERS)
        if customers > capacity:
            short_hours = short_hours + 1
    return short_hours

Test it before committing. Temporarily add this to main.py, run it a few times, and you should get different numbers between 0 and 5. Then delete the line.

python
import simulation
print(simulation.simulate_game_day(5))
git add simulation.py
git commit -m "Add simulation of one game day"
git push
Commit 2: many trials, compare choices, recommend, and menu option

Commit message: Compare staffing levels and recommend servers

simulation.py (full file at this point)

python
# simulation.py
# Simulates big game days to answer the business question:
# "How many servers do we need on a big game day?"

import random

HOURS_OPEN = 5              # game day service, 4 pm to 9 pm
MIN_CUSTOMERS = 40          # fewest customers in one hour on game day
MAX_CUSTOMERS = 100         # most customers in one hour on game day
CUSTOMERS_PER_SERVER = 15   # customers one server can handle in an hour
TRIALS = 1000               # number of game days to simulate for each choice
GOOD_ENOUGH = 0.5           # max average short-staffed hours we accept per game day


def simulate_game_day(servers):
    """Simulate one game day. Return the number of hours we were short-staffed."""
    short_hours = 0
    capacity = servers * CUSTOMERS_PER_SERVER
    for hour in range(HOURS_OPEN):
        customers = random.randint(MIN_CUSTOMERS, MAX_CUSTOMERS)
        if customers > capacity:
            short_hours = short_hours + 1
    return short_hours


def average_short_hours(servers, trials):
    """Simulate many game days. Return the average short-staffed hours per day."""
    total = 0
    for trial in range(trials):
        total = total + simulate_game_day(servers)
    return total / trials


def run_simulation():
    """Test different numbers of servers, print a table, and recommend one."""
    options = [3, 4, 5, 6, 7]
    results = []

    print("\nSimulating", TRIALS, "game days for each staffing level...")
    print("Servers   Avg hours short-staffed per game day")
    for servers in options:
        average = average_short_hours(servers, TRIALS)
        results.append(average)
        print("  ", servers, "         ", round(average, 2))

    # Recommend the fewest servers that are short-staffed less than GOOD_ENOUGH hours
    recommended = 0
    for i in range(len(options)):
        if results[i] < GOOD_ENOUGH and recommended == 0:
            recommended = options[i]

    if recommended == 0:
        print("\nNone of the options were good enough. Test more servers.")
    else:
        print("\nRecommendation: schedule", recommended, "servers on game days.")