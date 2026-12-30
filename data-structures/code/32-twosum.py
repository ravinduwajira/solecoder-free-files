def two_sum(prices, goal):
    seen = {}
    for i, price in enumerate(prices):
        need = goal - price
        if need in seen:
            return seen[need], i
        seen[price] = i

print(two_sum([9, 4, 7, 3, 6], 10))
