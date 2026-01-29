text = "the cat sat on the mat the cat ate the fish"
words = text.split()
model = {}

# Build model: map current word to list of next words
for i in range(len(words)-1):
    model.setdefault(words[i], []).append(words[i+1])

# Generate: start with "the" and pick followers using index modulo
curr, gen = "the", ["the"]
for i in range(5):
    if curr in model:
        curr = model[curr][i % len(model[curr])]
        gen.append(curr)

print(" ".join(gen))
