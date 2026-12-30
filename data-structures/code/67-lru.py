from collections import OrderedDict

counter = OrderedDict()

def order(name):
    if name in counter:
        counter.move_to_end(name)
    else:
        counter[name] = "cup"
        if len(counter) > 3:
            print("out:", counter.popitem(last=False)[0])

for name in ["Sam", "Mia", "Ben", "Sam", "Ada"]:
    order(name)
print(list(counter))
