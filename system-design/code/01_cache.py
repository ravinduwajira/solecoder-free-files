# Chapter 11: The cache: keep the popular things close

cache = {}

def slow_database(item):
    print("  asking the database...")
    return f"{item}: $4.50"

def get(item):
    if item in cache:
        return "HIT   " + cache[item]
    answer = slow_database(item)
    cache[item] = answer
    return "MISS  " + answer

print(get("latte"))
print(get("latte"))
print(get("mocha"))
print(get("latte"))
