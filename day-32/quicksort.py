"""Day 32: Quicksort (divide and conquer).

Pick the middle element as pivot, partition into smaller / equal /
larger, and recurse on the two sides. Average O(n log n) time,
O(n) extra space in this simple version.
"""


def quicksort(values):
    if len(values) <= 1:
        return list(values)
    pivot = values[len(values) // 2]
    smaller = [v for v in values if v < pivot]
    equal = [v for v in values if v == pivot]
    larger = [v for v in values if v > pivot]
    return quicksort(smaller) + equal + quicksort(larger)


if __name__ == "__main__":
    print(quicksort([3, 6, 8, 10, 1, 2, 1]))  # [1, 1, 2, 3, 6, 8, 10]
    assert quicksort([3, 6, 8, 10, 1, 2, 1]) == [1, 1, 2, 3, 6, 8, 10]
    assert quicksort([]) == []
    assert quicksort([5]) == [5]
    assert quicksort([9, 7, 5, 3, 1]) == [1, 3, 5, 7, 9]
    assert quicksort([2, 2, 2]) == [2, 2, 2]
    print("all tests passed")
