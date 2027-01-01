# Machine Learning Labs / 机器学习实验

[Year 3 · Term 1 / 大三上](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Three prediction tasks / 三种预测任务](three-labs.ipynb) | Jupyter | Adaptation / 改编 |
| [Node classification with a GCN / 图卷积网络节点分类报告](Reports/graph-convolution.pdf) | PDF | Study copy / 公开副本 |
| [Image classification with TensorFlow / TensorFlow 图像分类报告](Reports/image-classification.pdf) | PDF | Study copy / 公开副本 |
| [Read two training curves / 读懂两组训练曲线](training-curves.pdf) | PDF | Adaptation / 改编 |
| [GCN loss at all 75 epochs / 图卷积网络 75 轮损失记录](gcn-history.csv) | CSV | Excerpt / 整理摘录 |
| [CIFAR-10 training and validation metrics / CIFAR-10 训练与验证指标](image-history.csv) | CSV | Excerpt / 整理摘录 |
| [Check grouping at a change of user / 检查用户切换时的分组逻辑](check_ratings.py) | Python | Adaptation / 改编 |
| [Rating counts before and after the original import / 原读入逻辑处理前后的评分数量](ratings-summary.csv) | CSV | Excerpt / 整理摘录 |

The study notebook uses small inputs for three tasks. In the original GCN code, 34 node IDs map to five-dimensional features. The two graph layers use dimensions 5 → 5 → 2. Open the notebook in Jupyter. Run each cell in order with Python 3.9 or later.

学习笔记本以小样例讲解三项任务。原 GCN 代码将 34 个节点编号映射为五维特征，图卷积层维度依次为 5 → 5 → 2。用 Jupyter 打开笔记本，使用 Python 3.9 或更高版本按顺序运行。

## Read the experiment logs / 解读实验记录

Open `training-curves.pdf` with the two CSV files. Each file uses the epoch numbers and four decimal places from the original output. The charts show recorded values. The change to the training loop is a suggested exercise.

请对照两份 CSV 阅读 `training-curves.pdf`。轮次编号沿用原始输出，指标保留原来的四位小数。图表展示原始记录，训练循环的修改供复现实验时练习。

- **GCN** · Epochs 0 to 74 all show a loss of `0.7322`. The saved loop omits the backward pass. Check the gradients before the optimizer updates the parameters.
- **CIFAR-10** · At epoch 10, training accuracy was 76.46%. Validation accuracy was 70.90%. The notebook used the test images for validation and used them again for the final evaluation.

- **图卷积网络** · 第 0 到 74 轮的损失都显示为 `0.7322`。原循环缺少反向传播步骤。请在优化器更新参数前检查梯度。
- **图像分类** · 第 10 轮训练准确率为 76.46%，验证准确率为 70.90%。原笔记本在训练期间使用测试图像做验证，最终评估又使用了同一批图像。

## Find missing ratings / 排查评分漏读

Run `python check_ratings.py`. The five fictional rows form three groups. The old function saves only two rows. The revised function saves all five, even if you reverse their order.

The original file had 1,000,209 ratings in 6,040 consecutive user groups. The old logic kept 993,830 ratings. The CSV gives the two counts for each score. It contains no individual ratings.

1. At each change of user, the old loop saved the previous group. It skipped the first row of the next group. This lost 6,039 rows.
2. The loop ended without saving the last group of 341 rows. Its first row was already missing. Add only 340 more rows.
3. Check the difference. `6,039 + 340 = 6,379`. Use the source counts to calculate the mean score of 3.5816.

运行 `python check_ratings.py`。五行虚构样例分成三组。旧函数只保留两行。新函数保留全部五行，逆序读入时结果相同。

原表包含 6,040 个连续用户组，共 1,000,209 条评分。按旧逻辑读入后剩余 993,830 条。CSV 按分值给出两组计数，不含个人评分记录。

1. 每次切换用户时，旧循环保存上一组，跳过新组首行，共漏读 6,039 行。
2. 循环结束时没有保存最后一组。该组共 341 行，首行已计入漏读数，只需再加 340 行。
3. 核对差值 `6,039 + 340 = 6,379`。用原表频数加权可得平均分 3.5816。

## Course notes / 课程说明

The archive covers three main experiments. They use different types of input and different prediction targets.

| Lab / 实验 | Input / 输入 | Target / 目标 |
| --- | --- | --- |
| TensorFlow | Image pixels / 像素 | Image class / 图像类别 |
| GCN | Club members and links / 俱乐部成员及关系 | Node class / 节点类别 |
| NeuralCF exercise · Pearson correlation / 推荐实验中的皮尔逊相关系数 | Ratings / 评分 | User preference / 用户偏好 |

## Compare the tasks / 比较任务

For each task, identify one training example. Check which labels the model can use during training. Record how the experiment selects test cases.

原实验分别涉及图像分类、图卷积与推荐。推荐练习使用皮尔逊相关系数。请找出每项实验的训练样本单位，确认训练阶段能使用哪些标签，再记录测试集的划分方法。公开练习以虚构评分替代原始数据，笔记本不带旧输出。
