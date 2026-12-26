"""Day 26: DFS connected components.

Count connected components in an undirected graph with iterative
depth-first search. Each unvisited node starts a new component;
an explicit stack avoids recursion limits. O(V + E).
"""


def count_components(n, edges):
    graph = [[] for _ in range(n)]
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)

    seen = [False] * n
    components = 0
    for start in range(n):
        if seen[start]:
            continue
        components += 1
        stack = [start]
        seen[start] = True
        while stack:
            node = stack.pop()
            for nxt in graph[node]:
                if not seen[nxt]:
                    seen[nxt] = True
                    stack.append(nxt)
    return components


if __name__ == "__main__":
    print(count_components(5, [(0, 1), (1, 2), (3, 4)]))  # 2
    assert count_components(5, [(0, 1), (1, 2), (3, 4)]) == 2
    assert count_components(4, []) == 4
    assert count_components(3, [(0, 1), (1, 2), (2, 0)]) == 1
    assert count_components(1, []) == 1
    assert count_components(0, []) == 0
    print("all tests passed")
