def bellman_ford(graph, source):
    """
    graph: [(u, v, weight), ...]
    source: int
    returns distance list
    """
    n = max(max(u, v) for u, v, w in graph) + 1
    dist = [float("inf")] * n
    dist[source] = 0

    for _ in range(n - 1):
        for u, v, w in graph:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    return dist
