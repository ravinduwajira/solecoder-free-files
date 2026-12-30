station = {
    "stand": ["stairs", "lift"],
    "stairs": ["stand", "track 2", "track 4"],
    "lift": ["stand", "track 4"],
    "track 2": ["stairs"],
    "track 4": ["stairs", "lift", "track 9"],
    "track 9": ["track 4"],
}

print("from the stairs:", station["stairs"])
print("degree:", len(station["stairs"]))
