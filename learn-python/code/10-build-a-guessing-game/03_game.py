# Chapter 10, step 3

import random

secret = random.randint(1, 20)
tries = 0

while True:
    guess = int(input("Your guess: "))
    tries += 1
    if guess == secret:
        break
    if guess < secret:
        print("Higher!")
    else:
        print("Lower!")

print(f"You got it in {tries} tries!")
