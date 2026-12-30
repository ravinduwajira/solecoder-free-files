# Chapter 17, step 3

with open("orders.txt", "w") as file:
    file.write("Olivia, tea\n")

with open("orders.txt") as file:
    print(file.read())
