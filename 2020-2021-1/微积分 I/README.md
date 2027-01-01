# Calculus I / 微积分 I

[Year 1 · Term 1 / 大一上](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Midterm calculations in the original handwriting / 期中手写解答](Reports/midterm-work.pdf) | PDF | Study copy / 公开副本 |
| [Read the handwritten solutions · three calculations / 手写解答导读 · 三个算例](midterm-checks.pdf) | PDF | Adaptation / 改编 |
| [Five limits from the autumn exercises / 秋季作业的五个极限与解法](limits.md) | Guide / 指南 | Adaptation / 改编 |
| [Check the sequence, sums and limits / 验算数列、求和与极限](check_limits.py) | Python | New material / 新编 |

Read the scanned calculations first. Use the second file to check the cancellations on each sheet. These are student solutions.

先看手写解答，再用第二份文件核对每页的相消步骤。原稿为学生作答。

Run `python check_limits.py` in this folder. Compare direct subtraction with the equivalent formulas in exercises 3 and 4.

在本目录运行 `python check_limits.py`。比较第 3、4 题中直接相减和等价变形后的计算结果。

## Course notes / 课程说明

The autumn notes cover sequences and limits. The [reference folder](书籍/) contains *Ordinary Differential Equations* by V. I. Arnold.

## Check a limit / 验证极限

For the sequence `1/n`, find a positive integer N such that `1/n < ε` for all integers n greater than N.

1. Set ε to 0.01.
2. Use N = 100.
3. Check the first permitted value, n = 101.

The inequality holds because `1/101 < 0.01`. Each later term is smaller.

## 中文说明

秋季资料包含数列与极限。[参考书目录](书籍/)收录 V. I. Arnold 的《常微分方程》。

以数列 `1/n` 为例，取 ε = 0.01、N = 100。第一个满足 n > N 的整数是 101。此时 `1/101 < 0.01`，且后续各项更小。
