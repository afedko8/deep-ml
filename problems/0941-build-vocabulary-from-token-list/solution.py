def build_vocab(tokens):
    tokens = sorted(set(tokens))
    alb = dict()
    for i in range(len(tokens)):
        alb[tokens[i]] = i
    return alb
pass
