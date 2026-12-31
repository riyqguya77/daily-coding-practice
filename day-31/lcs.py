"""Day 31: Longest common subsequence (dynamic programming).

dp[i][j] is the LCS length of a[:i] and b[:j]. Matching characters
extend the diagonal; otherwise take the better of skipping one
character from either string. O(len(a) * len(b)) time and space.
"""


def lcs_length(a, b):
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i, ca in enumerate(a, 1):
        for j, cb in enumerate(b, 1):
            if ca == cb:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[len(a)][len(b)]


if __name__ == "__main__":
    print(lcs_length("abcde", "ace"))  # 3
    assert lcs_length("abcde", "ace") == 3
    assert lcs_length("abc", "abc") == 3
    assert lcs_length("abc", "def") == 0
    assert lcs_length("", "abc") == 0
    assert lcs_length("AGGTAB", "GXTXAYB") == 4  # GTAB
    print("all tests passed")
