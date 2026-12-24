# Day 24: Topological sort（拓扑排序）

## 做法

1. 边 `(before, after)` 表示 before 必须排在 after 前面；统计每个节点的入度。
2. Kahn 算法：反复取出入度为 0 的节点放入结果，并把其后继的入度减一；新变为 0 的节点入队。
3. 若结果长度小于节点数，说明剩余节点互相等待，图中存在环，返回 `None`。

## 运行

```bash
python3 day-24/topological_sort.py
```

输出 `[0, 1, 2, 3]` 及 `all tests passed`。
