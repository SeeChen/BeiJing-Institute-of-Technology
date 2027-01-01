# Data Warehousing and Data Mining / 数据仓库与数据挖掘

[Year 3 · Term 1 / 大三上](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [From incomplete records to clusters / 从缺失值处理到聚类](airline.ipynb) | Jupyter | Adaptation / 改编 |
| [Five rows from the recorded K-means table / 原 K 均值聚类汇总表的五行记录](cluster-summary.csv) | CSV | Excerpt / 整理摘录 |
| [Check the counts and the center labels / 核对各组数量与中心标签](check_clusters.py) | Python | New material / 新编 |

The notebook uses fictional rows and the original filter rules. It divides by the population standard deviation. The three-row script lrfmc.py uses the sample standard deviation. Open the notebook in Jupyter. Run each cell in order with Python 3.9 or later.

笔记本用虚构记录和原有筛选规则，标准化时使用总体标准差。三行示例脚本 lrfmc.py 采用样本标准差。用 Jupyter 打开笔记本，使用 Python 3.9 或更高版本按顺序运行。

## Check the recorded table / 核对原表

The archive shows 62,988 rows before filtering and 62,043 rows after filtering. The CSV keeps the five rows in their printed order. Each row gives a count and five standardized coordinates. The smallest group has 4,256 records.

原笔记本记录了筛选前的 62,988 行和筛选后的 62,043 行。CSV 按原表顺序保留五行汇总值，每行包含一组的数量和五个标准化坐标。最小一组有 4,256 条记录。

1. Keep both files in the same folder. Run `python check_clusters.py` with Python 3.9 or later.
2. Add the five counts. The sum is 62,043.
3. For each feature, multiply each center coordinate by the count in its row. Add the five products. Divide by 62,043.

请把脚本与 CSV 放在同一目录，用 Python 3.9 或更高版本运行 `python check_clusters.py`。五组数量之和应为 62,043。逐列计算时，将每行的坐标乘以该行数量，求和后除以 62,043。

**Check the labels.** If each center is the mean of its assigned rows, the weighted mean of each standardized column should be near zero. The displayed pairs give **+0.785107 for ZC**. The original code assigned labels to the centers in order of first appearance. That order can differ from the model’s center order. Verify each label against the model before you interpret a group. The CSV preserves the recorded pairs.

**请核对标签。** 如果每个中心是组内样本的均值，标准化后各列的加权平均值应接近零。原表按行配对时，**ZC 的加权平均值为 +0.785107**。原代码按标签首次出现的顺序给中心编号，这个顺序可能与模型中的中心顺序不同。解释分组前，请先用原模型核对标签。CSV 保留原表的配对关系。

## Course notes / 课程说明

The airline project examines missing values, duplicate records and unusual values. It then prepares five features for clustering.

## Feature definitions / 特征定义

| Feature / 特征 | Input / 输入 | Meaning / 含义 |
| --- | --- | --- |
| L | `LOAD_TIME − FFP_DATE` | Membership days divided by 30 / 入会天数除以 30 |
| R | `LAST_TO_END` | Time since the last flight / 距最后一次飞行的时间 |
| F | `FLIGHT_COUNT` | Flight count / 飞行次数 |
| M | `SEG_KM_SUM` | Total distance / 总里程 |
| C | `avg_discount` | Mean discount factor / 平均折扣系数 |

## Run the three-row script / 运行三行数据示例

1. Open a terminal in this folder.
2. Run `python lrfmc.py` with Python 3.8 or later.
3. Compare the three output rows.

The [study script](lrfmc.py) uses three fictional records. It calculates a sample standard deviation for each feature.
A constant column gives zero after this transformation. The script stops before clustering.

原作业检查缺失值、重复记录和异常值，再为聚类准备五项特征。[学习脚本](lrfmc.py)只使用三条虚构记录。在本目录用 Python 3.8 或更高版本运行 `python lrfmc.py`。脚本按列计算样本标准差，常量列转换为零。示例只演示特征提取与标准化，不执行聚类。
