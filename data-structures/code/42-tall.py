tree = (50, (30, None, (42, None, None)), (70, None, None))

def height(t):
    if t is None:
        return 0
    return 1 + max(height(t[1]), height(t[2]))

def is_search(t, low=float("-inf"), high=float("inf")):
    if t is None:
        return True
    return (low < t[0] < high
            and is_search(t[1], low, t[0])
            and is_search(t[2], t[0], high))

print(height(tree), is_search(tree))
