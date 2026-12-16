# Day 16: Merge Intervals（区间合并）

## 做法

1. 先按区间起点从小到大排序（复制一份，不改动原输入）。
2. 依次扫描：若当前区间起点 `<=` 上一个合并区间的终点，说明重叠或相接，
   把终点扩展为两者终点的较大值；否则把当前区间作为新的合并区间加入结果。
3. 时间复杂度 O(n log n)（主要来自排序），空间复杂度 O(n)。

## 运行

```bash
python3 day-16/merge_intervals.py
```

输出 `merge_intervals: all tests passed` 及一个合并示例。
