# Chapter 18: Try it: a tiny map of meaning

import math
places = {
    "coffee": (8, 1),
    "tea": (7, 1),
    "juice": (5, 2),
    "kitten": (3, 9),
    "puppy": (2, 9),
}

def closest(word):
    for other in places:
        far = math.dist(places[word], places[other])
        print(f"{other:<8}{far:.1f}")

closest("coffee")
