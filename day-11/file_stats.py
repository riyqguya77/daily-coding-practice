"""Day 11: file stats（文件处理：文本文件统计）.

像 Unix 的 wc 一样统计文本文件：行数、单词数、字符数。
逐行读取文件，行数按换行计，单词按空白切分，字符按原样计。
"""


def file_stats(path: str) -> dict[str, int]:
    lines = words = chars = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            lines += 1
            words += len(line.split())
            chars += len(line)
    return {"lines": lines, "words": words, "chars": chars}


if __name__ == "__main__":
    import sys

    target = sys.argv[1] if len(sys.argv) > 1 else "day-11/sample.txt"
    stats = file_stats(target)
    print(f"{target}: {stats['lines']} lines, {stats['words']} words, "
          f"{stats['chars']} chars")


assert file_stats("day-11/sample.txt") == {"lines": 3, "words": 18, "chars": 100}
