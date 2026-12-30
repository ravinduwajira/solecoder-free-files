people = [3, 8, 2, 9, 14, 20, 31, 12, 4]
size = 3

total = sum(people[:size])
best, start = total, 0
for i in range(size, len(people)):
    total += people[i] - people[i - size]
    if total > best:
        best, start = total, i - size + 1

print("best:", best, "from minute", start)
