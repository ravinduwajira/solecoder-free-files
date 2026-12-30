# Chapter 13, step 6

menu = {
    "Latte": 4.50,
    "Mocha": 5.25,
    "Tea": 3.00,
}
orders = ["Latte", "Tea", "Latte"]

total = 0
for drink in orders:
    total += menu[drink]
print(f"Total: ${total:.2f}")
