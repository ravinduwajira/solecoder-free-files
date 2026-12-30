# Chapter 25: Choosing the next word

import math

scores = {"coffee": 3.0, "tea": 2.0, "soup": 0.5}

def chances(scores, heat):
    raw = {w: math.exp(s / heat)
           for w, s in scores.items()}
    total = sum(raw.values())
    return {w: round(100 * r / total)
            for w, r in raw.items()}

print("cold", chances(scores, 0.3))
print("warm", chances(scores, 1.0))
print("hot ", chances(scores, 3.0))
