def insertion_sort(cards):
    for i in range(1, len(cards)):
        card = cards[i]
        k = i
        while k > 0 and cards[k - 1] > card:
            cards[k] = cards[k - 1]
            k -= 1
        cards[k] = card
        print(cards)

insertion_sort([7, 3, 9, 1])
