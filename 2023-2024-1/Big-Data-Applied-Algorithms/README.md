# Big Data Applied Algorithms / 大数据应用算法

[Year 4 · Term 1 / 大四上](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Summaries, sampling and graph distances / 流摘要、抽样与图距离](streams-and-graphs.ipynb) | Jupyter | Adaptation / 改编 |

Follow the five sections in lecture order. Check the exact sampling probabilities before you change the directed graph. Open the notebook in Jupyter. Run each cell in order with Python 3.9 or later.

按讲次完成五节实验。核算抽样概率，再改变有向图的边。 用 Jupyter 打开笔记本，使用 Python 3.9 或更高版本按顺序运行。

## Course notes / 课程说明

The archive contains five lecture files dated October and November 2023. This index follows the lecture numbers.

| Lecture / 讲次 | Focus / 主题 | Review question / 复习问题 |
| --- | --- | --- |
| 1 | Key–value data and summaries / 键值数据与摘要 | What does one key represent? / 一个键表示什么？ |
| 2 | Uniform sampling and estimates / 均匀抽样与估计 | Which items have equal inclusion probabilities? / 哪些元素的入样概率相同？ |
| 3 | Weighted sampling / 加权抽样 | How does weight affect selection? / 权重如何影响选择？ |
| 4 | Large graphs / 大规模图 | Which edges can you process independently? / 哪些边可以独立处理？ |
| 5 | Reachability and distance / 可达性与距离 | How does direction affect a path? / 方向如何影响路径？ |

## Sampling example / 抽样示例

Three items have weights 1, 2 and 7. A uniform draw gives each item probability 1/3.
A single draw in proportion to weight gives probabilities 0.1, 0.2 and 0.7.

三个对象的权重为 1、2、7。均匀抽取一次时，每个对象入样的概率均为 1/3。按权重比例抽取一次时，概率依次为 0.1、0.2 和 0.7。

## Graph example / 图示例

The graph has two directed edges, A → B and B → C. From A, both B and C are reachable.
The shortest path from A to C has two edges. There is no path from C to A.

图中有两条有向边 A → B、B → C。从 A 可以到达 B 和 C。A 到 C 的最短路径包含两条边。从 C 无法返回 A。
