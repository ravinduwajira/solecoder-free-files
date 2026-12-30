tree = (50, (30, (20,), (42,)), (70, (60,)))

def walk(t, how):
    if not t:
        return []
    left = walk(t[1], how) if len(t) > 1 else []
    right = walk(t[2], how) if len(t) > 2 else []
    if how == "pre":
        return [t[0]] + left + right
    if how == "in":
        return left + [t[0]] + right
    return left + right + [t[0]]

for how in ("pre", "in", "post"):
    print(how, walk(tree, how))
