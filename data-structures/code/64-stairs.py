calls = 0

def coins(amount, notes):
    global calls
    if amount == 0:
        return 0
    if amount in notes:
        return notes[amount]
    calls += 1
    tries = [coins(amount - c, notes)
             for c in (1, 3, 4) if c <= amount]
    notes[amount] = min(tries) + 1
    return notes[amount]

print("6 cents:", coins(6, {}), "coins")
calls = 0
print("90 cents:", coins(90, {}), "coins,", calls, "calls")
