# Chapter 17, step 5

with open("visits.txt") as file:
    visits = int(file.read())

visits += 1
print(f"You are visitor number {visits}!")

with open("visits.txt", "w") as file:
    file.write(str(visits))
