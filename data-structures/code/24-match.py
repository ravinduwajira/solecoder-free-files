def okay(text):
    pair = {")": "(", "]": "[", "}": "{"}
    pile = []
    for c in text:
        if c in "([{":
            pile.append(c)
        elif c in pair:
            if not pile or pile.pop() != pair[c]:
                return False
    return not pile

print(okay("latte(milk[2])"))
print(okay("latte(milk[2)]"))
print(okay("latte("))
