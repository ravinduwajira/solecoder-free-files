def trips(asks, places, smart):
    here, count = [], 0
    for page in asks:
        if page in here:
            if smart:
                here.remove(page)
                here.append(page)
        else:
            count += 1
            if len(here) == places:
                here.pop(0)
            here.append(page)
    return count

asks = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]
print("FIFO:", trips(asks, 3, False))
print("LRU: ", trips(asks, 3, True))