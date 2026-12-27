# Deep Learning and Computer Vision / 深度学习与计算机视觉

[Year 3 · Term 1 / 大三上](../README.md) · [All terms / 全部学期](../../README.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Measure the cost of a round trip / 计算往返映射的损失](cycle-loss.ipynb) | Jupyter | Adaptation / 改编 |
| [CycleGAN · ten archived Python modules and license / CycleGAN · 十个原存档 Python 模块及许可](CycleGAN/README.md) | Guide / 指南 | Study copy / 公开副本 |
| [Configuration values from the two notebooks / 两份笔记本中的原始配置](settings.csv) | CSV | Excerpt / 整理摘录 |

The two class notebooks use 40 and 5 epochs. The equation exercise uses their settings. The separate MIT example is a historical source snapshot. Its training pipeline requires the original runtime and datasets. Open the notebook in Jupyter. Run each cell in order with Python 3.9 or later.

两份课堂笔记本分别设置 40 和 5 轮。计算练习保留了这些参数。另附的 MIT 示例是历史源码，完整训练需要对应运行环境和数据集。 用 Jupyter 打开笔记本，使用 Python 3.9 或更高版本按顺序运行。

## Course notes / 课程说明

The local materials include a GAN presentation, papers and two sets of image translation experiments. The datasets and model checkpoints stay local.

## Follow an image through the model / 跟踪图像转换过程

The CycleGAN examples use two image domains. One set uses apples and oranges. Another set uses horses and zebras.

1. Select a source image from domain A.
2. Follow the mapping from A to B.
3. Follow the return mapping from B to A.
4. Compare the reconstructed image with the source.

The reconstruction comparison measures cycle consistency. A separate comparison tests whether the output resembles images from domain B.

## 中文说明

本地资料包括生成对抗网络汇报、论文与两组图像转换实验。数据集和模型检查点仅保留在本地。

CycleGAN 示例包含苹果与橙子、马与斑马两组图像域。沿 A → B → A 跟踪同一张图。将重建图与原图比较，可以检查循环一致性。还需单独判断中间结果是否符合 B 域的外观。
