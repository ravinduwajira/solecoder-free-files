# Exercise 7: one good answer. Yours can look different and still be right.

price = float(input("Price: $"))
percent = float(input("Discount %: "))
new_price = price - price * percent / 100
print(f"New price: ${new_price:.2f}")
