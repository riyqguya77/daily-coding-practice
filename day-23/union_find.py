"""Day 23: Union-Find (disjoint set).

Track which elements belong to the same group. Path compression
in find() plus union by size keep operations almost O(1).
"""


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.groups = n

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        # Path compression: point every node on the way at the root.
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.groups -= 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)


if __name__ == "__main__":
    uf = UnionFind(6)
    uf.union(0, 1)
    uf.union(1, 2)
    uf.union(3, 4)
    print(uf.groups)  # 3: {0,1,2}, {3,4}, {5}
    assert uf.connected(0, 2)
    assert not uf.connected(0, 3)
    assert uf.groups == 3
    assert uf.union(2, 3) is True
    assert uf.union(0, 4) is False  # already in the same group
    assert uf.groups == 2
    assert UnionFind(1).groups == 1
    print("all tests passed")
