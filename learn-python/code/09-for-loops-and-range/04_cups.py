# Chapter 9, step 4

saved = 0

for week in range(1, 53):
    saved += 5 * 4.50
    if week % 13 == 0:
        print(f"Week {week}: ${saved:.2f}")
