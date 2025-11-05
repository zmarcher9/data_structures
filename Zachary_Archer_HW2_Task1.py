import heapq

def dijkstra(graph, start): #Dijkstra's algorithm to compute shortest paths from a starting node
    #Initialize all distances to infinity except the start node
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    #Priority queue to select the node with the smallest distances
    pq = [(0, start)]

    while pq:
        curr_dist, curr_node = heapq.heappop(pq)

        if curr_dist > distances[curr_node]:
            continue
        #Explore neighbors and update their distances if a shorter path is found.
        for neighbor, weight in graph[curr_node]:
            distance = curr_dist + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))
    return distances          
# Compute shortest paths between all pairs of nodes using the algorithm
def get_all_pairs_shortest_path(graph):
    # Makes sure noode order is consistent for output matrix
    nodes = sorted(graph.keys(), key= int)
    result = []

    for node in nodes:
        # It runs the algorithm for each node and builds a row for the distance matrix
        dist = dijkstra(graph, node)
        row = [dist[n] for n in nodes]
        result.append(row)
    return result

#weighted graph represented as an adjacency list
weightGraph = {
    '0': [('1', 2), ('2', 8), ('3', 3)],
    '1': [('0', 2), ('5', 7)],
    '2': [('0', 8), ('3', 4), ('4', 2)],
    '3': [('0', 3), ('2', 4), ('4', 1)],
    '4': [('2', 2), ('3', 1), ('5', 12)],
    '5': [('4', 12), ('1', 7)]
}
# Compute and print all pairs shortest path distance matrix
shortest_path_matrix = get_all_pairs_shortest_path(weightGraph)
for row in shortest_path_matrix:
    print(row)