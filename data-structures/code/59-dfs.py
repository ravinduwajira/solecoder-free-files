maze = {"door": ["hall", "shop"], "hall": ["roof"],
        "roof": [], "shop": ["cellar"], "cellar": []}
seen = set()

def explore(place, depth=0):
    seen.add(place)
    print("  " * depth + place)
    for next_place in maze[place]:
        if next_place not in seen:
            explore(next_place, depth + 1)

explore("door")
