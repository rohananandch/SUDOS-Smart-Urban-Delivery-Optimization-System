# greedy_tsp.py

def greedy_tsp(graph, start):
    visited = set([start])
    path = [start]
    cost = 0
    current = start

    while len(visited) < len(graph):
        next_node = min(
            [(n, w) for n, w in graph[current] if n not in visited],
            key=lambda x: x[1]
        )

        visited.add(next_node[0])
        path.append(next_node[0])
        cost += next_node[1]
        current = next_node[0]

    return path, cost