"""Day 25: LRU cache.

Fixed-capacity cache that evicts the least recently used entry.
OrderedDict keeps keys in use order: move_to_end on every access,
popitem(last=False) evicts the oldest. All operations are O(1).
"""

from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)  # now most recently used
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)  # evict least recently used


if __name__ == "__main__":
    cache = LRUCache(2)
    cache.put(1, 10)
    cache.put(2, 20)
    print(cache.get(1))  # 10, and 1 becomes most recently used
    cache.put(3, 30)  # evicts 2, the least recently used
    assert cache.get(2) == -1
    assert cache.get(3) == 30
    cache.put(1, 11)  # update in place, no eviction
    assert cache.get(1) == 11
    assert cache.get(3) == 30
    assert LRUCache(1).get(99) == -1
    print("all tests passed")
