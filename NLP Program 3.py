text = "patients scheduling appointments waiting doctors"
words = text.split()

result = []
for w in words:
    if w.endswith("ing"):
        result.append(w[:-3])
    elif w.endswith("s"):
        result.append(w[:-1])
    else:
        result.append(w)

print(result)
