def rows(cups, chosen):
    if len(chosen) == len(cups):
        print(chosen)
        return
    for cup in cups:
        if cup not in chosen:
            chosen.append(cup)
            rows(cups, chosen)
            chosen.pop()

rows(["tea", "latte", "mocha"], [])
