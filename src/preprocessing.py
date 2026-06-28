def extract_features(G):
    return {n: {"compute": G.nodes[n]["compute_cost"], "deg": G.out_degree(n)} for n in G.nodes}
