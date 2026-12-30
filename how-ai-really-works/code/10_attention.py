# Chapter 20: Try it: attention with real numbers

import math
question = [2, 1]
badges = {
    "the": [0, 0],
    "trophy": [2, 0],
    "suitcase": [0, 2],
    "big": [0, 1],
}

scores = {}
for word, badge in badges.items():
    match = question[0] * badge[0]
    match += question[1] * badge[1]
    scores[word] = match

total = sum(math.exp(s) for s in scores.values())
for word, s in scores.items():
    share = 100 * math.exp(s) / total
    print(f"{word:<10}{share:.0f}%")
