def risk_aware_schedule(G, accs):
    schedule = {}
    for n in G.nodes:
        best, best_score = None, 1e18
        c = G.nodes[n]["compute_cost"]
        d = G.out_degree(n)
        for a, p in accs.items():
            score = c/p["speed"] + d*0.5 + p["fail_risk"]*10
            if score < best_score:
                best_score = score
                best = a
        schedule[n] = best
    return schedule
