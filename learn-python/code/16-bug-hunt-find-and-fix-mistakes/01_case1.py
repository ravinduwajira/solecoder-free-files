# Chapter 16, step 1  (broken on purpose: read the error, then fix it)

def add_up(prices):
    total = 0
    for price in prices:
        total += price
    return total

print(add_up([4.50, "3.00", 2.50]))
