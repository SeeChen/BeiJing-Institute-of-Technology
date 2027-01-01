# Linear Algebra / 线性代数

[Year 1 · Term 1 / 大一上](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Check a matrix inverse with exact arithmetic / 用精确分数核对逆矩阵](inverse.ipynb) | Jupyter | Adaptation / 改编 |
| [Systems, orthogonal bases and eigenvectors / 方程组、正交基与特征向量](matrices.md) | Guide / 指南 | Adaptation / 改编 |
| [Verify the three worked exercises / 精确验算三组例题](check_matrices.py) | Python | New material / 新编 |

The notebook uses a matrix from the 22 October 2020 assignment. Check both products after elimination. Open the notebook in Jupyter. Run each cell in order with Python 3.9 or later.

笔记本采用 2020 年 10 月 22 日作业中的矩阵。消元后按两个顺序验算乘积。 用 Jupyter 打开笔记本，使用 Python 3.9 或更高版本按顺序运行。

Run `python check_matrices.py` in this folder. The script uses fractions to check the results. You can run it without Jupyter.

在本目录运行 `python check_matrices.py`。程序使用分数核对结果，无需安装 Jupyter。

## Course notes / 课程说明

The [book folder](书籍/) contains *Linear Algebra with Applications* (9th edition) and a [Chinese textbook](书籍/线性代数.pdf).

## Check a solution / 验算线性方程组

1. Solve `x + y = 5` and `2x − y = 1` by elimination.
2. Substitute the values into both equations.
3. Compare your result with `x = 2, y = 3`.

The original set included seven PDF assignments and four images from September 2020 to January 2021.

## 中文说明

[教材目录](书籍/)收录《Linear Algebra with Applications》第九版和[中文教材](书籍/线性代数.pdf)。原作业集含七份 PDF 和四张作业图片，日期为 2020 年 9 月至 2021 年 1 月。

用消元法解方程组 `x + y = 5`、`2x − y = 1`。将解代回两个方程，核对结果是否为 `x = 2, y = 3`。
