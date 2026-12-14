"""Day 14: BFS shortest path in a grid.

Given a grid where 0 is open and 1 is a wall, find the shortest
path (in steps) from start to goal moving in 4 directions.
Returns -1 if unreachable.
"""
from collections import deque


def shortest_path(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    if grid[start[0]][start[1]] == 1 or grid[goal[0]][goal[1]] == 1:
        return -1
    dist = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        if (r, c) == goal:
            return dist[(r, c)]
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols \
                    and grid[nr][nc] == 0 and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                queue.append((nr, nc))
    return -1


if __name__ == "__main__":
    grid = [
        [0, 0, 1, 0],
        [1, 0, 1, 0],
        [1, 0, 0, 0],
        [1, 1, 1, 0],
    ]
    print(shortest_path(grid, (0, 0), (3, 3)))  # 6
    assert shortest_path([[0]], (0, 0), (0, 0)) == 0
    assert shortest_path([[0, 0], [0, 0]], (0, 0), (1, 1)) == 2
    assert shortest_path([[0, 1], [1, 0]], (0, 0), (1, 1)) == -1
    assert shortest_path(grid, (0, 0), (0, 3)) == 7
    assert shortest_path(grid, (0, 0), (3, 3)) == 6
    print("all tests passed")
