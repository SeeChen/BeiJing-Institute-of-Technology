# Digital Image Processing / 数字图像处理

[Year 3 · Term 1 / 大三上](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Image lab notes · two problems in the archived code / 图像实验笔记 · 原代码中的两个问题](lab-notes.pdf) | PDF | Adaptation / 改编 |
| [Compare the saved data split with the example rule / 比较原数据清单与示例划分规则](check_partitions.py) | Python | Adaptation / 改编 |

The original reports describe a color display problem and a shift in the reconstructed image. Use the examples below to check both explanations.

原实验报告记录显示颜色异常与图像还原偏移。阅读笔记后用下方程序核对原因。

## Reconcile the split counts / 核对划分数量

Run `python check_partitions.py`. It uses small sets of invented identifiers to test for missing entries and overlap.

The original lists contained 205 training entries, 87 validation entries and 72 test entries. The three sets had no shared identifiers. Together they covered all 364 annotation identifiers. The combined training and validation list contained 292 entries. Count these only once.

The example script first selects 90% of the total. It then selects 80% of that group for training. It rounds up at each step. This gives 263 training, 65 validation and 36 test entries. A change in random order alone cannot explain the difference in counts.

运行 `python check_partitions.py`。程序用虚构编号演示如何检查遗漏和集合交叠。

原清单含训练 205 条、验证 87 条、测试 72 条。三组编号互不重复，合计覆盖全部 364 个标注编号。训练与验证合并清单的 292 条已经计入总数，无需再次相加。

示例脚本先取总数的 90%，再取其中的 80% 用于训练。每步都向上取整，结果为训练 263 条、验证 65 条、测试 36 条。只改变随机顺序无法解释数量差异。

## Course notes / 课程说明

The public programs use small arrays in place of the original photographs. They require Python 3 and NumPy 1.17 or later.

| Lab / 实验 | Program / 程序 | Check / 检查 |
| --- | --- | --- |
| 2 | [Histogram equalization / 直方图均衡化](histogram.py) | The maximum value stays at 200. / 最大值仍为 200。 |
| 3 | [RGB segmentation / 彩色图像分割](segmentation.py) | The six pixels form two color groups. / 六个像素分为两组。 |

## Run the examples / 运行示例

1. Open a terminal in this folder.
2. Run `python histogram.py`.
3. Run `python segmentation.py`.

Lab 2 maps the cumulative distribution to the original intensity range.
Lab 3 uses k-means. The study version uses the input dimensions and a fixed random seed. It keeps the previous center of an empty group.

公开程序使用小数组代替原照片。请使用 Python 3 和 NumPy 1.17 或更高版本。在本目录按上面的顺序运行程序。

实验二把累积分布映射到原灰度范围。实验三使用 K 均值算法。学习版从输入读取尺寸并固定随机种子。某组为空时，程序保留该组原来的中心。
