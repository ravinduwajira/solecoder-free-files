# Chapter 17, step 4

with open("orders.txt", "a") as file:
    file.write("Noah, cookie\n")

with open("orders.txt") as file:
    print(file.read())
