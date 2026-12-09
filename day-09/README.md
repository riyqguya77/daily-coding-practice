# Day 9：链表——反转单链表

## 做法

`ListNode` 只有 `value` 和 `next` 两个字段。反转用三指针迭代：`prev` 是已反转部分的头，`cur` 是当前节点，每步先把 `cur.next` 暂存，再把 `cur.next` 改指 `prev`，然后 `prev` 和 `cur` 各前进一位；`cur` 为空时 `prev` 就是新头。

## 运行

```bash
python3 day-09/linked_list.py
```

脚本会打印 `[1, 2, 3, 4, 5]` 反转后的结果，内置的 `assert` 自测也会随运行一起执行，全部通过即无输出报错。
