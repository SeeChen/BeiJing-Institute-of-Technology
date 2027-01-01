# Python Programming / Python 程序设计

[Year 2 · Term 1 / 大二上](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

1. Find the [Python123](https://python123.io/) title in [Code](Code/).
2. If the title is absent, look for a similar problem.

The [projects](Code/大作业/) include a Turtle drawing and several versions of a text analysis program.

## Run two examples / 运行两项示例

Use Python 3.11. Install `pandas`, `numpy`, `matplotlib` and `jieba` in a virtual environment. Run the commands in this course folder.

请使用 Python 3.11。在虚拟环境中安装 `pandas`、`numpy`、`matplotlib` 和 `jieba`。在本课程目录运行以下命令。

```sh
python "Code/047. Seeds数据集聚类结果可视化对比.py"
python "Code/大作业/002. 文本分析/demo.py"
```

- [Exercise 047](Code/047.%20Seeds数据集聚类结果可视化对比.py) plots the same 12 fictional points in [three groups](Code/demo/seed_cluster_3.csv) and [four groups](Code/demo/seed_cluster_4.csv). Check points 10 to 12. The script writes `seed_cluster.png` in the current folder. To use another output name, append `Code/demo result.png` to the command. To supply your own CSV files, replace `Code/demo` with your input folder.
- The [text analysis demo](Code/大作业/002.%20文本分析/demo.py) creates a temporary corpus. It runs the four versions in sequence. Expect 212 chapters, 20 groups and 3 excerpts. Each group appears five times. The demo removes its generated files when it exits.

- [练习 047](Code/047.%20Seeds数据集聚类结果可视化对比.py)对同一组 12 个虚构点绘制[三类](Code/demo/seed_cluster_3.csv)和[四类](Code/demo/seed_cluster_4.csv)结果。观察第 10 至 12 个点。程序在当前目录生成 `seed_cluster.png`。如需更改输出文件名，在命令后追加 `Code/demo result.png`。使用自己的 CSV 时，把 `Code/demo` 换成输入目录。
- [文本分析演示](Code/大作业/002.%20文本分析/demo.py)在临时目录生成虚构语料，依次运行四个版本。预期结果为 212 章、20 组、3 个片段，每组出现五次。程序退出时清理生成的临时文件。

## 中文说明

1. 在[代码目录](Code/)中查找 Python123 题名。
2. 如果未找到同名文件，请查找解法相近的题目。

[大作业](Code/大作业/)包括 Turtle 绘图和多个版本的文本分析程序。

<a id="description"></a>

## Test results / 评测标记

| Original result / 原始标记 | Meaning / 含义 |
| --- | --- |
| None / 无标记 | The judge accepted the answer. / 评测通过。 |
| WA | The answer was incorrect. / 答案错误。 |
| TLE | The program exceeded the time limit. / 运行超时。 |
| `--no tested--` | The author did not test the code. / 作者未测试代码。 |
| `--NO CODE--` | The archive has no solution. / 暂无解答。 |

[Original repository / 原仓库](https://github.com/SeeChen/python_Programming_python123) · [Original issues / 原问题记录](https://github.com/SeeChen/python_Programming_python123/issues)

[Course license / 课程许可](LICENSE)
