# Optimization Methods / 最优化方法

[Year 2 · Term 2 / 大二下](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Reproduce the four plans and check all 1,035 pairs / 复现四个方案，核对 1,035 对店址](locations.py) | Python | Adaptation / 改编 |
| [Campus grid · four residences and two initial sites / 校园网格 · 四栋宿舍与两个初始店址](campus.csv) | CSV | Excerpt / 整理摘录 |

Run `python locations.py` with campus.csv in this folder. The lecture sequence reaches 11. Checking all 1,035 pairs gives a minimum total distance of 9.

保持 campus.csv 与程序同目录，运行 `python locations.py`。课堂路径停在总距离 11。逐一核对 1,035 对位置，最小总距离为 9。

## Course notes / 课程说明

The first lecture uses a campus location problem. Each residence needs access to a nearby shop.

## Compare two plans / 比较两个方案

Suppose the distances to the nearest shop are 2, 3 and 7 for plan A. For plan B, they are 4, 4 and 5.

| Objective / 目标 | A | B | Lower value / 较小值 |
| --- | ---: | ---: | --- |
| Total distance / 总距离 | 12 | 13 | A |
| Longest distance / 最远距离 | 7 | 5 | B |

The preferred plan depends on the objective. Specify the objective before you compare locations.

## 中文说明

第一讲以校园商店选址为例。表中用两组示例距离比较方案。若希望总距离最短，选 A。若希望最远的宿舍也能就近购物，选 B。比较位置前应先明确优化目标。
