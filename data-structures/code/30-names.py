cups = {"Sam": "latte", "Mia": "tea"}
cups["Ben"] = "mocha"

print(cups["Sam"])
print(cups.get("Zoe", "no cup"))

for name, drink in cups.items():
    print(name, "has a", drink)
