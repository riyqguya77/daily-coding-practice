# Day 31: Longest common subsequence（最长公共子序列）

## 做法

1. `dp[i][j]` 表示 `a[:i]` 与 `b[:j]` 的最长公共子序列长度。
2. 末尾字符相同则取左上对角加一；不同则跳过任一字符串的末尾字符取较大者。
3. 时间与空间复杂度均为 O(len(a) · len(b))。

## 运行

```bash
python3 day-31/lcs.py
```

输出 `3` 及 `all tests passed`。
