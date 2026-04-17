# heuristic_tsp.py

def heuristic_tsp(graph, start):
    visited = set([start])
    path = [start]
    cost = 0
    current = start

    while len(visited) < len(graph):
        neighbors = [(n, w) for n, w in graph[current] if n not in visited]

        # pick second best sometimes (basic heuristic)
        neighbors.sort(key=lambda x: x[1])

        if len(neighbors) > 1:
            next_node = neighbors[0]
        else:
            next_node = neighbors[0]

        visited.add(next_node[0])
        path.append(next_node[0])
        cost += next_node[1]
        current = next_node[0]

    return path, cost