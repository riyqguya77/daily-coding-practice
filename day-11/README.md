# Day 11：文件处理——文本文件统计

## 做法

用 `open(..., encoding="utf-8")` 逐行读取文件：每读一行行数 +1，`line.split()` 的长度累加为单词数，`len(line)` 累加为字符数（含换行符），最后返回 `{"lines": ..., "words": ..., "chars": ...}`。

## 运行

```bash
python3 day-11/file_stats.py
python3 day-11/file_stats.py day-11/sample.txt
```

默认统计自带的 `sample.txt`（3 行、18 词、100 字符），也可以在命令行传任意文本文件路径。内置的 `assert` 自测也会随运行一起执行，全部通过即无输出报错。
