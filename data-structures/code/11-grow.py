size, used, carried = 1, 0, 0

for cup in range(1000):
    if used == size:
        carried += used
        size *= 2
    used += 1

print("shelf:", size)
print("carried:", carried)
print("per cup:", carried / 1000)
