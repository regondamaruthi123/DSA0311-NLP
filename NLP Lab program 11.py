def earley_parse(tokens, grammar, start_symbol):
    # chart[i] is a list of states (rule_name, production, dot_pos, origin)
    chart = [[] for _ in range(len(tokens) + 1)]
    chart[0].append(('GAMMA', [start_symbol], 0, 0))

    for i in range(len(tokens) + 1):
        for state in chart[i]:
            name, prod, dot, origin = state
            
            # 1. Complete: The dot is at the end of the production
            if dot == len(prod):
                for prev_name, prev_prod, prev_dot, prev_origin in chart[origin]:
                    if prev_dot < len(prev_prod) and prev_prod[prev_dot] == name:
                        new_state = (prev_name, prev_prod, prev_dot + 1, prev_origin)
                        if new_state not in chart[i]: chart[i].append(new_state)
            
            # 2. Predict: The dot is before a non-terminal
            elif prod[dot] in grammar:
                for next_prod in grammar[prod[dot]]:
                    new_state = (prod[dot], next_prod, 0, i)
                    if new_state not in chart[i]: chart[i].append(new_state)
            
            # 3. Scan: The dot is before a terminal (matching input)
            elif i < len(tokens) and prod[dot] == tokens[i]:
                new_state = (name, prod, dot + 1, origin)
                if new_state not in chart[i+1]: chart[i+1].append(new_state)

    return any(s == ('GAMMA', [start_symbol], 1, 0) for s in chart[-1])

# --- Example Usage ---
grammar = {
    'E': [['E', '+', 'T'], ['T']],
    'T': [['n']]
}

tokens = ['n', '+', 'n']
print("Valid!" if earley_parse(tokens, grammar, 'E') else "Invalid!")
