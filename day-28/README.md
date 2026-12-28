# Day 28: Binary tree traversal（二叉树遍历）

## 做法

1. 中序遍历用显式栈迭代实现：沿左子树一路压栈，弹出访问，再转向右子树，避免递归深度限制。
2. 层序遍历用队列（BFS）：逐层弹出节点并把左右孩子入队。
3. 两种遍历每个节点只访问一次，时间复杂度 O(n)，最坏空间 O(n)。

## 运行

```bash
python3 day-28/tree_traversal.py
```

输出 `[1, 2, 3, 4, 5, 6, 7]` 及 `all tests passed`。
