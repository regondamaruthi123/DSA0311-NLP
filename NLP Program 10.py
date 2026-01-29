res = [[w, "NN"] for w in "to jump high".split()]

# Transformation: if previous word is 'to', change NN to VB
for i in range(1, len(res)):
    if res[i-1][0] == "to": res[i][1] = "VB"

print(res)
