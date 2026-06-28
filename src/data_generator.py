import numpy as np
import networkx as nx

def generate_recommender_dag(n_nodes=12, seed=42):
    np.random.seed(seed)
    G = nx.DiGraph()
    for i in range(n_nodes):
        G.add_node(i, compute_cost=float(np.random.uniform(1, 10)))
    for i in range(n_nodes-1):
        for j in range(i+1, min(n_nodes, i+4)):
            if np.random.rand() < 0.6:
                G.add_edge(i, j, comm_cost=float(np.random.uniform(0.1, 3)))
    return G

def generate_accelerators():
    return {
        "CPU": {"speed": 1.0, "fail_risk": 0.02},
        "GPU": {"speed": 2.5, "fail_risk": 0.05},
        "NPU": {"speed": 3.0, "fail_risk": 0.08}
    }
