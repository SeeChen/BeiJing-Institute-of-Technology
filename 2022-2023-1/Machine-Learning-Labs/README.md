# Machine Learning Labs / 机器学习实验

[Year 3 · Term 1 / 大三上](../README.md) · [All terms / 全部学期](../../README.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Three prediction tasks / 三种预测任务](three-labs.ipynb) | Jupyter | Adaptation / 改编 |
| [Node classification with a GCN / 图卷积网络节点分类报告](Reports/graph-convolution.pdf) | PDF | Study copy / 公开副本 |
| [Image classification with TensorFlow / TensorFlow 图像分类报告](Reports/image-classification.pdf) | PDF | Study copy / 公开副本 |

The study notebook uses small inputs for three tasks. In the original GCN code, 34 node IDs map to five-dimensional features. The two graph layers use dimensions 5 → 5 → 2. Open the notebook in Jupyter. Run each cell in order with Python 3.9 or later.

学习笔记本以小样例讲解三项任务。原 GCN 代码将 34 个节点编号映射为五维特征，图卷积层维度依次为 5 → 5 → 2。 用 Jupyter 打开笔记本，使用 Python 3.9 或更高版本按顺序运行。

## Course notes / 课程说明

The local archive contains three main notebooks. They use different types of input and different prediction targets.

| Lab / 实验 | Input / 输入 | Target / 目标 |
| --- | --- | --- |
| TensorFlow | Image pixels / 像素 | Image class / 图像类别 |
| GCN | Club members and links / 俱乐部成员及关系 | Node class / 节点类别 |
| NeuralCF | Ratings / 评分 | User preference / 用户偏好 |

## Compare the tasks / 比较任务

For each task, identify one training example. Check which labels the model can use during training. Record how the experiment selects test cases.

本地三份实验笔记本分别涉及图像分类、图卷积与神经协同过滤。请找出每项实验的训练样本单位，确认训练阶段能使用哪些标签，再记录测试集的划分方法。公开练习以虚构评分替代原始数据，笔记本不带旧输出。
