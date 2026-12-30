def palindrome(word):
    left, right = 0, len(word) - 1
    while left < right:
        if word[left] != word[right]:
            return False
        left, right = left + 1, right - 1
    return True

def anagram(a, b):
    return sorted(a) == sorted(b)

print(palindrome("racecar"), palindrome("latte"))
print(anagram("stressed", "desserts"))
