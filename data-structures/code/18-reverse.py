class Node:
    def __init__(self, name, next=None):
        self.name, self.next = name, next

def reverse(head):
    before = None
    while head:
        after = head.next
        head.next = before
        before, head = head, after
    return before

at = reverse(Node("Mia", Node("Sam", Node("Ben"))))
while at:
    print(at.name)
    at = at.next
