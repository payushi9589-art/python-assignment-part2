#####   Part 2

# Restaurant Menu Order System - menu ,cart, inventory, sales log

import copy

menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],  "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],       "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"], "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],      "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],    "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}

# menu exploration

categories = set(item["category"] for item in menu.values())
for cat in categories:
    for dish, details in menu.items():
        if details["category"] == cat:
            status = "[Available]" if details["available"] else "[Unavailable]"
            print(f"{dish:15} ₹{details['price']:.2f}   {status}")

print("\n Menu ")
print("Total items:", len(menu))
print("Available items:", sum(1 for d in menu.values() if d["available"]))
most_expensive = max(menu.items(), key=lambda x: x[1]["price"])
print("Most expensive:", most_expensive[0], f"₹{most_expensive[1]['price']:.2f}")
print("Item's under 150Rs:")
for dish, details in menu.items():
    if details["price"] < 150:
        print(f" - {dish}: ₹{details['price']:.2f}")

#cart operation
cart = []

def add_to_cart(item, qty):
    if item not in menu:
        print(f" Oops !  {item} not found in menu.")
        return
    if not menu[item]["available"]:
        print(f" Sorry {item} is currently unavailable.")
        return
   for entry in cart:
        if entry["item"] == item:
            entry["quantity"] += qty
            print(f" Updated! You now have {entry['quantity']} x '{item}' in your cart.")
            return
    cart.append({"item": item, "quantity": qty, "price": menu[item]["price"]})
    print(f"Success: Added {item} x{qty} to your cart.")

def remove_from_cart(item):
    for entry in cart:
        if entry["item"] == item:
            cart.remove(entry)
            print(f":white_check_mark: Removed {item}")
            return
    print(f" Removed {item} not in cart. It has been taken out of the cart")

#print cart status
def print_cart():
    print("\n--- Cart Status Currently ---")
    for entry in cart:
        print(entry)

#Sequence
add_to_cart("Paneer Tikka", 2); print_cart()
add_to_cart("Gulab Jamun", 1); print_cart()
add_to_cart("Paneer Tikka", 1); print_cart()
add_to_cart("Mystery Burger", 1); print_cart()
add_to_cart("Chicken Wings", 1); print_cart()
remove_from_cart("Gulab Jamun"); print_cart()

#order summay

subtotal = 0
for entry in cart:
    total_price = entry["quantity"] * entry["price"]
    subtotal += total_price
    print(f"{entry['item']:15} x{entry['quantity']}    ₹{total_price:.2f}")
print("------------------------------------")
gst = subtotal * 0.05
grand_total = subtotal + gst
print(f"Subtotal:                ₹{subtotal:.2f}")
print(f"GST (5%):                ₹{gst:.2f}")
print(f"Total Payable:           ₹{grand_total:.2f}")
print("====================================")




#tracker for inventory
inventory_backup = copy.deepcopy(inventory)

#deep copy behvaior
inventory["Paneer Tikka"]["stock"] = 99
print("Modified Inventory stock:", inventory["Paneer Tikka"]["stock"])
print("Backup Inventory stock:  ", inventory_backup["Paneer Tikka"]["stock"])

inventory = copy.deepcopy(inventory_backup)



#cart item on deduction
for entry in cart:
    item, qty = entry["item"], entry["quantity"]
    if inventory[item]["stock"] >= qty:
        inventory[item]["stock"] -= qty
    else:
        print(f" Warning: Only {inventory[item]['stock']} {item} available currently, filling partially.")
        inventory[item]["stock"] = 0

#reorder

for item, details in inventory.items():
    if details["stock"] <= details["reorder_level"]:
        print(f" Reorder Alert: {item} — Only {details['stock']} unit(s) left (reorder level: {details['reorder_level']})")

print("\nFinal Inventory:", inventory)
print("Backup Inventory:", inventory_backup)




# sales log

daily_revenue = {}
for date, orders in sales_log.items():
    total = sum(order["total"] for order in orders)
