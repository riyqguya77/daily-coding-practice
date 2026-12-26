# Day 26: DFS connected components（深度优先搜索连通分量）

## 做法

1. 用邻接表建无向图，每条边双向加入。
2. 依次扫描每个节点：未访问过的节点意味着一个新连通分量，计数加一。
3. 从该节点出发用显式栈做迭代 DFS，把整个分量标记为已访问，避免递归深度限制。
4. 时间复杂度 O(V + E)，空间复杂度 O(V + E)。

## 运行

```bash
python3 day-26/dfs_components.py
```

输出 `2` 及 `all tests passed`。
