# Data Warehousing and Data Mining / 数据仓库与数据挖掘

[Year 3 · Term 1 / 大三上](../README.md) · [All terms / 全部学期](../../README.md)

The airline project examines missing values, duplicate records and unusual values. It then prepares five features for clustering.

## Feature definitions / 特征定义

| Feature / 特征 | Input / 输入 | Meaning / 含义 |
| --- | --- | --- |
| L | `LOAD_TIME − FFP_DATE` | Membership days divided by 30 / 入会天数除以 30 |
| R | `LAST_TO_END` | Time since the last flight / 距最后一次飞行的时间 |
| F | `FLIGHT_COUNT` | Flight count / 飞行次数 |
| M | `SEG_KM_SUM` | Total distance / 总里程 |
| C | `avg_discount` | Mean discount factor / 平均折扣系数 |

## Run the example / 运行示例

1. Open a terminal in this folder.
2. Run `python lrfmc.py` with Python 3.8 or later.
3. Compare the three output rows.

The [study script](lrfmc.py) uses three fictional records. It calculates a sample standard deviation for each feature.
A constant column gives zero after this transformation. The script stops before clustering.

原作业检查缺失值、重复记录和异常值，再为聚类准备五项特征。[学习脚本](lrfmc.py)只使用三条虚构记录。在本目录用 Python 3.8 或更高版本运行 `python lrfmc.py`。脚本按列计算样本标准差，常量列转换为零。示例只演示特征提取与标准化，不执行聚类。
