# Exercise 8: one good answer. Yours can look different and still be right.

age = int(input("Age: "))
if age < 5:
    price = 0
elif age < 18:
    price = 8
elif age >= 65:
    price = 10
else:
    price = 14
print(f"Your ticket is ${price}")
