# Chapter 17: The clever circle

import hashlib
def spot(name):
    h = hashlib.md5(str(name).encode())
    return int(h.hexdigest(), 16) % 100000

def ring(machines):
    return [(spot(f"{m}-{i}"), m)
            for m in machines for i in range(100)]

def home(c, dots):
    me = spot(c)
    ahead = [d for d in dots if d[0] >= me]
    return min(ahead or dots)[1]

people = range(2000)
simple = sum(spot(c) % 4 != spot(c) % 5
             for c in people)
a, b = ring("ABCD"), ring("ABCDE")
circle = sum(home(c, a) != home(c, b)
             for c in people)
print(f"simple way: {100 * simple / 2000:.0f}% move")
print(f"the circle: {100 * circle / 2000:.0f}% move")
