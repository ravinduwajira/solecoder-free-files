prices = [2, 3, 4, 6, 9, 11]
left, right = 0, len(prices) - 1

while left < right:
    total = prices[left] + prices[right]
    print(prices[left], "+", prices[right], "=", total)
    if total == 10:
        break
    if total > 10:
        right -= 1
    else:
        left += 1
