# Machine Learning Labs / 机器学习实验

[Year 3 · Term 1 / 大三上](../README.md) · [All terms / 全部学期](../../README.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Three prediction tasks / 三种预测任务](three-labs.ipynb) | Jupyter | Adaptation / 改编 |
| [Node classification with a GCN / 图卷积网络节点分类报告](Reports/graph-convolution.pdf) | PDF | Study copy / 公开副本 |
| [Image classification with TensorFlow / TensorFlow 图像分类报告](Reports/image-classification.pdf) | PDF | Study copy / 公开副本 |
| [Read two training curves / 读懂两组训练曲线](training-curves.pdf) | PDF | Adaptation / 改编 |
| [GCN loss at all 75 epochs / 图卷积网络 75 轮损失记录](gcn-history.csv) | CSV | Excerpt / 整理摘录 |
| [CIFAR-10 training and validation metrics / CIFAR-10 训练与验证指标](image-history.csv) | CSV | Excerpt / 整理摘录 |

The study notebook uses small inputs for three tasks. In the original GCN code, 34 node IDs map to five-dimensional features. The two graph layers use dimensions 5 → 5 → 2. Open the notebook in Jupyter. Run each cell in order with Python 3.9 or later.

学习笔记本以小样例讲解三项任务。原 GCN 代码将 34 个节点编号映射为五维特征，图卷积层维度依次为 5 → 5 → 2。用 Jupyter 打开笔记本，使用 Python 3.9 或更高版本按顺序运行。

## Read the experiment logs / 解读实验记录

Open `training-curves.pdf` with the two CSV files. Each file uses the epoch numbers and four decimal places from the original output. The charts show recorded values. The change to the training loop is a suggested exercise.

请对照两份 CSV 阅读 `training-curves.pdf`。轮次编号沿用原始输出，指标保留原来的四位小数。图表展示原始记录，训练循环的修改供复现实验时练习。

- **GCN** · Epochs 0 to 74 all show a loss of `0.7322`. The saved loop omits the backward pass. Check the gradients before the optimizer updates the parameters.
- **CIFAR-10** · At epoch 10, training accuracy was 76.46%. Validation accuracy was 70.90%. The notebook used the test images for validation and used them again for the final evaluation.

- **图卷积网络** · 第 0 到 74 轮的损失都显示为 `0.7322`。原循环缺少反向传播步骤。请在优化器更新参数前检查梯度。
- **图像分类** · 第 10 轮训练准确率为 76.46%，验证准确率为 70.90%。原笔记本在训练期间使用测试图像做验证，最终评估又使用了同一批图像。

## Course notes / 课程说明

The archive covers three main experiments. They use different types of input and different prediction targets.

| Lab / 实验 | Input / 输入 | Target / 目标 |
| --- | --- | --- |
| TensorFlow | Image pixels / 像素 | Image class / 图像类别 |
| GCN | Club members and links / 俱乐部成员及关系 | Node class / 节点类别 |
| NeuralCF | Ratings / 评分 | User preference / 用户偏好 |

## Compare the tasks / 比较任务

For each task, identify one training example. Check which labels the model can use during training. Record how the experiment selects test cases.

本地三项实验分别涉及图像分类、图卷积与神经协同过滤。请找出每项实验的训练样本单位，确认训练阶段能使用哪些标签，再记录测试集的划分方法。公开练习以虚构评分替代原始数据，笔记本不带旧输出。
