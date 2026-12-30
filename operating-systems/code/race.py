board = 10

marco = board        # Marco reads 10
lily = board         # Lily reads 10, too

marco = marco + 1    # both of them add one
lily = lily + 1

board = marco        # Marco writes 11
board = lily         # Lily writes 11, too

print(board)