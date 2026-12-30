class Node:
    def __init__(self, key):
        self.key, self.left, self.right = key, None, None

def insert(node, key):
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = insert(node.left, key)
    else:
        node.right = insert(node.right, key)
    return node

def in_order(node):
    if node:
        in_order(node.left)
        print(node.key, end=" ")
        in_order(node.right)

root = None
for key in [50, 30, 70, 42, 20, 60]:
    root = insert(root, key)
in_order(root)
