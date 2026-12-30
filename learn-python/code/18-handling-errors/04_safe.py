# Chapter 18, step 4

try:
    people = int(input("People: "))
    print(60 / people)
except ValueError:
    print("Please type a number.")
except ZeroDivisionError:
    print("There's nobody to pay!")
