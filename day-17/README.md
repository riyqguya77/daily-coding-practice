# Day 17: Dijkstra Shortest Path（Dijkstra 最短路径）

## 做法

1. 用最小堆（优先队列）保存候选节点，堆顶始终是当前距离最小的节点。
2. 弹出节点时若距离大于已记录的最短距离，说明是过期条目，跳过。
3. 遍历邻居：若经过当前节点的路径更短，就更新距离并入堆。
4. 边权必须非负。时间复杂度 O((V+E) log V)，空间复杂度 O(V)。

## 运行

```bash
python3 day-17/dijkstra.py
```

输出 `4`（A -> B -> C -> D 的最短距离）及 `all tests passed`。
