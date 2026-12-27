"""Day 27: 0/1 knapsack.

Pick items (each at most once) to maximise total value within a
weight capacity. One-dimensional DP scanned backwards so each item
is used at most once. O(n * capacity) time, O(capacity) space.
"""


def knapsack(weights, values, capacity):
    dp = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for cap in range(capacity, w - 1, -1):
            dp[cap] = max(dp[cap], dp[cap - w] + v)
    return dp[capacity]


if __name__ == "__main__":
    print(knapsack([1, 3, 4], [15, 20, 30], 4))  # 35 (items 1 + 2)
    assert knapsack([1, 3, 4], [15, 20, 30], 4) == 35
    assert knapsack([2, 3], [3, 4], 5) == 7
    assert knapsack([5], [10], 4) == 0
    assert knapsack([], [], 10) == 0
    assert knapsack([1], [5], 0) == 0
    print("all tests passed")
