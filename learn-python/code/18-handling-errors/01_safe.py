# Chapter 18, step 1

try:
    cups = int(input("How many cups? "))
    print(f"{cups} cups coming up!")
except ValueError:
    print("Please type a number.")
