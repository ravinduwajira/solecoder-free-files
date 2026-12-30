def shelf_of(name, shelves=8):
    total = 0
    for letter in name:
        total = total * 31 + ord(letter)
    return total % shelves

for name in ["Sam", "Mia", "Ben", "Ada", "Sam"]:
    print(name, "->", shelf_of(name))
