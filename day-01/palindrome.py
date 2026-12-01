"""Day 1: 回文判断 palindrome check.

判断一个字符串去掉非字母数字、忽略大小写后，正读反读是否相同。
"""


def is_palindrome(text: str) -> bool:
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    examples = ["racecar", "A man, a plan, a canal: Panama", "hello", " level ", "12321"]
    for example in examples:
        print(f"{example!r}: {is_palindrome(example)}")


assert is_palindrome("racecar") is True
assert is_palindrome("A man, a plan, a canal: Panama") is True
assert is_palindrome("hello") is False
assert is_palindrome("") is True
assert is_palindrome("12321") is True
assert is_palindrome("No 'x' in Nixon") is True
