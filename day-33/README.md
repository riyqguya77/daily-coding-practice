# Day 33: Edit distance（编辑距离）

## 做法

1. `dp[i][j]` 表示把 `a[:i]` 变成 `b[:j]` 的最少操作数（插入、删除、替换）。
2. 首行首列是空串转换的代价；其余格子取三种操作中的最小值，字符相同则替换代价为 0。
3. 时间与空间复杂度均为 O(len(a) · len(b))。

## 运行

```bash
python3 day-33/edit_distance.py
```

输出 `3` 及 `all tests passed`。
