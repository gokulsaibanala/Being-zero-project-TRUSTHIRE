"""Synthetic sparse graphs: communities, hubs, low-degree and isolated users."""
import random
from itertools import accumulate
from friendsuggest import build_graph


def generate(n_users, n_edges, seed=42):
    rng = random.Random(seed)
    users = list(range(1, n_users + 1))
    active = users[: int(n_users * 0.99)]          # last 1% stay isolated
    cuts = [0, int(len(active) * .5), int(len(active) * .8), len(active)]
    groups = [active[a:b] for a, b in zip(cuts, cuts[1:])]  # disconnected
    # heavy-tailed weights give a few hubs and many low-degree users
    weights = [list(accumulate(min(rng.paretovariate(2), 30) for _ in g))
               for g in groups]
    edges = set()
    while len(edges) < n_edges:
        i = rng.choices(range(len(groups)), [len(g) for g in groups])[0]
        a, b = rng.choices(groups[i], cum_weights=weights[i], k=2)
        if a != b:
            edges.add((min(a, b), max(a, b)))
    return build_graph(users, edges)
