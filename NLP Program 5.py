def stem(w):
    for s, r in [('sses','ss'),('ies','i'),('eed','ee'),('ed',''),('ing',''),('y','i')]:
        if w.endswith(s):
            if s=='y' and not any(v in w[:-1] for v in 'aeiou'): continue
            return w[:-len(s)] + r
    return w[:-1] if w.endswith('s') and not w.endswith('ss') else w

# Test
for w in ["caresses", "flies", "agreed", "running", "happily"]:
    print(f"{w} -> {stem(w)}")
