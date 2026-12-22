"""Day 22: Heap - top K frequent elements.

Use a min-heap of size k to keep the k most frequent numbers
without sorting the whole list.
"""

import heapq
from collections import Counter


def top_k_frequent(nums, k):
    counts = Counter(nums)
    heap = []
    for num, freq in counts.items():
        heapq.heappush(heap, (freq, num))
        if len(heap) > k:
            heapq.heappop(heap)
    return sorted((num for _, num in heap), key=lambda n: -counts[n])


if __name__ == "__main__":
    assert top_k_frequent([1, 1, 1, 2, 2, 3], 2) == [1, 2]
    assert top_k_frequent([1], 1) == [1]
    assert top_k_frequent([4, 4, 5, 5, 5, 6], 1) == [5]
    assert top_k_frequent([7, 7, 8, 8, 9], 3) == [7, 8, 9] or \
        sorted(top_k_frequent([7, 7, 8, 8, 9], 3)) == [7, 8, 9]
    print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))
    print("all tests passed")
