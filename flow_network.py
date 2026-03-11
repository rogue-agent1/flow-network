#!/usr/bin/env python3
"""Max flow — Ford-Fulkerson with BFS (Edmonds-Karp). Zero deps."""
from collections import deque

def max_flow(graph, source, sink):
    """graph[u][v] = capacity. Returns max flow value."""
    # Build residual graph
    nodes = set()
    for u in graph:
        nodes.add(u)
        for v in graph[u]: nodes.add(v)
    residual = {u: {} for u in nodes}
    for u in graph:
        for v, cap in graph[u].items():
            residual[u][v] = residual[u].get(v, 0) + cap
            if v not in residual: residual[v] = {}
            residual[v].setdefault(u, 0)
    total = 0
    while True:
        # BFS to find augmenting path
        parent = {source: None}
        q = deque([source])
        while q and sink not in parent:
            u = q.popleft()
            for v, cap in residual[u].items():
                if v not in parent and cap > 0:
                    parent[v] = u; q.append(v)
        if sink not in parent: break
        # Find bottleneck
        path_flow = float('inf')
        v = sink
        while v != source:
            u = parent[v]
            path_flow = min(path_flow, residual[u][v])
            v = u
        # Update residual
        v = sink
        while v != source:
            u = parent[v]
            residual[u][v] -= path_flow
            residual[v][u] = residual[v].get(u, 0) + path_flow
            v = u
        total += path_flow
    return total

def test():
    g = {'s': {'a': 10, 'b': 10}, 'a': {'b': 2, 'c': 4, 'd': 8},
         'b': {'d': 9}, 'c': {'t': 10}, 'd': {'c': 6, 't': 10}, 't': {}}
    flow = max_flow(g, 's', 't')
    assert flow == 19, f"Expected 19, got {flow}"
    # Simple 2-path
    g2 = {'s': {'a': 5, 'b': 3}, 'a': {'t': 5}, 'b': {'t': 3}, 't': {}}
    assert max_flow(g2, 's', 't') == 8
    print(f"Max flow: {flow}")
    print("All tests passed!")

if __name__ == "__main__": test()
