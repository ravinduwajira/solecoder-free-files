trie = {}
for word in ["cap", "cappuccino", "cake", "tea"]:
    node = trie
    for letter in word:
        node = node.setdefault(letter, {})
    node["end"] = True

def words(node, so_far):
    if "end" in node:
        print(so_far)
    for letter in node:
        if letter != "end":
            words(node[letter], so_far + letter)

words(trie["c"]["a"], "ca")
