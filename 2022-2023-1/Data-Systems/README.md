# Data Systems / 数据系统

[Year 3 · Term 1 / 大三上](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Revised notes from the four-model presentation / 四类数据模型演示摘记](nosql-notes.pdf) | PDF | Excerpt / 整理摘录 |
| [Four views of one catalog / 同一目录的四种表示](four-models.ipynb) | Jupyter | Adaptation / 改编 |

The presentation uses both column scans and column families. Read the distinction on the study sheet. The notebook illustrates a column scan. Open the notebook in Jupyter. Run each cell in order with Python 3.9 or later.

原演示同时讨论列扫描与列族。先看摘记中的区别，再用笔记本练习列扫描。 用 Jupyter 打开笔记本，使用 Python 3.9 或更高版本按顺序运行。

## Course notes / 课程说明

The original presentation compares four approaches. The library example below includes a wide-column query. The notebook also shows a column scan.

| Model / 模型 | Example query / 示例查询 |
| --- | --- |
| Key–value / 键值 | Find a book by its identifier. / 按编号查书。 |
| Document / 文档 | Read a book and its edition details. / 读取一本书及其版本信息。 |
| Wide-column / 宽列 | Retrieve the loans for a branch and a date range. / 按分馆和日期范围查询借阅记录。 |
| Graph / 图 | Find authors who share a coauthor. / 查找有共同合作者的作者。 |

## Review / 复习

Choose the most frequent query. Identify the key, fields or links that the query needs. Compare the number of records that each model must read.

原演示讨论四种组织方式。下表举出一个宽列查询，笔记本另行演示列扫描。先选最常用的查询，再列出查询依赖的键、字段或关系。比较各模型需要读取的记录数量。
