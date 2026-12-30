# Chapter 13, step 7

votes = ["tea", "latte", "tea", "tea"]
count = {}

for drink in votes:
    if drink in count:
        count[drink] += 1
    else:
        count[drink] = 1

print(count)
