# Day 30: Backtracking permutations（回溯全排列）

## 做法

1. 逐个位置选一个未用过的元素，标记已用后递归选下一个。
2. 选满时记录一条完整排列；返回时撤销选择（回溯），尝试其他分支。
3. n 个不同元素共有 n! 条排列，全部列出需 O(n · n!) 时间。

## 运行

```bash
python3 day-30/permutations.py
```

输出 `[1, 2, 3]` 的 6 条全排列及 `all tests passed`。
