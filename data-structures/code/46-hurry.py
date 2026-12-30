import heapq

line = []
heapq.heappush(line, (20, "Ada"))
heapq.heappush(line, (2, "Sam"))
heapq.heappush(line, (9, "Mia"))
heapq.heappush(line, (4, "Ben"))

while line:
    minutes, name = heapq.heappop(line)
    print(minutes, "min:", name)
