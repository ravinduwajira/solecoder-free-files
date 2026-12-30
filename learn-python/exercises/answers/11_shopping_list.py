# Exercise 11: one good answer. Yours can look different and still be right.

items = ["milk", "eggs", "apples"]
items.append("bread")
items.remove("milk")
items.sort()
number = 1
for item in items:
    print(f"{number}. {item}")
    number += 1
