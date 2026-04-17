# main.py

from graph_data import graph, start
from dijkstra import dijkstra
from greedy_tsp import greedy_tsp
from heuristic_tsp import heuristic_tsp
from dp_tsp import tsp_dp_with_path
from max_flow import assign_using_max_flow
from comparison import compare

# ---------------- INPUT ----------------
deliveries = [7, 5, 3,6]
num_agents = 3

print("\n===== INPUT =====")
print("Graph:", graph)
print("Start Node:", start)
print("Deliveries:", deliveries)
print("Agents:", num_agents)

# ---------------- DIJKSTRA ----------------
(dist, t_dij) = compare(dijkstra, graph, start)

print("\n===== DIJKSTRA (Shortest Path) =====")
print("Distances:", dist)
print("Time:", t_dij)

# ---------------- GREEDY ----------------
((g_path, g_cost), t_g) = compare(greedy_tsp, graph, start)

print("\n===== GREEDY TSP =====")
print("Algorithm: Nearest Neighbor")
print("Path:", g_path)
print("Cost:", g_cost)
print("Time:", t_g)

# ---------------- HEURISTIC ----------------
((h_path, h_cost), t_h) = compare(heuristic_tsp, graph, start)

print("\n===== HEURISTIC TSP =====")
print("Algorithm: Approximation")
print("Path:", h_path)
print("Cost:", h_cost)
print("Time:", t_h)

# ---------------- DP TSP ----------------
((dp_path, dp_cost), t_dp) = compare(tsp_dp_with_path, graph, start)

print("\n===== DP TSP (OPTIMAL) =====")
print("Algorithm: Bitmask DP")
print("Path:", dp_path)
print("Cost:", dp_cost)
print("Time:", t_dp)

# ---------------- ASSIGNMENT ----------------
agent_routes = assign_using_max_flow(deliveries, num_agents)

print("\n===== AGENT ASSIGNMENT (MAX FLOW) =====")
for i, route in enumerate(agent_routes):
    print(f"Agent {i+1} Deliveries:", route)


# ---------------- COMPARISON ----------------
print("\n===== COMPARISON =====")

print("Greedy     → Cost:", g_cost, "Time:", t_g)
print("Heuristic  → Cost:", h_cost, "Time:", t_h)
print("DP (Best)  → Cost:", dp_cost, "Time:", t_dp)

# ---------------- BEST PATH ----------------
print("\n===== BEST ROUTE =====")

if dp_cost <= g_cost and dp_cost <= h_cost:
    print("Best Algorithm: DP (Optimal)")
    print("Selected Path:", dp_path)

elif g_cost <= h_cost:
    print("Best Algorithm: Greedy")
    print("Selected Path:", g_path)

else:
    print("Best Algorithm: Heuristic")
    print("Selected Path:", h_path)

# ---------------- AGENT-WISE ROUTES ----------------
print("\n===== AGENT ROUTES =====")

def build_complete_graph(graph, nodes):
    complete = {u: [] for u in nodes}

    for u in nodes:
        dist = dijkstra(graph, u)   # shortest paths

        for v in nodes:
            if u != v:
                complete[u].append((v, dist[v]))

    return complete

def dijkstra_route(graph, start, targets):
    route = [start]
    total_cost = 0
    current = start
    remaining = set(targets)

    while remaining:
        dist = dijkstra(graph, current)

        # choose nearest delivery node
        next_node = min(remaining, key=lambda x: dist[x])
        total_cost += dist[next_node]

        route.append(next_node)
        current = next_node
        remaining.remove(next_node)

    return route, total_cost

for i, deliveries in enumerate(agent_routes):
    nodes = [start] + deliveries
    subgraph = build_complete_graph(graph, nodes)

    print(f"\n--- Agent {i+1} ---")
    print("Deliveries:", deliveries)

    # 🔹 GREEDY
    try:
        path_g, cost_g = greedy_tsp(subgraph, start)
        print("Greedy Route:", path_g, "Cost:", cost_g)
    except:
        print("Greedy Route: Not possible")

    # 🔹 HEURISTIC
    try:
        path_h, cost_h = heuristic_tsp(subgraph, start)
        print("Heuristic Route:", path_h, "Cost:", cost_h)
    except:
        print("Heuristic Route: Not possible")

    # 🔹 DP
    try:
        path_dp, cost_dp = tsp_dp_with_path(subgraph, start)
        print("DP Route (Optimal):", path_dp, "Cost:", cost_dp)
    except:
        print("DP Route: Not possible")

    # 🔹 DIJKSTRA-BASED ROUTE
    try:
        path_dij, cost_dij = dijkstra_route(graph, start, deliveries)
        print("Dijkstra-based Route:", path_dij, "Cost:", cost_dij)
    except:
        print("Dijkstra Route: Not possible")


# ============================================================
#                 ROUTES SUMMARY
# ============================================================
print("\n\n" + "="*60)
print("ROUTES SUMMARY - ALL ALGORITHMS")
print("="*60)

print("\n📍 MAIN ALGORITHMS (Complete Route):")
print("-" * 60)
print(f"Greedy TSP Route:    {g_path}")
print(f"                     Cost: {g_cost}, Time: {t_g:.2e} seconds")
print(f"\nHeuristic TSP Route: {h_path}")
print(f"                     Cost: {h_cost}, Time: {t_h:.2e} seconds")
print(f"\nDP TSP Route:        {dp_path}")
print(f"                     Cost: {dp_cost}, Time: {t_dp:.2e} seconds")

print("\n\n AGENT-WISE ROUTES (Distributed Delivery):")
print("-" * 60)
for i, deliveries_agent in enumerate(agent_routes):
    nodes = [start] + deliveries_agent
    subgraph = build_complete_graph(graph, nodes)
    
    print(f"\nAgent {i+1} (Deliveries: {deliveries_agent}):")
    
    try:
        path_g, cost_g = greedy_tsp(subgraph, start)
        print(f"  ✓ Greedy:       {path_g} (Cost: {cost_g})")
    except:
        print(f"  ✗ Greedy:       Not possible")
    
    try:
        path_h, cost_h = heuristic_tsp(subgraph, start)
        print(f"  ✓ Heuristic:    {path_h} (Cost: {cost_h})")
    except:
        print(f"  ✗ Heuristic:    Not possible")
    
    try:
        path_dp, cost_dp = tsp_dp_with_path(subgraph, start)
        print(f"  ✓ DP (Optimal): {path_dp} (Cost: {cost_dp})")
    except:
        print(f"  ✗ DP (Optimal): Not possible")
    
    try:
        path_dij, cost_dij = dijkstra_route(graph, start, deliveries_agent)
        print(f"  ✓ Dijkstra:     {path_dij} (Cost: {cost_dij})")
    except:
        print(f"  ✗ Dijkstra:     Not possible")
