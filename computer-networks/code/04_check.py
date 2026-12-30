# Chapter 29: Did anything get damaged?

def checksum(text):
    total = sum(text.encode())
    return total % 256

sent = "Her name is Helen"
label = checksum(sent)
print("on the envelope:", label)
