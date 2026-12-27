from friendsuggest import build_graph, naive, two_hop_bfs, recommend_workers

CASES = [
    (6, [(1,2),(1,3),(2,4),(2,5),(3,4),(3,6)], [(4,[2,3]), (5,[2]), (6,[3])]),
    (5, [(1,2),(1,3),(2,3),(2,4),(3,4)], [(4,[2,3])]),
]

for n, edges, expected in CASES:
    g = build_graph(range(1, n + 1), edges)
    assert naive(g, 1) == expected
    assert two_hop_bfs(g, 1) == expected

g = build_graph(range(1, 7), CASES[0][1])
assert recommend_workers(g, 1, {5: "plumber", 6: "electrician"}, "plumber") == [(5, [2])]
assert two_hop_bfs(build_graph([1, 2], []), 1) == []
print("All tests passed")
