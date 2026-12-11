# Grizzly Tap

## Business Problem

Grizzly Tap is a sports bar near campus. On big game days it needs more food
and staff than on a normal night, but planning is done by guesswork. This app
keeps inventory and order records in one place so the manager can plan.

## Business Question

How much food and staff do we need on a game day compared to a normal night?

## How to Run

1. Clone the repository:

   ```
   git clone https://github.com/dacelynlafond/grizzly-tap.git
   cd grizzly-tap
   ```

2. Install the library this app uses:

   ```
   pip install matplotlib
   ```

3. Run the app (use `python3` on a Mac):

   ```
   python main.py
   ```

4. Choose an option from the menu. Choose 8 to save and exit.

## Menu Options

1. View Inventory
2. Record Customer Order
3. Add/Restock Item
4. Show Low Stock Alerts
5. Sales Report
6. Run Staffing and Inventory Simulation
7. Show Charts
8. Save and Exit

## Files

- `main.py` - menu loop; run this file
- `bar.py` - loads, saves, views, and updates inventory; records orders
- `alerts.py` - shows items at or below their reorder level
- `reports.py` - sales report and charts; also works out the weekday for each date
- `simulation.py` - simulates normal nights and game days to find how many servers and how much food are needed
- `inventory.csv` - menu items, prices, costs, stock, and reorder levels
- `sales.csv` - customer orders that have been recorded
- `employees.csv` - employee data
- `units_by_item.png` - units sold by item chart
- `revenue_by_day.png` - revenue by day chart
- `simulation_results.png` - chart of how many servers are needed to avoid being short-staffed
- `.gitignore` - files Git should leave out of the repository

## Charts

![Units sold by item](units_by_item.png)

This chart shows how many units of each item were sold on game days (orange) and normal days (blue). Soda (65) and fries (60) sell far more on game days than on normal days, and draft beer is the top seller overall (80 units), so these three should be restocked first before a game day.

![Revenue by day](revenue_by_day.png)

Orange bars are game days and blue bars are normal days. Saturday, November 14 (a game day) made the most revenue at $833.50, so the bar should be staffed more on game-day Saturdays. The weekday under each bar is worked out in `reports.py` by counting the days since January 1, 2000 (a Saturday) and taking the remainder after dividing by 7.

## Simulation

**Question:** How many servers and how much food do we need on a game day compared to a normal night?

**How it works:** The simulation pretends to run the bar for 5 hours (4 pm to 9 pm) many times and uses random numbers to act like real customers showing up.

1. Each hour, a random number of customers arrive. On a normal night it is 10 to 40 customers an hour. On a game day it is 40 to 100 customers an hour.
2. Each server can handle 15 customers an hour. If more customers arrive than the servers can handle, that hour counts as short-staffed.
3. Each customer also orders a random 1 to 3 items, which gives the total food and drinks needed for the night.
4. I repeated this for 10,000 normal nights and 10,000 game days, for 2, 3, 4, 5, 6, and 7 servers, and took the average of each result. Running it 10,000 times gives a more reliable answer than a single night, because one night could be unusually slow or busy by luck.
5. The program recommends the fewest servers that are short-staffed less than half an hour on average per night.
6. It prints the average number of items ordered on a normal night and on a game day. Finally, it adds up everything currently in inventory and compares it to the food a game day needs, with a warning if we are short.

![Staffing results](simulation_results.png)

**Recommendation:** On a game day, schedule 7 servers. With 6 servers, we are short-staffed about 50 minutes per game day, which may be OK if the owner wants to save on wages. With 7, we are never short-staffed, but it costs an extra server's wages for the whole shift. On a normal night, schedule 3 servers.

**Assumption:** Every hour is equally busy. In real life, the hour before kickoff and halftime are probably much busier than the end of the game.

## Author

Dacelyn LaFond
