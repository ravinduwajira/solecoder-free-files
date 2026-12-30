# Chapter 16, step 6

votes = ["tea", "Tea", "latte", "tea "]
count = 0

for vote in votes:
    print(repr(vote), vote == "tea")
    if vote == "tea":
        count += 1

print(count, "votes for tea")
