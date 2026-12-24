"""Day 24: Topological sort (Kahn's algorithm).

Order tasks so every dependency comes before the task that needs it.
Repeatedly take a node with indegree 0; if none is left before all
nodes are taken, the graph has a cycle.
"""

from collections import deque


def topological_sort(n, edges):
    """edges: (before, after) pairs. Return an order, or None on a cycle."""
    graph = [[] for _ in range(n)]
    indegree = [0] * n
    for before, after in edges:
        graph[before].append(after)
        indegree[after] += 1

    ready = deque(i for i in range(n) if indegree[i] == 0)
    order = []
    while ready:
        node = ready.popleft()
        order.append(node)
        for nxt in graph[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                ready.append(nxt)

    return order if len(order) == n else None


if __name__ == "__main__":
    # 0 before 1 and 2; 1 and 2 before 3.
    order = topological_sort(4, [(0, 1), (0, 2), (1, 3), (2, 3)])
    print(order)  # [0, 1, 2, 3]
    assert order[0] == 0 and order[-1] == 3
    assert sorted(order) == [0, 1, 2, 3]
    assert topological_sort(3, [(0, 1), (1, 2), (2, 0)]) is None  # cycle
    assert topological_sort(1, []) == [0]
    assert topological_sort(3, []) == [0, 1, 2]
    print("all tests passed")
