def quick_sort(a):
    if len(a) <= 1:
        return a
    pivot = a[len(a) // 2]
    small = [x for x in a if x < pivot]
    same = [x for x in a if x == pivot]
    big = [x for x in a if x > pivot]
    return quick_sort(small) + same + quick_sort(big)

print(quick_sort([38, 27, 43, 3, 9, 82, 10]))
