import heapq

INF = 10**9


def dijkstra(graph, source):
    """
    Dijkstra shortest path algorithm.

    Parameters
    ----------
    graph : list[list[tuple[int, int]]]
        Adjacency list format:
        graph[u] = [(v, weight), ...]
    source : int
        Kaynak düğüm

    Returns
    -------
    list[float]
        Source düğümünden tüm düğümlere en kısa mesafeler
    """
    n = len(graph)
    dist = [INF] * n
    dist[source] = 0

    priority_queue = [(0, source)]

    while priority_queue:
        current_dist, u = heapq.heappop(priority_queue)

        if current_dist > dist[u]:
            continue

        for v, weight in graph[u]:
            new_dist = current_dist + weight

            if new_dist < dist[v]:
                dist[v] = new_dist
                heapq.heappush(priority_queue, (new_dist, v))

    return dist