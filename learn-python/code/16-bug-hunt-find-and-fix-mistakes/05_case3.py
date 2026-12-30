# Chapter 16, step 5

votes = ["tea", "Tea", "latte", "tea "]
count = 0

for vote in votes:
    if vote == "tea":
        count += 1

print(count, "votes for tea")
