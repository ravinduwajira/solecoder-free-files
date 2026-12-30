orders = "tea latte mocha tea latte tea".split()

count = {}
for drink in orders:
    count[drink] = count.get(drink, 0) + 1

print(count)
print(max(count, key=count.get))
