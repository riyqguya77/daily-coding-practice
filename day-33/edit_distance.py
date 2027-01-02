"""Day 33: Edit distance (Levenshtein, dynamic programming).

dp[i][j] is the fewest insert / delete / replace operations turning
a[:i] into b[:j]. O(len(a) * len(b)) time and space.
"""


def edit_distance(a, b):
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        dp[i][0] = i
    for j in range(len(b) + 1):
        dp[0][j] = j
    for i, ca in enumerate(a, 1):
        for j, cb in enumerate(b, 1):
            cost = 0 if ca == cb else 1
            dp[i][j] = min(dp[i - 1][j] + 1, dp[i][j - 1] + 1, dp[i - 1][j - 1] + cost)
    return dp[len(a)][len(b)]


if __name__ == "__main__":
    print(edit_distance("kitten", "sitting"))  # 3
    assert edit_distance("kitten", "sitting") == 3
    assert edit_distance("abc", "abc") == 0
    assert edit_distance("", "abc") == 3
    assert edit_distance("flaw", "lawn") == 2
    print("all tests passed")
