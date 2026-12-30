def handshakes(people):
    count = 0
    for a in people:
        for b in people:
            if a < b:
                count += 1
    return count

print(handshakes(range(10)))
print(handshakes(range(90)))
