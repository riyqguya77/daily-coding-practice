"""Day 13: longest unique substring（滑动窗口：最长无重复字符子串）.

给定一个字符串，找出其中不含重复字符的最长子串的长度。
用滑动窗口维护当前无重复的区间 [left, right]，并用字典记录
每个字符最近一次出现的位置；遇到重复字符时，把 left 直接
跳到上次出现位置的下一位，避免逐个收缩窗口。
"""


def longest_unique_substring(s: str) -> tuple[int, str]:
    """返回 (最长无重复子串的长度, 该子串本身)。"""
    last_seen: dict[str, int] = {}
    left = 0
    best_len = 0
    best_start = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        if right - left + 1 > best_len:
            best_len = right - left + 1
            best_start = left
    return best_len, s[best_start : best_start + best_len]


if __name__ == "__main__":
    length, substring = longest_unique_substring("abcabcbb")
    print(f"length: {length}")
    print(f"substring: {substring}")


assert longest_unique_substring("abcabcbb") == (3, "abc")
assert longest_unique_substring("bbbbb") == (1, "b")
assert longest_unique_substring("pwwkew") == (3, "wke")
assert longest_unique_substring("") == (0, "")
assert longest_unique_substring("abcdef") == (6, "abcdef")
assert longest_unique_substring("abba") == (2, "ab")
