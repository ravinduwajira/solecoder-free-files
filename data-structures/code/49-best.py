import heapq

visits = [12, 45, 3, 88, 67, 23, 91, 54]
best = []

for v in visits:
    heapq.heappush(best, v)
    if len(best) > 3:
        heapq.heappop(best)

print(sorted(best, reverse=True))
