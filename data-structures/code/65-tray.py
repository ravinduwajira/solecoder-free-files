items = [("cake", 4, 10), ("pie", 3, 7), ("sandwich", 2, 5)]
best = [0] * 6

for name, weight, money in items:
    for room in range(5, weight - 1, -1):
        with_it = best[room - weight] + money
        best[room] = max(best[room], with_it)
    print(best, name)
