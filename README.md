# TrustHire

## Problem
Hiring an electrician, plumber or tutor from a stranger is risky.
TrustHire suggests workers hired by people you already know.

## Algorithm
Users and workers are vertices; "knows" or "has hired" is an edge.
We run BFS to depth 2 and rank candidates by mutual connections
(ties: smaller ID first), then filter by service.

## Complexity
Naive: O(V x d(u)) time, O(V) space
Two-hop BFS: O(S + C log C) time, O(C + d(u)) space
S = adjacency entries examined, C = candidates, d(u) = direct connections

## Run
python test_friendsuggest.py

## Status
Done: naive and BFS algorithms, tests
Next: benchmark, API, UI, deployment

Data is synthetic.
