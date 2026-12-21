# Day 21: Trie（前缀树）

## 做法

1. 每个节点存 `children` 字典（字符 → 子节点）和 `is_end` 标记（是否为完整单词结尾）。
2. `insert(word)` 沿字符逐层建节点，末尾节点置 `is_end = True`，共享前缀只存一份。
3. `search(word)` 走到末尾还要看 `is_end`，所以前缀本身不算单词；`starts_with(prefix)` 只看路径是否存在。
4. `words_with_prefix(prefix)` 先走到前缀节点，再 DFS 收集所有 `is_end` 的路径，按字典序返回。

## 运行

```bash
python3 day-21/trie.py
```

输出 `['app', 'apple', 'application']` 及 `all tests passed`。
