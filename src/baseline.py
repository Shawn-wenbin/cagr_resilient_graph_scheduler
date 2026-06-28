import random

def baseline_schedule(G, accs):
    return {n: random.choice(list(accs.keys())) for n in G.nodes}
