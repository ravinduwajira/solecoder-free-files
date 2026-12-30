def find(cups, name):
    steps = 0
    for cup in cups:
        steps += 1
        if cup == name:
            break
    return steps

for n in (90, 900, 9000):
    cups = ["?"] * (n - 1) + ["Sam"]
    print(n, "cups:", find(cups, "Sam"), "steps")
