from collections import deque

line = deque(["Mia", "Ben"])
line.append("Sam")

print("serve", line.popleft())
print("serve", line.popleft())

line.appendleft("the boss")
print(line)
