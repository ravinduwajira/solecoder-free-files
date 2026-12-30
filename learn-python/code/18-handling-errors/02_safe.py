# Chapter 18, step 2

while True:
    try:
        cups = int(input("How many cups? "))
        break
    except ValueError:
        print("Please type a number.")

print(f"{cups} cups coming up!")
