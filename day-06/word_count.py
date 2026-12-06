"""Day 6: word count（字典统计词频）.

统计一段文本中每个单词出现的次数：统一小写、去掉标点后按空白切分，
用字典累加计数，最后按次数从高到低排序输出。
"""


def word_count(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for raw in text.split():
        word = "".join(ch.lower() for ch in raw if ch.isalnum())
        if not word:
            continue
        counts[word] = counts.get(word, 0) + 1
    return counts


def top_words(text: str, n: int = 3) -> list[tuple[str, int]]:
    counts = word_count(text)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:n]


if __name__ == "__main__":
    sample = "Hello hello world, hello Python. Python is fun and fun is Python."
    print(word_count(sample))
    print(top_words(sample, 3))


assert word_count("a a b") == {"a": 2, "b": 1}
assert word_count("Hello, hello! HELLO?") == {"hello": 3}
assert word_count("") == {}
assert word_count("one two three") == {"one": 1, "two": 1, "three": 1}
assert top_words("b a b a c", 2) == [("a", 2), ("b", 2)]
assert top_words("x y x", 5) == [("x", 2), ("y", 1)]
