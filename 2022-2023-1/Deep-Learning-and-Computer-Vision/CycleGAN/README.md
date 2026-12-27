# CycleGAN in TensorFlow / TensorFlow 版 CycleGAN

This folder preserves the ten Python modules in the archived example. The [MIT license](LICENSE) credits Van Huy (2017).
The code uses a TensorFlow 1.x graph and session interface. It includes references to tensorflow.compat.v1 and tf.contrib.
Check the original dependencies before you try to run this version.

本目录保留本地示例中的十个 Python 模块。[MIT 许可](LICENSE)保留了 Van Huy 在 2017 年的版权声明。
代码采用 TensorFlow 1.x 的计算图与会话接口，同时使用 tensorflow.compat.v1 和 tf.contrib。运行前请核对版本依赖。

| Step / 步骤 | Files / 文件 | Question / 问题 |
| --- | --- | --- |
| Input / 输入 | [build_data.py](build_data.py), [reader.py](reader.py) | Where does the image range change? / 像素范围在哪里改变？ |
| Common operations / 通用操作 | [ops.py](ops.py), [utils.py](utils.py) | Which tensors enter the image pool? / 哪些张量进入图像池？ |
| Models / 模型 | [generator.py](generator.py), [discriminator.py](discriminator.py) | What is the output of each network? / 两个网络分别输出什么？ |
| Training / 训练 | [model.py](model.py), [train.py](train.py) | Which losses affect each generator? / 每个生成器受哪些损失项影响？ |
| Export / 导出 | [export_graph.py](export_graph.py), [inference.py](inference.py) | Which input and output names must agree? / 哪些输入输出名称必须一致？ |

The public copy omits photos, datasets, model weights and logs.
For a calculation that needs only Python, open the [cycle loss notebook](../cycle-loss.ipynb).
The notebook uses the settings from two separate class experiments.

公开副本不含照片、数据集、模型权重及日志。[循环损失笔记本](../cycle-loss.ipynb)使用另外两份课堂实验的参数，仅需 Python 即可复算。
