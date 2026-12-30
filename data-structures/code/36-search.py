names = ["Ada", "Ben", "Eli", "Leo", "Mia", "Sam", "Zoe"]

def search(names, name):
    low, high = 0, len(names) - 1
    while low <= high:
        mid = (low + high) // 2
        print("look at", names[mid])
        if names[mid] == name:
            return mid
        if names[mid] < name:
            low = mid + 1
        else:
            high = mid - 1
    return -1

print(search(names, "Sam"))
