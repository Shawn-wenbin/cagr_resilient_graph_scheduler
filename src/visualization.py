import matplotlib.pyplot as plt

def plot_results(b, m):
    labels = ["latency","risk"]
    x = range(len(labels))
    plt.bar([i-0.2 for i in x], [b["latency"], b["risk"]], width=0.4, label="baseline")
    plt.bar([i+0.2 for i in x], [m["latency"], m["risk"]], width=0.4, label="model")
    plt.xticks(list(x), labels)
    plt.legend()
    plt.tight_layout()
    plt.savefig("comparison.png")
