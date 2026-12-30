from threading import Thread, Lock

board = 0
key = Lock()

def wash(plates):
    global board
    for _ in range(plates):
        with key:
            board += 1

crew = [Thread(target=wash, args=(50_000,))
        for _ in range(2)]
for cook in crew: cook.start()
for cook in crew: cook.join()
print(board)