class Node:
    def __init__(self, name, next=None):
        self.name = name
        self.next = next

head = Node("Mia", Node("Ben", Node("Ada")))

head.next = Node("Sam", head.next)

at = head
while at:
    print(at.name)
    at = at.next
