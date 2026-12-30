def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])

    out = []
    while left and right:
        smaller = left if left[0] <= right[0] else right
        out.append(smaller.pop(0))
    return out + left + right

print(merge_sort([38, 27, 43, 3, 9, 82, 10]))
