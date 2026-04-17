from dijkstra import dijkstra

def greedy_assign(graph, start, deliveries, num_agents):
    agents = [[] for _ in range(num_agents)]
    agent_pos = [start] * num_agents
    agent_cost = [0] * num_agents

    remaining = set(deliveries)

    while remaining:
        best_agent = None
        best_delivery = None
        best_distance = float('inf')

        # find best (agent, delivery)
        for i in range(num_agents):
            dist = dijkstra(graph, agent_pos[i])

            for d in remaining:
                if dist[d] < best_distance:
                    best_distance = dist[d]
                    best_agent = i
                    best_delivery = d

        # assign
        agents[best_agent].append(best_delivery)
        agent_pos[best_agent] = best_delivery
        agent_cost[best_agent] += best_distance

        remaining.remove(best_delivery)

    return agents, agent_cost