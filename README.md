# TrustHire

Find electricians, plumbers, tutors and maids hired by people you already know.

## Problem
Hiring a home-service worker from a stranger is risky. TrustHire suggests
workers connected to your own contacts and shows who can vouch for them.

## Algorithm
Users and workers are vertices; "knows" or "has hired" is an undirected edge.
A breadth-first search to depth 2 finds connections of connections, excluding
yourself and direct connections. Candidates are ranked by mutual connections
(ties: smaller ID first), then filtered by service.

**Why BFS:** it explores level by level, so it only looks around the user
instead of scanning the whole network.

| Approach    | Time           | Space       |
|-------------|----------------|-------------|
| Naive       | O(V x d(u))    | O(V)        |
| Two-hop BFS | O(S + C log C) | O(C + d(u)) |

S = adjacency entries examined, C = candidates, d(u) = direct connections

## Trade-offs
- Workers more than two hops away are never suggested.
- Users with many connections make queries slower.
- Ranking ignores ratings and price.
- The graph is held in memory.

## Screenshot
![TrustHire web page](screenshot.png)

## Setup and run
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python -m uvicorn app:app --reload

Open http://127.0.0.1:8000 (API docs at /docs).

## API
| Endpoint | Purpose |
|---|---|
| GET /api/services | List services |
| GET /api/recommend?user=1&service=electrician | Ranked workers with mutual connections |

## Tests and benchmark
    python test_friendsuggest.py
    python benchmark.py
    pip install matplotlib
    python plot.py

MacBook Air, synthetic data, 100 random users per size, latency averaged over
5 runs. This measures the ranking without the service filter.

| Users    | Friendships | Naive (ms) | BFS (ms) | Speedup |
|----------|-------------|------------|----------|---------|
| 1,000    | 3,000       | 0.116      | 0.020    | 5.7x    |
| 10,000   | 30,000      | 0.936      | 0.019    | 50x     |
| 50,000   | 2,00,000    | 6.322      | 0.042    | 149x    |
| 1,00,000 | 5,00,000    | 19.285     | 0.067    | 287x    |
| 5,00,000 | 20,00,000   | 86.787     | 0.040    | 2181x   |

Naive and BFS returned identical rankings. Full metrics: results.csv

![Benchmark graph](benchmark.png)

## Tech stack
Python, FastAPI, React (loaded from CDN)

## Status
Done: algorithm, tests, benchmark, API, UI (running locally)

Next: deployment, demo recording

The demo uses a synthetic network of 1,000 users.
