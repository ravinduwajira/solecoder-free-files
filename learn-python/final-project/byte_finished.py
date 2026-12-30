# Byte's order system: finished version

MENU = {
    "latte": 4.50,
    "mocha": 5.25,
    "tea": 3.00,
    "cookie": 2.50,
}

def show_menu():
    print("--- BYTE'S CAFE ---")
    for item, price in MENU.items():
        print(f"{item:<8} ${price:.2f}")

def ask_quantity():
    while True:
        try:
            number = int(input("How many? "))
        except ValueError:
            print("Please type a number.")
            continue
        if number > 0:
            return number
        print("At least one, please.")

def take_order():
    order = {}
    while True:
        text = input("Item, or done: ")
        item = text.strip().lower()
        if item == "done":
            return order
        if item not in MENU:
            print("Sorry, we don't sell that.")
            continue
        count = ask_quantity()
        order[item] = order.get(item, 0) + count

def print_receipt(name, order):
    total = 0
    print(f"--- {name}'s receipt ---")
    for item, count in order.items():
        cost = MENU[item] * count
        total += cost
        print(f"{count} x {item:<8} ${cost:.2f}")
    print(f"Total: ${total:.2f}")

show_menu()
name = input("What's your name? ")
order = take_order()
if order:
    print_receipt(name, order)
else:
    print("Maybe next time!")
