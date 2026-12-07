"""Day 7: balanced parentheses（栈：括号匹配）.

用栈检查括号字符串是否合法：遇到左括号入栈，遇到右括号时
栈顶必须为对应的左括号并出栈；最后栈空即合法。
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(text: str) -> bool:
    stack: list[str] = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack.pop() != PAIRS[ch]:
                return False
    return not stack


if __name__ == "__main__":
    for sample in ["()", "([])", "{[()]}", "([)]", "(((", ")", ""]:
        print(f"{sample!r}: {is_balanced(sample)}")


assert is_balanced("()") is True
assert is_balanced("([])") is True
assert is_balanced("{[()]}") is True
assert is_balanced("") is True
assert is_balanced("([)]") is False
assert is_balanced("(((") is False
assert is_balanced(")") is False
assert is_balanced("(]") is False
assert is_balanced("a(b)c[d]") is True
assert is_balanced("a(b]c") is False
