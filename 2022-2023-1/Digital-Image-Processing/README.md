# Digital Image Processing / 数字图像处理

[Year 3 · Term 1 / 大三上](../README.md) · [All terms / 全部学期](../../README.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Image lab notes · two problems in the archived code / 图像实验笔记 · 原代码中的两个问题](lab-notes.pdf) | PDF | Adaptation / 改编 |

The original reports describe a color display problem and a shift in the reconstructed image. Use the examples below to check both explanations.

原实验报告记录显示颜色异常与图像还原偏移。阅读笔记后用下方程序核对原因。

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
