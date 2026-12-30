"""Day 30: Backtracking permutations.

Build each permutation one element at a time: choose an unused
element, recurse, then undo the choice (backtrack). For n distinct
elements there are n! permutations; O(n * n!) time to list them all.
"""


def permutations(items):
    result = []
    used = [False] * len(items)
    path = []

    def backtrack():
        if len(path) == len(items):
            result.append(list(path))
            return
        for i, item in enumerate(items):
            if used[i]:
                continue
            used[i] = True
            path.append(item)
            backtrack()
            path.pop()
            used[i] = False

    backtrack()
    return result


if __name__ == "__main__":
    print(permutations([1, 2, 3]))
    assert permutations([1, 2, 3]) == [
        [1, 2, 3], [1, 3, 2], [2, 1, 3],
        [2, 3, 1], [3, 1, 2], [3, 2, 1],
    ]
    assert permutations([]) == [[]]
    assert permutations([7]) == [[7]]
    assert len(permutations([1, 2, 3, 4])) == 24
    print("all tests passed")
