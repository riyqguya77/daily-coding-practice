"""Day 17: Dijkstra shortest path.

Given a weighted graph as an adjacency dict and a start node,
find the shortest distance to every reachable node. Edge
weights must be non-negative.
"""

import heapq


def dijkstra(graph, start):
    distances = {start: 0}
    heap = [(0, start)]
    while heap:
        dist, node = heapq.heappop(heap)
        if dist > distances.get(node, float("inf")):
            continue
        for neighbour, weight in graph.get(node, []):
            new_dist = dist + weight
            if new_dist < distances.get(neighbour, float("inf")):
                distances[neighbour] = new_dist
                heapq.heappush(heap, (new_dist, neighbour))
    return distances


if __name__ == "__main__":
    graph = {
        "A": [("B", 1), ("C", 4)],
        "B": [("C", 2), ("D", 5)],
        "C": [("D", 1)],
        "D": [],
    }
    print(dijkstra(graph, "A")["D"])  # 4 (A -> B -> C -> D)
    assert dijkstra(graph, "A") == {"A": 0, "B": 1, "C": 3, "D": 4}
    assert dijkstra(graph, "D") == {"D": 0}
    assert dijkstra({}, "X") == {"X": 0}
    assert dijkstra({"A": [("B", 10)], "B": []}, "A")["B"] == 10
    # A cheaper indirect route beats an expensive direct edge.
    assert dijkstra({"A": [("B", 1), ("C", 9)], "B": [("C", 1)], "C": []}, "A")["C"] == 2
    print("all tests passed")
