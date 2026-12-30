table = [None] * 7

for number in [15, 10, 22, 8]:
    place = number % 7
    while table[place] is not None:
        place = (place + 1) % 7
    table[place] = number

print(table)
