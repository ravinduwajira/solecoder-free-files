# Chapter 19, step 1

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

show_menu()
