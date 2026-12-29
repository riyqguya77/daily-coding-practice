# Day 29: Merge sort（归并排序）

## 做法

1. 把数组对半拆分，递归排序左右两半。
2. 双指针归并两个有序半段：每次取较小者，相等时取左半段，保证稳定性。
3. 时间复杂度恒为 O(n log n)，额外空间 O(n)。

## 运行

```bash
python3 day-29/merge_sort.py
```

输出 `[1, 2, 3, 5, 7, 9]` 及 `all tests passed`。
