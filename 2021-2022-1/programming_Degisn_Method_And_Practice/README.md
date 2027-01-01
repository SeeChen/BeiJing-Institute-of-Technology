# Programming Methods and Practice / 程序设计方法与实践

[Year 2 · Term 1 / 大二上](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Compare DFS and BFS on the two original examples / 用原样例比较深度优先和广度优先搜索](search.cpp) | C++ | Adaptation / 改编 |
| [Graph input · ten edges from exercise 1003 / 练习 1003 的十条边](graph.txt) | TXT | Excerpt / 整理摘录 |
| [Maze input from exercise 1004 / 练习 1004 的迷宫输入](maze.txt) | TXT | Excerpt / 整理摘录 |
| [Exercises 1001 and 1002 · two ways to store edges / 练习 1001 与 1002 的两种存边方式](adjacency.cpp) | C++ | Adaptation / 改编 |
| [Seven weighted edges from exercise 1002 / 练习 1002 的七条带权边](weighted.txt) | TXT | Excerpt / 整理摘录 |

Exercise 1003 lists ten edges. Its comment gives a count of eleven. The public input uses the ten listed edges. Compile with `g++ -std=c++11 search.cpp -o search`. Run `./search` in this folder. Expect distances 4 and 9.

练习 1003 的注释写了 11 条边，实际列出 10 条。公开输入采用实际列出的 10 条。在本目录执行 `g++ -std=c++11 search.cpp -o search` 和 `./search`。两题距离分别为 4 和 9。

## Compare two edge lists / 比较两种邻接表

1. Compile `g++ -std=c++11 adjacency.cpp -o adjacency`. Run `./adjacency` in this folder.
2. Read each pair as `(neighbor, weight)`. Exercise 1001 stores each edge in both directions. It keeps parallel edges.
3. Exercise 1002 stores only the input direction. It puts each new edge first. For vertex 0, it lists `(2,3)` before `(1,2)`.
4. Check the last line. It must show `1001: 14 | 1002: 7`.

1. 在本目录运行 `g++ -std=c++11 adjacency.cpp -o adjacency`，再运行 `./adjacency`。
2. 每对数字表示 `(相邻顶点, 权重)`。练习 1001 为每条边存入两个方向，保留重边。
3. 练习 1002 只存输入方向。每次把新边插到表头。顶点 0 的 `(2,3)` 会排在 `(1,2)` 之前。
4. 核对最后一行是否为 `1001: 14 | 1002: 7`。

## Course notes / 课程说明

The [2021 short term exercises](Code/) use the original problem numbers. Select a C or C++ file by number or title. Some problems have similar titles.

## 中文说明

[2021 年小学期练习](Code/)沿用原题号。按题号或标题选择 C 或 C++ 文件。部分题目名称相近。

<a id="description"></a>

## Test results / 评测标记

| Original result / 原始标记 | Meaning / 含义 |
| --- | --- |
| None / 无标记 | The judge accepted the answer. / 评测通过。 |
| WA | The answer was incorrect. / 答案错误。 |
| TLE | The program exceeded the time limit. / 运行超时。 |
| `--no tested--` | The author did not test the code. / 作者未测试代码。 |
| `--NO CODE--` | The archive has no solution. / 暂无解答。 |

[Original repository / 原仓库](https://github.com/SeeChen/programming_Degisn_Method_And_Practice) · [Original issues / 原问题记录](https://github.com/SeeChen/programming_Degisn_Method_And_Practice/issues)

[Course license / 课程许可](LICENSE)
