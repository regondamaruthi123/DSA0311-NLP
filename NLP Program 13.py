def pcfg_parse(tokens, grammar):
    n = len(tokens)
    # table[span][start][symbol] = (probability, backpointer)
    table = [[{} for _ in range(n + 1)] for _ in range(n + 1)]

    # 1. Terminal Rules (Scanning)
    for i, word in enumerate(tokens):
        for lhs, rhs_list in grammar.items():
            for rhs, prob in rhs_list:
                if rhs == [word]:
                    table[1][i][lhs] = (prob, word)

    # 2. Non-Terminal Rules (Combining)
    for span in range(2, n + 1):
        for start in range(n - span + 1):
            for split in range(1, span):
                for lhs, rhs_list in grammar.items():
                    for rhs, prob in rhs_list:
                        if len(rhs) == 2:
                            B, C = rhs
                            if B in table[split][start] and C in table[span-split][start+split]:
                                p1, _ = table[split][start][B]
                                p2, _ = table[span-split][start+split][C]
                                new_prob = prob * p1 * p2
                                if new_prob > table[span][start].get(lhs, (0,0))[0]:
                                    table[span][start][lhs] = (new_prob, (split, start, B, C))

    def build_tree(span, start, sym):
        prob, data = table[span][start][sym]
        if isinstance(data, str): return f"({sym} {data})"
        split, st, B, C = data
        return f"({sym} {build_tree(split, st, B)} {build_tree(span-split, st+split, C)})"

    if 'S' in table[n][0]:
        return build_tree(n, 0, 'S'), table[n][0]['S'][0]
    return None, 0

# Grammar: LHS -> [[RHS], Probability]
gram = {
    'S': [[['NP', 'VP'], 1.0]],
    'NP': [[['Det', 'N'], 0.8], [['N'], 0.2]],
    'VP': [[['V', 'NP'], 1.0]],
    'Det': [[['the'], 1.0]],
    'N': [[['cat'], 0.5], [['fish'], 0.5]],
    'V': [[['eats'], 1.0]]
}

tree, prob = pcfg_parse(["the", "cat", "eats", "fish"], gram)
print(f"Tree: {tree}\nProbability: {prob}")
