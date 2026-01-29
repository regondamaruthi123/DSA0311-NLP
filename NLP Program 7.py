lexicon = {"the": "DT", "quick": "JJ", "brown": "JJ", "fox": "NN", "jumps": "VBZ", "over": "IN", "lazy": "JJ", "dog": "NN"}
text = "the quick brown fox jumps over the lazy dog"

# One-line tagging logic
tagged = [(w, lexicon.get(w.lower(), "NN")) for w in text.split()]

print(tagged)
