undo = []
undo.append("add milk")
undo.append("add sugar")
undo.append("add salt")

print("oops:", undo.pop())
print("top now:", undo[-1])
print("left:", undo)
