# Chapter 6, step 1

bill = float(input("Bill: $"))
tip = float(input("Tip %: "))
people = int(input("People: "))

tip_amount = bill * tip / 100
total = bill + tip_amount
each = total / people

print(f"Tip:   ${tip_amount:.2f}")
print(f"Total: ${total:.2f}")
print(f"Each:  ${each:.2f}")
