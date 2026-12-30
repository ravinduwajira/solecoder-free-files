# Chapter 16, step 7

votes = ["tea", "Tea", "latte", "tea "]
count = 0

for vote in votes:
    if vote.strip().lower() == "tea":
        count += 1

print(count, "votes for tea")
