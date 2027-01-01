# Day 32: Quicksort（快速排序）

## 做法

1. 取中间元素作 pivot，把数组分成小于、等于、大于三部分。
2. 对小于和大于两部分递归排序，再拼接三部分。
3. 平均时间复杂度 O(n log n)；这个简洁版额外空间 O(n)。

## 运行

```bash
python3 day-32/quicksort.py
```

输出 `[1, 1, 2, 3, 6, 8, 10]` 及 `all tests passed`。
