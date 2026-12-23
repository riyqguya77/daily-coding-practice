# Day 23: Union-Find（并查集）

## 做法

1. 每个元素初始自成一组，`parent[i] = i`。
2. `find(x)` 沿 parent 链找到根，并做路径压缩：把沿途节点直接指向根，下次查找近乎 O(1)。
3. `union(a, b)` 把小树挂到大树下（按 size 合并），保持树矮；已同组时返回 `False`。
4. `connected(a, b)` 比较两者的根是否相同；`groups` 记录当前组数。

## 运行

```bash
python3 day-23/union_find.py
```

输出 `3`（{0,1,2}、{3,4}、{5} 三组）及 `all tests passed`。
