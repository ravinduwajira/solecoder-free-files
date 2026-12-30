# Chapter 13, step 5

menu = {
    "Latte": 4.50,
    "Mocha": 5.25,
    "Tea": 3.00,
}

for drink, price in menu.items():
    print(f"{drink:<8} ${price:.2f}")
