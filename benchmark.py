"""Usage: python benchmark.py          (all five sizes)
          python benchmark.py 2        (only the first two sizes)"""
import csv, random, sys, time, tracemalloc
from friendsuggest import naive, two_hop_bfs
from generate import generate

SIZES = [(1_000, 3_000), (10_000, 30_000), (50_000, 200_000),
         (100_000, 500_000), (500_000, 2_000_000)]
QUERIES, RUNS = 100, 5


def work_done(graph, target, name):
    """(users examined, friendship relationships traversed), counted untimed."""
    friends = graph[target]
    if name == "naive":
        traversed = sum(min(len(friends), len(graph[u])) for u in graph
                        if u != target and u not in friends)
        return len(graph), traversed
    seen = set(friends)
    for f in friends:
        seen |= graph[f]
    seen.discard(target)
    return len(seen), len(friends) + sum(len(graph[f]) for f in friends)


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else len(SIZES)
    rows = []
    for n, m in SIZES[:limit]:
        graph = generate(n, m)
        targets = random.Random(7).sample(range(1, n + 1), QUERIES)
        for name, fn in (("naive", naive), ("bfs", two_hop_bfs)):
            elapsed = 0.0
            for _ in range(RUNS):
                for t in targets:
                    start = time.perf_counter()
                    fn(graph, t)
                    elapsed += time.perf_counter() - start

            # memory and counters are measured separately so timing stays clean
            peak, candidates = 0, 0
            for t in targets:
                tracemalloc.start()
                result = fn(graph, t)
                peak = max(peak, tracemalloc.get_traced_memory()[1])
                tracemalloc.stop()
                candidates += len(result)
                assert result == naive(graph, t), "rankings differ"
            work = [work_done(graph, t, name) for t in targets]

            row = {
                "users": n, "friendships": m, "method": name,
                "avg_latency_ms": round(elapsed * 1000 / (RUNS * QUERIES), 4),
                "avg_users_examined": sum(w[0] for w in work) / len(work),
                "avg_edges_traversed": sum(w[1] for w in work) / len(work),
                "avg_candidates": candidates / QUERIES,
                "peak_query_memory_mb": round(peak / 2**20, 3),
                "rankings_match": True,
            }
            rows.append(row)
            print(row, flush=True)

        with open("results.csv", "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
