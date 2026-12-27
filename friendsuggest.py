"""Core algorithm. The graph is {user_id: set_of_neighbour_ids}, undirected."""


def build_graph(users, edges):
    graph = {u: set() for u in users}
    for a, b in edges:
        if a != b:
            graph[a].add(b)
            graph[b].add(a)
    return graph


def rank(mutuals):
    """More mutual friends first; ties go to the smaller user ID."""
    return sorted(((u, sorted(m)) for u, m in mutuals.items()),
                  key=lambda item: (-len(item[1]), item[0]))


def naive(graph, target):
    """Check every user in the network."""
    friends = graph[target]
    mutuals = {}
    for user in graph:
        if user == target or user in friends:
            continue
        common = friends & graph[user]
        if common:
            mutuals[user] = common
    return rank(mutuals)


def two_hop_bfs(graph, target):
    """Level 1 is the direct friends, level 2 is their friends."""
    friends = graph[target]
    mutuals = {}
    for friend in friends:
        for candidate in graph[friend]:
            if candidate != target and candidate not in friends:
                mutuals.setdefault(candidate, []).append(friend)
    return rank(mutuals)


def recommend_workers(graph, target, services, service):
    """TrustHire: keep only workers who offer the requested service.
    services is {worker_id: "electrician", ...}. Ranking is unchanged."""
    return [(w, m) for w, m in two_hop_bfs(graph, target)
            if services.get(w) == service]
