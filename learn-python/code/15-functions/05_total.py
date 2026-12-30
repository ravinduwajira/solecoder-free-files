# Chapter 15, step 5

def with_tax(price):
    return price * 1.08

total = with_tax(10)
print(f"${total:.2f}")
print(f"${with_tax(5) + with_tax(20):.2f}")
