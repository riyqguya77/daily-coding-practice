"""Day 12: josephus queue（队列：约瑟夫环）.

n 个人围成一圈，从第 1 个开始报数，每数到第 k 个就淘汰他，
然后从下一个人重新报数，直到只剩一人。用 collections.deque 模拟：
把前 k-1 个人从队头移到队尾，再弹出队头即被淘汰的人。
"""


from collections import deque


def josephus(n: int, k: int) -> tuple[list[int], int]:
    """返回 (淘汰顺序, 最后剩下的人)，编号从 1 开始。"""
    if n < 1 or k < 1:
        raise ValueError("n and k must be positive")
    queue = deque(range(1, n + 1))
    order: list[int] = []
    while len(queue) > 1:
        for _ in range(k - 1):
            queue.append(queue.popleft())
        order.append(queue.popleft())
    return order, queue[0]


if __name__ == "__main__":
    order, survivor = josephus(10, 3)
    print(f"elimination order: {order}")
    print(f"survivor: {survivor}")


assert josephus(5, 2) == ([2, 4, 1, 5], 3)
assert josephus(7, 3) == ([3, 6, 2, 7, 5, 1], 4)
assert josephus(10, 3)[1] == 4
assert josephus(1, 5) == ([], 1)
assert josephus(6, 1) == ([1, 2, 3, 4, 5], 6)
