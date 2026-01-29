def pluralize(w):
    rules = [
        (('s','x','z','ch','sh'), w + 'es'),
        (('ay','ey','iy','oy','uy'), w + 's'),
        (('y',), w[:-1] + 'ies'),
        (('',), w + 's')
    ]
    for sfx, result in rules:
        if w.endswith(sfx): return result

# Testing
for w in ["fox", "city", "day", "cat"]:
    print(f"{w} -> {pluralize(w)}")
