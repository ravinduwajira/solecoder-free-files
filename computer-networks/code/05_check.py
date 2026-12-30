# Chapter 29: Did anything get damaged?

def checksum(text):
    total = sum(text.encode())
    return total % 256

sent = "Her name is Helen"
label = checksum(sent)

for got in ["Her name is Helen",
            "Her name is Heleg",
            "Her name is Helne"]:
    ok = checksum(got) == label
    print(got, "->", "fine" if ok else "damaged!")
