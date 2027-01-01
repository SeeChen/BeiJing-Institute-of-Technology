# Big Data Processing Technology / 大数据处理技术

[Year 3 · Term 2 / 大三下](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Build a distributed index on paper and in code / 从分区到倒排索引](partitioned-index.ipynb) | Jupyter | Adaptation / 改编 |

The example partitions four documents and replays one batch. All operations run in one Python process. Open the notebook in Jupyter. Run each cell in order with Python 3.9 or later.

示例将四篇文档分区，并重放一个批次。全部操作在同一个 Python 进程中完成。 用 Jupyter 打开笔记本，使用 Python 3.9 或更高版本按顺序运行。

## Course notes / 课程说明

The spring 2023 lecture set has an introduction and ten chapters. The table groups related chapters.

| Chapters / 章节 | Topic / 主题 | Review task / 复习任务 |
| --- | --- | --- |
| 0–1 | Course and data overview / 课程和大数据概述 | Describe the workload. / 描述工作负载。 |
| 2–4 | Hadoop, HDFS and HBase | Distinguish file storage from row access. / 区分文件存储和按行访问。 |
| 5–6 | MapReduce and Hadoop 2.0 | Follow one key through a job. / 跟踪同一个键的处理过程。 |
| 7–8 | NoSQL and Spark | Identify where the data resides. / 判断数据存放位置。 |
| 9–10 | Streams and graphs / 流与图 | Compare an event stream with a graph snapshot. / 比较事件流和图快照。 |

## Word count / 词频统计

Use the input `red blue red`. The map step emits three pairs. The reduce step gives `red = 2` and `blue = 1`.

2023 年春季资料包含导论和十章讲义。以 `red blue red` 为输入，映射阶段产生三个键值对。按键分组后分别求和，得到红色两次、蓝色一次。
