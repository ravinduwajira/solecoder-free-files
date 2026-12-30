import heapq

heap = []
for n in [5, 3, 8, 1]:
    heapq.heappush(heap, n)
    print(n, "in:", heap)

print("out:", heapq.heappop(heap), heap)
