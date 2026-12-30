def place(line, name):
    if line[0] == name:
        return 1
    return 1 + place(line[1:], name)

line = ["Mia", "Ben", "Ada", "Sam"]
print(place(line, "Sam"))
