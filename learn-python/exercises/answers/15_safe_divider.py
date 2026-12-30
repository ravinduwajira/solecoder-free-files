# Exercise 15: one good answer. Yours can look different and still be right.

try:
    first = float(input("First number: "))
    second = float(input("Second number: "))
    print(first / second)
except ValueError:
    print("Please type numbers only.")
except ZeroDivisionError:
    print("You can't divide by zero.")
