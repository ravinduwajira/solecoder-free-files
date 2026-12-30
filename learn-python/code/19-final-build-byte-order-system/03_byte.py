# Chapter 19, step 3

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

print(take_order())
