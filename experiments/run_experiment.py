from src.data_generator import generate_recommender_dag, generate_accelerators
from src.baseline import baseline_schedule
from src.model import risk_aware_schedule
from src.evaluation import evaluate
from src.visualization import plot_results

def main():
    G = generate_recommender_dag()
    accs = generate_accelerators()

    b = baseline_schedule(G, accs)
    m = risk_aware_schedule(G, accs)

    br = evaluate(G, b, accs)
    mr = evaluate(G, m, accs)

    print("Baseline:", br)
    print("Model:", mr)

    plot_results(br, mr)

if __name__ == "__main__":
    main()
