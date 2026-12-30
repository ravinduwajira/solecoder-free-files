monday = {"Sam", "Mia", "Ben"}
tuesday = {"Ben", "Ada", "Mia"}

print(sorted(monday & tuesday))
print(sorted(monday | tuesday))
print(sorted(monday - tuesday))
print("Sam" in tuesday)
