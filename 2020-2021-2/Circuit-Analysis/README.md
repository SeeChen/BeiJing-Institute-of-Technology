# Circuit Analysis / 电路分析

[Year 1 · Term 2 / 大一下](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [A series RLC circuit and a parallel check / 串联 RLC 电路与并联校核](phasors.ipynb) | Jupyter | New material / 新编 |
| [Duration of 71 recordings by series / 71 段录像的分组时长](recording-times.csv) | CSV | Excerpt / 整理摘录 |

Use the same voltage for all three frequencies. Check the sign of the current angle on both sides of resonance. Open the notebook in Jupyter. Run each cell in order with Python 3.9 or later.

三个频率使用同一电压。观察谐振点两侧电流相角的符号。 用 Jupyter 打开笔记本，使用 Python 3.9 或更高版本按顺序运行。

## Plan a review / 安排复习

The file number before the first dot identifies the series. Each row gives the combined duration of one series to the nearest second. The CSV contains no video or audio.

1. Add the 12 durations. You get 88,413 seconds, or 24 h 33 min 33 s.
2. Compare series 9 and 10. Series 9 has nine files. Series 10 has seven files and a longer total duration.
3. Divide each total by its file count. Allow about 12 minutes per file for series 9 and 29 minutes for series 10.

按原文件名第一个点前的数字分组。表中每行是该组的总时长，四舍五入到秒。CSV 不含音视频。

1. 将 12 组时长相加，得到 88,413 秒，即 24 小时 33 分 33 秒。
2. 第 9 组有 9 段，第 10 组只有 7 段，但第 10 组总时长更长。
3. 分别用总时长除以段数。第 9 组平均每段约 12 分钟，第 10 组约 29 分钟。

## Course notes / 课程说明

The course covers one-port networks, impedance and admittance.

## Example / 示例

A resistor has a resistance of 10 Ω. Its admittance is `1 / 10 = 0.1 S`. A second identical resistor in parallel doubles the admittance.

1. Add the two admittances.
2. Take the reciprocal of the result.
3. Check that the equivalent resistance is 5 Ω.

## 中文说明

课程内容包括单口网络、阻抗与导纳。

一个 10 Ω 电阻的导纳为 0.1 S。将两个这样的电阻并联，导纳之和为 0.2 S，取倒数得到等效电阻 5 Ω。
