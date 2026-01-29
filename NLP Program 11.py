def earley(toks, gram, start):
    chart = [[('$', [start], 0, 0)] for _ in range(len(toks) + 1)]
    for i, states in enumerate(chart):
        for name, prod, dot, org in states:
            if dot == len(prod): # Complete
                for n2, p2, d2, o2 in chart[org]:
                    if d2 < len(p2) and p2[d2] == name:
                        if (st := (n2, p2, d2 + 1, o2)) not in states: states.append(st)
            elif prod[dot] in gram: # Predict
                for p in gram[prod[dot]]:
                    if (st := (prod[dot], p, 0, i)) not in states: states.append(st)
            elif i < len(toks) and prod[dot] == toks[i]: # Scan
                chart[i+1].append((name, prod, dot + 1, org))
    return ('$', [start], 1, 0) in chart[-1]

# Example
g = {'E': [['E', '+', 'T'], ['T']], 'T': [['n']]}
print(earley(['n', '+', 'n'], g, 'E'))
