# Exercise 13: one good answer. Yours can look different and still be right.

word = "coffee"
count = {}
for letter in word:
    count[letter] = count.get(letter, 0) + 1
print(count)  # {'c': 1, 'o': 1, 'f': 2, 'e': 2}
