# Exercise 12: one good answer. Yours can look different and still be right.

menu = {"latte": 4.50, "mocha": 5.25, "tea": 3.00}
best = ""
best_price = 0
for drink, price in menu.items():
    if price > best_price:
        best = drink
        best_price = price
print(f"The most expensive drink is {best}, at ${best_price:.2f}")
