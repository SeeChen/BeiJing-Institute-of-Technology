# Lab 1. Quicksort / 实验 1 程序设计语言认知实验

[Compiler labs / 编译原理实验](../README.md)

| Language / 语言 | Entry file / 入口文件 |
| --- | --- |
| Assembly / 汇编 | [main.asm](Assembly/src/main.asm) |
| C++ | [main.cpp](C++/src/main.cpp) |
| Haskell | [main.hs](Haskell/src/main.hs) |
| Java | [Main.java](Java/src/Main.java) |
| Python | [main.py](Python/src/main.py) |

## Compare the results / 比较结果

The report describes 100 runs with 100,000 distinct integers per run. The implementations generate their own input.
The Haskell program binds a result without forcing evaluation before the second clock reading. This can exclude the sort from the measurement.

1. Give each implementation the same input.
2. Check the output against a sorted reference.
3. Make sure that the sort finishes before the final clock reading.
4. Convert each result to milliseconds.

The public notes omit the original report cover, screenshots and local build paths.

原报告的实验设计为每轮排序十万个互不重复的整数，共一百轮。各实现自行生成输入。Haskell 版本在第二次读时钟前没有强制求值，计时可能未包含排序过程。

复测时请统一输入，核对排序结果，确认排序完成后再结束计时，最后把结果统一换算为毫秒。公开笔记省略了原报告封面、截图和本机构建路径。
