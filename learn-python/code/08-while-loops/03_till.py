# Chapter 8, step 3

total = 0

while True:
    price = input("Price, or done: ")
    if price == "done":
        break
    total += float(price)

print(f"Total: ${total:.2f}")
