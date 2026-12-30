# Byte's order system: starter version
# Fill in each function. Run the file after every step.

MENU = {
    "latte": 4.50,
    "mocha": 5.25,
    "tea": 3.00,
    "cookie": 2.50,
}


def show_menu():
    # Step 1: print each item and its price
    pass


def ask_quantity():
    # Step 2: keep asking "How many? " until you get a whole number above 0,
    # then return it
    return 1


def take_order():
    # Step 3: keep asking for items until the customer types done.
    # Return a dictionary such as {"latte": 2, "cookie": 3}
    return {}


def print_receipt(name, order):
    # Step 4: print each line of the order, then the total
    pass


show_menu()
name = input("What's your name? ")
order = take_order()
if order:
    print_receipt(name, order)
else:
    print("Maybe next time!")
