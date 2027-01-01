# Deep Learning and Computer Vision / 深度学习与计算机视觉

[Year 3 · Term 1 / 大三上](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Measure the cost of a round trip / 计算往返映射的损失](cycle-loss.ipynb) | Jupyter | Adaptation / 改编 |
| [CycleGAN · ten archived Python modules and license / CycleGAN · 十个原存档 Python 模块及许可](CycleGAN/README.md) | Guide / 指南 | Study copy / 公开副本 |
| [Configuration values from the two notebooks / 两份笔记本中的原始配置](settings.csv) | CSV | Excerpt / 整理摘录 |
| [Check for images in both training and test sets / 核对训练集与测试集的重复图像](check_splits.py) | Python | Adaptation / 改编 |
| [File counts and counts of distinct JPEG contents / JPEG 文件数与按内容去重后的数量](image-counts.csv) | CSV | Excerpt / 整理摘录 |

The two class notebooks use 40 and 5 epochs. The equation exercise uses their settings. The separate MIT example is a historical source snapshot. Its training pipeline requires the original runtime and datasets. Open the notebook in Jupyter. Run each cell in order with Python 3.9 or later.

两份课堂笔记本分别设置 40 和 5 轮。计算练习保留了这些参数。另附的 MIT 示例是历史源码，完整训练需要对应运行环境和数据集。 用 Jupyter 打开笔记本，使用 Python 3.9 或更高版本按顺序运行。

## Check the test split / 检查测试集划分

Run `python check_splits.py`. It compares artificial byte strings and then checks the totals in the CSV. The original comparison used the SHA-256 digest of each JPEG file. It did not compare file names or visual similarity.

| Group / 组 | Training files / 训练文件 | Distinct training contents / 训练集去重后 | Test files / 测试文件 | Also in training / 与训练集相同 | Test only / 仅测试集 |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 995 | 989 | 266 | 3 | 263 |
| B | 1,019 | 1,017 | 248 | 3 | 245 |

The two test sets have 514 files. Six match training files exactly. For a new evaluation, group identical files before you split the data. A resized copy can have a different digest.

The last two CSV rows describe a separate set of 20,000 images. An empty overlap field means that the folder had no train/test split.

运行 `python check_splits.py`。程序先比较虚构的字节串，再核对 CSV 汇总值。原统计按 JPEG 文件的 SHA-256 校验值比较字节内容，不比较文件名或画面相似度。

两组测试集共 514 个文件，其中 6 个与训练文件完全相同。重新评估时，先把内容相同的文件归为一组，再划分数据。改变图像尺寸后，校验值可能不同。

CSV 最后两行是另一组 20,000 张图像。交叠数量留空表示原目录没有划分训练集和测试集。

## Course notes / 课程说明

The original experiments used two collections of images. The study files include settings and counts. They exclude the datasets and model checkpoints.

## Follow an image through the model / 跟踪图像转换过程

The CycleGAN examples use two image domains. One set uses apples and oranges. Another set uses horses and zebras.

1. Select a source image from domain A.
2. Follow the mapping from A to B.
3. Follow the return mapping from B to A.
4. Compare the reconstructed image with the source.

The reconstruction comparison measures cycle consistency. A separate comparison tests whether the output resembles images from domain B.

## 中文说明

原实验用了两组图像。学习版保留参数与汇总统计，不含原始数据集和模型检查点。

CycleGAN 示例包含苹果与橙子、马与斑马两组图像域。沿 A → B → A 跟踪同一张图。将重建图与原图比较，可以检查循环一致性。还需单独判断中间结果是否符合 B 域的外观。
