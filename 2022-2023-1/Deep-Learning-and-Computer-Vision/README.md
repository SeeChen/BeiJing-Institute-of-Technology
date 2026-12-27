# Deep Learning and Computer Vision / 深度学习与计算机视觉

[Year 3 · Term 1 / 大三上](../README.md) · [All terms / 全部学期](../../README.md)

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
