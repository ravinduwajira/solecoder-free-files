inbox, outbox = [], []

def join(name):
    inbox.append(name)

def serve():
    if not outbox:
        while inbox:
            outbox.append(inbox.pop())
    return outbox.pop()

join("Mia")
join("Ben")
print(serve())
join("Sam")
print(serve(), serve())
