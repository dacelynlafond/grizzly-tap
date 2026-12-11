# alerts.py
# Low stock alert for Grizzly Tap

# Menu option 4: prints every item at or below its reorder level
def low_stock_alert(inventory):
    print("\n--- LOW STOCK ALERT ---")
    count = 0

    for name in inventory:
        quantity = inventory[name]["quantity"]
        reorder = inventory[name]["reorder"]

        # Low if we have no more than the reorder level
        if quantity <= reorder:
            count = count + 1
            if quantity == 0:
                print("OUT OF STOCK: " + name)
            else:
                print("LOW: " + name + " (" + str(quantity) + " left, reorder at " + str(reorder) + ")")

    if count == 0:
        print("All items are stocked above their reorder levels. You're good!")
    else:
        print(str(count) + " item(s) need to be reordered.")