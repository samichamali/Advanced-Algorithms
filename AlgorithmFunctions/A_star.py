import heapq
from math import radians, cos, sin, asin, sqrt


def haversine_distance(latitude1, longitude1, latitude2, longitude2):
    """
    Calculates the distance between 2 points on a sphere.
    This our h(n) heuristic
    the equation for this function was taken from:
    https://en.wikipedia.org/wiki/Haversine_formula
    """
    R = 6371000  # The Sphere's radius in meters (planet earth's)
    latitude1, longitude1, latitude2, longitude2 = map(radians, [latitude1, longitude1, latitude2, longitude2])
    dlat = latitude2 - latitude1
    dlon = longitude2 - longitude1
    a = sin(dlat / 2) ** 2 + cos(latitude1) * cos(latitude2) * sin(dlon / 2) ** 2
    return 2 * R * asin(sqrt(a))


def a_star_path(graph, start_node, target_node):
    # get coordinates for the target node to calculate in heuristic
    target_data = graph.nodes[target_node]
    t_lat, t_lon = target_data['y'], target_data['x']

    # Start
    distances = {node: float('inf') for node in graph.nodes()}
    distances[start_node] = 0
    predecessors = {node: None for node in graph.nodes()}

    # Priority Queue stores (priority, current_node)
    # priority =g(n)+h(n)
    pq = [(0, start_node)]

    while pq:
        # Pop node with the lowesst f(n)
        current_f, u = heapq.heappop(pq)

        if u == target_node:
            break

        for v, edge_data in graph[u].items():
            weight = edge_data[0].get('length', 1)
            new_g = distances[u] + weight

            if new_g < distances[v]:
                distances[v] = new_g
                predecessors[v] = u

                # Calculating h(n)
                node_v_data = graph.nodes[v]
                h = haversine_distance(node_v_data['y'], node_v_data['x'], t_lat, t_lon)

                # f(n)= g(n)+h(n)
                f = new_g + h
                heapq.heappush(pq, (f, v))

    # Recreate path to the final destination
    path = []
    curr = target_node
    while curr is not None:
        path.append(curr)
        curr = predecessors[curr]
    path.reverse()

    return path if path[0] == start_node else []