def insert(shelf, i, name):
    moves = 0
    shelf.append(None)
    for k in range(len(shelf) - 1, i, -1):
        shelf[k] = shelf[k - 1]
        moves += 1
    shelf[i] = name
    return moves

shelf = ["Mia", "Ben", "Sam", "Ada"]
print(insert(shelf, 0, "Leo"), shelf)
print(insert(shelf, 5, "Zoe"), shelf)
