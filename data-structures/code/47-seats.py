heap = [2, 4, 9, 20, 7, 12]

for i, minutes in enumerate(heap):
    left, right = 2 * i + 1, 2 * i + 2
    kids = heap[left:right + 1]
    print("seat", i, "has", minutes, "kids", kids)
