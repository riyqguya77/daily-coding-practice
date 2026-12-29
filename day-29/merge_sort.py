"""Day 29: Merge sort.

Divide the list in half, sort each half recursively, then merge the
two sorted halves. Stable sort: O(n log n) time in all cases,
O(n) extra space.
"""


def merge_sort(items):
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left, right = merge_sort(items[:mid]), merge_sort(items[mid:])
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:  # <= keeps the sort stable
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    return merged + left[i:] + right[j:]


if __name__ == "__main__":
    print(merge_sort([5, 2, 9, 1, 7, 3]))  # [1, 2, 3, 5, 7, 9]
    assert merge_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]
    assert merge_sort([3, 3, 1, 2]) == [1, 2, 3, 3]
    assert merge_sort([9, 8, 7, 6]) == [6, 7, 8, 9]
    print("all tests passed")
