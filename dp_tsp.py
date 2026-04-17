def tsp_dp_with_path(graph, start=0):
    # Map node values to sequential indices (0, 1, 2, ...)
    nodes = sorted(list(graph.keys()))
    node_to_idx = {node: i for i, node in enumerate(nodes)}
    idx_to_node = {i: node for node, i in node_to_idx.items()}
    
    n = len(nodes)
    start_idx = node_to_idx[start]

    # convert to matrix using indices
    dist = [[float('inf')] * n for _ in range(n)]
    for u in graph:
        u_idx = node_to_idx[u]
        for v, w in graph[u]:
            v_idx = node_to_idx[v]
            dist[u_idx][v_idx] = w

    dp = [[float('inf')] * n for _ in range(1 << n)]
    parent = [[-1] * n for _ in range(1 << n)]

    dp[1 << start_idx][start_idx] = 0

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
        path.append(idx_to_node[curr])  # Convert index back to node value
        temp = parent[mask][curr]
        mask = mask ^ (1 << curr)
        curr = temp

    path.reverse()

    return path, min_cost