"""pip install matplotlib, then: python plot.py (after benchmark.py)"""
import csv
import matplotlib.pyplot as plt

rows = list(csv.DictReader(open("results.csv")))
fig, axes = plt.subplots(1, 2, figsize=(11, 4))
for ax, key in zip(axes, ["avg_latency_ms", "avg_users_examined"]):
    for method in ("naive", "bfs"):
        data = [r for r in rows if r["method"] == method]
        ax.plot([int(r["users"]) for r in data],
                [float(r[key]) for r in data], marker="o", label=method)
    ax.set(xlabel="users", title=key, xscale="log", yscale="log")
    ax.legend()
plt.tight_layout()
plt.savefig("benchmark.png", dpi=150)
