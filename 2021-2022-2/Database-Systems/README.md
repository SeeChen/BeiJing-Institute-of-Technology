# Database Systems / 数据库系统

[Year 2 · Term 2 / 大二下](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [From the ER diagram to a working SQLite database / 从手绘 ER 图到 SQLite 数据库](enrollment.sql) | SQL | Adaptation / 改编 |
| [Short answers, ER diagram and table definitions / 简答、手绘 ER 图与建表草稿](Reports/database-work.pdf) | PDF | Study copy / 公开副本 |
| [Run the queries and test the constraints / 执行查询并测试约束](verify.py) | Python | New material / 新编 |

Run `python verify.py`. It loads enrollment.sql into memory. The study schema stores each score on an enrollment. All rows are fictional.

运行 `python verify.py`，程序将 enrollment.sql 读入内存。学习版把成绩放在选课关系上。数据均为虚构。

## Course notes / 课程说明

The June notes cover normal forms, relational operations, transactions and logs.

## Review exercise / 复习练习

The relation R contains records A, B and C. The relation S contains B and C. Both relations have the same columns.

1. Find the intersection of R and S.
2. Remove the intersection from R.
3. Compare the result with the difference R − S.

Both calculations give A. A second topic in the notes is recovery after a transaction fails.

## 中文说明

六月的手写笔记涉及范式、关系运算、事务与日志。设同构关系 R 包含 A、B、C，S 包含 B、C。先求交集，再从 R 中去掉交集，剩下 A。直接求差集 R − S 也得到 A。笔记还涉及事务失败后的恢复。
