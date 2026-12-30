# Exercise 3: one good answer. Yours can look different and still be right.

a = 10
b = a
a = a + 5
b += 1
print(a, b)  # 15 11
# b was tied to 10. When a moved to 15, b stayed at 10. Then b went up by 1.
