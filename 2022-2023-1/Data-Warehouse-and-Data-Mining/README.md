# Data Warehousing and Data Mining / 数据仓库与数据挖掘

[Year 3 · Term 1 / 大三上](../README.md) · [All terms / 全部学期](../../README.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [From incomplete records to clusters / 从缺失值处理到聚类](airline.ipynb) | Jupyter | Adaptation / 改编 |

The notebook uses fictional rows and the original filter rules. It divides by the population standard deviation. The separate script below uses the sample standard deviation. Open the notebook in Jupyter. Run each cell in order with Python 3.9 or later.

笔记本用虚构记录和原有筛选规则，标准化时使用总体标准差。下方的独立脚本采用样本标准差。 用 Jupyter 打开笔记本，使用 Python 3.9 或更高版本按顺序运行。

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
