from src.data_generator import generate_recommender_dag, generate_accelerators
from src.model import risk_aware_schedule

def test_basic():
    G = generate_recommender_dag()
    accs = generate_accelerators()
    s = risk_aware_schedule(G, accs)
    assert len(s) == len(G.nodes)
