data = [("the","DT"),("cat","NN"),("sat","VB"),("the","DT"),("mat","NN")]
E, T, p = {}, {}, "S"

# Train
for w, t in data:
    E.setdefault(t, {})[w] = E.get(t, {}).get(w, 0) + 1
    T.setdefault(p, {})[t] = T.get(p, {}).get(t, 0) + 1
    p = t

# Tag
p, res = "S", []
for w in "the cat sat".split():
    # Maximize Transition * Emission
    p = max(T.get(p,{"NN":1}), key=lambda t: T.get(p,{}).get(t,0) * E.get(t,{}).get(w,0))
    res.append((w, p))

print(res)
