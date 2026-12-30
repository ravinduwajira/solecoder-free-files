# Chapter 6: Watch Byte learn, for real

people = [10, 20, 30]
cups = [21, 39, 62]
dial = 0.5

for step in range(6):
    slope = 0
    for p, c in zip(people, cups):
        miss = dial * p - c
        slope += miss * p
    dial = dial - 0.0005 * slope
    print("step", step + 1, "dial", round(dial, 2))
