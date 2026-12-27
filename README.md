# TrustHire

## Problem
Hiring an electrician, plumber or tutor from a stranger is risky.
TrustHire suggests workers hired by people you already know.

## Algorithm
Users and workers are vertices; "knows" or "has hired" is an edge.
We run BFS to depth 2 and rank candidates by mutual connections
(ties: smaller ID first), then filter by service.

**Why BFS:** it visits the graph level by level, so level 2 gives
exactly the connections of connections, without scanning everyone.

## Complexity
| Approach    | Time           | Space       |
|-------------|----------------|-------------|
| Naive       | O(V x d(u))    | O(V)        |
| Two-hop BFS | O(S + C log C) | O(C + d(u)) |

S = adjacency entries examined, C = candidates,
d(u) = direct connections

## Trade-offs
- Workers more than two hops away are never suggested.
- Users with many connections make queries slower.
- Ranking uses mutual connections only, not ratings or price.
- The whole graph is kept in memory.

## Setup and run
Needs Python 3.

```
python3 test_friendsuggest.py
python3 benchmark.py
python3 -m venv .venv
source .venv/bin/activate
pip install matplotlib
python plot.py
```

## Benchmark results
MacBook Air, synthetic data, 100 random users per size,
latency averaged over 5 runs.

| Users    | Friendships | Naive (ms) | BFS (ms) | Speedup |
|----------|-------------|------------|----------|---------|
| 1,000    | 3,000       | 0.116      | 0.020    | 5.7x    |
| 10,000   | 30,000      | 0.936      | 0.019    | 50x     |
| 50,000   | 2,00,000    | 6.322      | 0.042    | 149x    |
| 1,00,000 | 5,00,000    | 19.285     | 0.067    | 287x    |
| 5,00,000 | 20,00,000   | 86.787     | 0.040    | 2181x   |

Naive and BFS returned identical rankings for all tested users.
Other metrics are in `results.csv`.

![Benchmark graph](benchmark.png)

## Status
Done: naive and BFS algorithms, tests, benchmark

Next: API, UI, deployment
