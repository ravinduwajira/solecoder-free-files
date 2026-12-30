# Chapter 13, step 4

menu = {
    "Latte": 4.50,
    "Mocha": 5.25,
    "Tea": 3.00,
}

drink = input("What would you like? ")
if drink in menu:
    print(f"That's ${menu[drink]:.2f}")
else:
    print("Sorry, we don't sell that.")
