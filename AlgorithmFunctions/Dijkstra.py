import heapq


def dijkstra_path(graph, start_node, target_node):
    """
    Returns a list of nodes representing the shortest path.
    """
    # Initialize distances
    # make all distances = infinity, initialise node at 0
    distances = {node: float('inf') for node in graph.nodes()}
    distances[start_node] = 0

    # dictionary to store paths
    predecessors = {node: None for node in graph.nodes()}

    # Priority Queue stores (distance, current node)
    pq = [(0, start_node)]

    while pq:
        current_distance, u = heapq.heappop(pq)

        # If target reached, we can stop!
        if u == target_node:
            break

        # If path is longer than already found, directly skip
        if current_distance > distances[u]:
            continue

        # Explore nodes around
        for v, edge_data in graph[u].items():
            # Take first edge, and length as standard
            weight = edge_data[0].get('length', 1)
            distance = current_distance + weight

            # 4. Relaxation step
            if distance < distances[v]:
                distances[v] = distance
                predecessors[v] = u
                heapq.heappush(pq, (distance, v))

    # Recreate path
    path = []
    curr = target_node
    while curr is not None:
        path.append(curr)
        curr = predecessors[curr]

    # Reverse list, (Start -> destination)
    path.reverse()

    # check if a path was found
    if path[0] == start_node:
        return path
    else:
        return []  # that's only if no path was found, for optimisation purposes