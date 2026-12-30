from collections import deque

line = deque([("roast", 10), ("soup", 4), ("toast", 1)])
clock = 0

while line:
    dish, left = line.popleft()
    turn = min(2, left)
    clock += turn
    if left > turn:
        line.append((dish, left - turn))
    else:
        print(dish, "is done at minute", clock)