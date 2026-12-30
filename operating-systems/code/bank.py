free = 2
has = {"Marco": 4, "Lily": 2, "Sam": 2}
most = {"Marco": 8, "Lily": 5, "Sam": 3}

waiting = list(has)
while waiting:
    ok = [c for c in waiting if most[c] - has[c] <= free]
    if not ok:
        print("not safe!")
        break
    cook = ok[0]
    free += has[cook]
    waiting.remove(cook)
    print(cook, "is done, free pans:", free)