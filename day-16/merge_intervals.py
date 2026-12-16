"""Day 16: merge overlapping intervals."""


def merge_intervals(intervals):
    """Return a new list with overlapping/touching intervals merged.

    Intervals are [start, end] pairs; input order does not matter and
    the input is not mutated.
    """
    if not intervals:
        return []
    ordered = sorted([list(pair) for pair in intervals], key=lambda p: p[0])
    merged = [ordered[0]]
    for start, end in ordered[1:]:
        last = merged[-1]
        if start <= last[1]:  # overlaps or touches the previous interval
            last[1] = max(last[1], end)
        else:
            merged.append([start, end])
    return merged


if __name__ == "__main__":
    assert merge_intervals([]) == []
    assert merge_intervals([[1, 3]]) == [[1, 3]]
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge_intervals([[8, 10], [1, 3], [2, 6]]) == [[1, 6], [8, 10]]  # unsorted input
    assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]  # touching intervals merge
    assert merge_intervals([[1, 10], [2, 3], [4, 5]]) == [[1, 10]]  # fully contained
    assert merge_intervals([[1, 2], [3, 4]]) == [[1, 2], [3, 4]]  # disjoint stays split
    print("merge_intervals: all tests passed")
    print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))
