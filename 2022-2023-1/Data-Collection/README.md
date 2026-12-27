# Data Collection / 数据采集

[Year 3 · Term 1 / 大三上](../README.md) · [All terms / 全部学期](../../README.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Convert the local JSON example to CSV / 将本地 JSON 示例转换为 CSV](extract.py) | Python | Adaptation / 改编 |
| [Three fictional search results / 三条虚构搜索结果](sample.json) | JSON | New material / 新编 |
| [Expected export with commas and quotation marks / 期望输出，含逗号和引号](expected.csv) | CSV | New material / 新编 |

Keep sample.json next to the script. Run `python extract.py` and compare the output with expected.csv. The program reads fictional data offline and exports ten fields.

把 sample.json 与脚本放在同一目录。运行 `python extract.py`，与 expected.csv 对照。程序离线读取虚构数据并导出十个字段。

## Course notes / 课程说明

The October exercise converts video search results into CSV rows. The public example shows the field structure with fictional values.

| Field / 字段 | Example / 示例 | Check / 检查 |
| --- | --- | --- |
| Title / 标题 | River field notes | Remove display markup. / 移除显示标记。 |
| Description / 描述 | A bridge, a stream & two paths. | Preserve commas inside a field. / 保留字段内的逗号。 |
| Publication date / 发布日期 | 2022-10-01 | Use one date format. / 统一日期格式。 |
| Duration / 时长 | 75 s | Record the unit. / 标明单位。 |

The private export also contains links. This guide omits the original records, request headers and account information.

## 中文说明

十月的实验把视频搜索结果整理成 CSV。上表用虚构值说明部分字段的含义和检查方法。原始导出还包含链接，公开指南不含真实记录、请求头或账号信息。
