rules = [('ing','VBG'), ('ed','VBD'), ('ly','RB')]
text = "the cat is jumping quickly"

# One-liner using next() to find the first matching rule or default to 'NN'
res = [(w, next((t for s, t in rules if w.endswith(s)), 'NN')) for w in text.split()]

print(res)
