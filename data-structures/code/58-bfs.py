from collections import deque

station = {"stand": ["stairs", "lift"],
  "stairs": ["stand", "track 2", "track 4"],
  "lift": ["stand", "track 4"], "track 2": ["stairs"],
  "track 4": ["stairs", "lift", "track 9"],
  "track 9": ["track 4"]}

def shortest(start, goal):
    line = deque([[start]])
    seen = {start}
    while line:
        path = line.popleft()
        if path[-1] == goal:
            return path
        for place in station[path[-1]]:
            if place not in seen:
                seen.add(place)
                line.append(path + [place])

print(shortest("stand", "track 9"))
