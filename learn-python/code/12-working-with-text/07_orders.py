# Chapter 12, step 7

full = input("Full name: ")

first, last = full.strip().lower().split()
print(f"{first[0]}.{last}")
