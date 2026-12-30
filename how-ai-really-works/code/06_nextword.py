# Chapter 15: Guess the next word

import random
text = """
the cat sat on the mat
the cat ate the fish
the dog sat on the cat
"""
words = text.split()

after = {}
for now, nxt in zip(words, words[1:]):
    after.setdefault(now, []).append(nxt)

word = "the"
line = [word]
for i in range(9):
    word = random.choice(after.get(word, ["the"]))
    line.append(word)
print(" ".join(line))
