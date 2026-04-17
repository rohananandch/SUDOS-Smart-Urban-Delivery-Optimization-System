def tsp_dp_with_path(graph, start=0):
    n = len(graph)

    # convert to matrix
    dist = [[float('inf')] * n for _ in range(n)]
    for u in graph:
        for v, w in graph[u]:
            dist[u][v] = w

    dp = [[float('inf')] * n for _ in range(1 << n)]
    parent = [[-1] * n for _ in range(1 << n)]

    dp[1 << start][start] = 0

    for mask in range(1 << n):
        for u in range(n):
            if mask & (1 << u):
                for v in range(n):
                    if not (mask & (1 << v)):
                        new_cost = dp[mask][u] + dist[u][v]

                        if new_cost < dp[mask | (1 << v)][v]:
                            dp[mask | (1 << v)][v] = new_cost
                            parent[mask | (1 << v)][v] = u

    # get final node
    full_mask = (1 << n) - 1
    last = min(range(n), key=lambda i: dp[full_mask][i])
    min_cost = dp[full_mask][last]

    # reconstruct path
    path = []
    mask = full_mask
    curr = last

    while curr != -1:
        path.append(curr)
        temp = parent[mask][curr]
        mask = mask ^ (1 << curr)
        curr = temp

    path.reverse()

    return path, min_cost