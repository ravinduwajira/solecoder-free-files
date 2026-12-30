floor = [[1, 1, 0, 0],
         [0, 1, 0, 1],
         [0, 0, 0, 1],
         [1, 0, 0, 0]]

def mop(r, c):
    if 0 <= r < 4 and 0 <= c < 4 and floor[r][c]:
        floor[r][c] = 0
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            mop(r + dr, c + dc)

puddles = 0
for r in range(4):
    for c in range(4):
        if floor[r][c]:
            puddles += 1
            mop(r, c)

print(puddles)
