# Day 25: LRU cache（最近最少使用缓存）

## 做法

1. 用 `OrderedDict` 保存键值对，顺序即使用顺序：队尾是最近使用的，队首是最久未用的。
2. `get` 命中时 `move_to_end` 把该键移到队尾；未命中返回 `-1`。
3. `put` 写入或更新后同样移到队尾；超过容量时 `popitem(last=False)` 淘汰队首。
4. 所有操作均为 O(1)。

## 运行

```bash
python3 day-25/lru_cache.py
```

输出 `10` 及 `all tests passed`。
