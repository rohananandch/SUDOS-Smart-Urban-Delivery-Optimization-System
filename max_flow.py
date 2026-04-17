from collections import deque

# ---------------- BFS ----------------
def bfs(capacity, flow, source, sink, parent):
    visited = set()
    queue = deque([source])
    visited.add(source)

    while queue:
        u = queue.popleft()

        for v in capacity[u]:
            if v not in visited and capacity[u][v] - flow[u][v] > 0:
                parent[v] = u
                visited.add(v)
                queue.append(v)

                if v == sink:
                    return True
    return False


# ---------------- MAX FLOW ----------------
def max_flow(capacity, source, sink):
    flow = {u: {v: 0 for v in capacity[u]} for u in capacity}
    parent = {}

    maxflow = 0

    while bfs(capacity, flow, source, sink, parent):
        path_flow = float('inf')
        s = sink

        while s != source:
            path_flow = min(path_flow, capacity[parent[s]][s] - flow[parent[s]][s])
            s = parent[s]

        v = sink
        while v != source:
            u = parent[v]
            flow[u][v] += path_flow
            flow[v][u] -= path_flow
            v = parent[v]

        maxflow += path_flow

    return flow


# ---------------- ASSIGNMENT USING MAX FLOW ----------------
def assign_using_max_flow(deliveries, num_agents):
    source = "S"
    sink = "T"

    nodes = [source, sink]

    # agent nodes
    for i in range(num_agents):
        nodes.append(f"A{i}")

    # delivery nodes
    for d in deliveries:
        nodes.append(f"D{d}")

    # initialize capacity
    capacity = {u: {} for u in nodes}

    # source → agents (each agent capacity = ceil)
    cap_per_agent = (len(deliveries) + num_agents - 1) // num_agents

    for i in range(num_agents):
        capacity[source][f"A{i}"] = cap_per_agent
        capacity[f"A{i}"][source] = 0

    # agents → deliveries
    for i in range(num_agents):
        for d in deliveries:
            capacity[f"A{i}"][f"D{d}"] = 1
            capacity[f"D{d}"][f"A{i}"] = 0

    # deliveries → sink
    for d in deliveries:
        capacity[f"D{d}"][sink] = 1
        capacity[sink][f"D{d}"] = 0

    flow = max_flow(capacity, source, sink)

    # extract assignment
    result = [[] for _ in range(num_agents)]

    for i in range(num_agents):
        for d in deliveries:
            if flow[f"A{i}"][f"D{d}"] > 0:
                result[i].append(d)

    return result