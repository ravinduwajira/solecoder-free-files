# Chapter 10, step 2

import random

secret = random.randint(1, 20)
guess = int(input("Your guess: "))

if guess == secret:
    print("You got it!")
elif guess < secret:
    print("Higher!")
else:
    print("Lower!")
