# Chapter 10: How AI sees pictures

row = [0, 0, 0, 9, 9, 9, 0, 0]

for i in range(len(row) - 1):
    change = row[i + 1] - row[i]
    print(i, change)
