# Speech Recognition and Synthesis / 语音识别与合成

[Year 3 · Term 1 / 大三上](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [YesNo · experiment log and score interpretation / YesNo 实验记录与指标解读](yesno-record.pdf) | PDF | Excerpt / 整理摘录 |
| [Recorded YesNo result · one decoder run / 一次 YesNo 解码的原始统计](yesno-score.csv) | CSV | Excerpt / 整理摘录 |
| [Align word sequences and recalculate the error rate / 对齐词序列并复算词错误率](score.py) | Python | Adaptation / 改编 |

The report records zero word errors in 232 reference words for one run. Keep yesno-score.csv with score.py. Run `python score.py` to compare the recorded result with four fictional word pairs.

原实验有一次运行的 232 个参考词中未记录词错误。两个文件放在同一目录后运行 `python score.py`，比较原结果与四组新编词序列。

## Course notes / 课程说明

The archived report describes a Kaldi YesNo experiment. The material covers the recognition task.

| Stage / 阶段 | Evidence in the report / 报告中的记录 |
| --- | --- |
| Tools / 工具 | Build of the tools in the `tools` folder / 编译工具 |
| Configuration / 配置 | Configuration of `src` and the numerical library / 配置源码与数值计算库 |
| Experiment / 实验 | Execution of the YesNo recipe / 运行 YesNo 示例 |

## Review / 复习

Compare the reference word sequence with the recognition output. Mark each insertion, deletion and substitution. The transcript keeps the score line and omits the machine paths and console images.

原报告记录 Kaldi YesNo 语音识别实验。复习时可将参考词序列与识别输出逐项对照，标出插入、删除和替换。公开指南省略本机路径和终端截图。
