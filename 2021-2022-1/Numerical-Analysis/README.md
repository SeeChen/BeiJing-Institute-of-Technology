# Numerical Analysis / 数值分析

[Year 2 · Term 1 / 大二上](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Approximation and error bounds / 近似值与误差界](error-bounds.ipynb) | Jupyter | New material / 新编 |

Estimate √2 and compare two methods. Then test a numerical integral with a known value. The exercises use new examples. Open the notebook in Jupyter. Run each cell in order with Python 3.9 or later.

用两种方法估算 √2，再用已知精确值的积分检查数值误差。题目为新编。 用 Jupyter 打开笔记本，使用 Python 3.9 或更高版本按顺序运行。

## Course notes / 课程说明

The course used the third edition of *Numerical Analysis* (数值分析).

## Bisection / 二分法

For `f(x) = x² − 2`, the function values at 1 and 2 have opposite signs.

1. Calculate the midpoint of the interval.
2. Evaluate the function at the midpoint.
3. If the value is zero, stop.
4. Keep the half with opposite signs at its endpoints.

The first midpoint is 1.5. Its function value is 0.25. The next interval is [1, 1.5].

## 中文说明

原课程参考资料为《数值分析》第三版。对 `f(x) = x² − 2`，区间 [1, 2] 两端的函数值异号。中点为 1.5，函数值为 0.25。下一步保留 [1, 1.5]。若中点函数值为零，则停止。
