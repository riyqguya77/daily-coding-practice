# Day 27: 0/1 knapsack（0/1 背包）

## 做法

1. `dp[cap]` 表示容量为 `cap` 时能装下的最大价值，初始全为 0。
2. 逐件考虑物品：容量从大到小倒序更新，保证每件物品最多用一次。
3. 转移：`dp[cap] = max(dp[cap], dp[cap - w] + v)`，即不拿与拿该物品取较大者。
4. 时间复杂度 O(n × capacity)，一维数组把空间压到 O(capacity)。

## 运行

```bash
python3 day-27/knapsack.py
```

输出 `35` 及 `all tests passed`。
