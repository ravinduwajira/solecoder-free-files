seats = [
    [1, 0, 1, 1],
    [0, 0, 1, 0],
    [1, 1, 1, 0],
]

print("row 0, seat 3:", seats[0][3])
print("taken:", sum(sum(row) for row in seats))

turned = [list(col) for col in zip(*seats)]
for row in turned:
    print(row)
