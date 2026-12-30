# Chapter 27: One per customer, please

tokens, last = 3, 0          # a full bucket holds 3

def allow(now):
    global tokens, last
    tokens = min(3, tokens + (now - last))
    last = now
    if tokens >= 1:
        tokens -= 1
        return "ok"
    return "429 slow down"

for second in [0, 0, 0, 0, 1, 1, 5]:
    print(second, allow(second))
