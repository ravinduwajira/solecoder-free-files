import heapq

ways = {"stand": {"stairs": 15, "lift": 40},
        "stairs": {"track 2": 20, "track 4": 60},
        "lift": {"track 4": 5}, "track 2": {},
        "track 4": {"track 9": 30}, "track 9": {}}

def seconds(start):
    best = {start: 0}
    line = [(0, start)]
    while line:
        time, place = heapq.heappop(line)
        if time > best[place]:
            continue
        for to, cost in ways[place].items():
            if time + cost < best.get(to, float("inf")):
                best[to] = time + cost
                heapq.heappush(line, (time + cost, to))
    return best

print(seconds("stand"))
