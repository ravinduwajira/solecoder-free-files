# Chapter 17, step 7

with open("tips.txt", "w") as file:
    file.write("5")
    file.write("10")

with open("tips.txt") as file:
    print(file.read())
