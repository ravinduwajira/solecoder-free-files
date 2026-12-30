# Chapter 15: Guess the next word

text = """
the cat sat on the mat
the cat ate the fish
the dog sat on the cat
"""
words = text.split()

after = {}
for now, nxt in zip(words, words[1:]):
    after.setdefault(now, []).append(nxt)

print("after the:", after["the"])
print("after sat:", after["sat"])
