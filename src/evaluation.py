def evaluate(G, schedule, accs):
    latency = 0.0
    risk = 0.0
    for n in G.nodes:
        a = schedule[n]
        latency += G.nodes[n]["compute_cost"] / accs[a]["speed"]
        risk += accs[a]["fail_risk"]
    sla_violation = 1 if latency > len(G.nodes)*1.5 else 0
    return {"latency": latency, "risk": risk, "sla_violation": sla_violation}
