orders = [("Mia", 810), ("Ada", 755),
          ("Ben", 810), ("Sam", 755)]

print(sorted(orders, key=lambda order: order[1]))
print(sorted("tea latte mocha".split(), key=len))
