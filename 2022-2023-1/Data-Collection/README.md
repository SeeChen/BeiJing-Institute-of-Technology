# Data Collection / 数据采集

[Year 3 · Term 1 / 大三上](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Convert the local JSON example to CSV / 将本地 JSON 示例转换为 CSV](extract.py) | Python | Adaptation / 改编 |
| [Three fictional search results / 三条虚构搜索结果](sample.json) | JSON | New material / 新编 |
| [Expected export with commas and quotation marks / 期望输出，含逗号和引号](expected.csv) | CSV | New material / 新编 |
| [Duration and missing descriptions in the October export / 十月实验的时长与描述缺失统计](duration-summary.csv) | CSV | Excerpt / 整理摘录 |
| [Check paper and product records offline / 离线核对论文和商品记录](check_records.py) | Python | Adaptation / 改编 |
| [Field counts from two additional examples / 两组补充样例的字段统计](source-checks.csv) | CSV | Excerpt / 整理摘录 |

Keep sample.json next to the script. Run `python extract.py` and compare the output with expected.csv. The program reads fictional data offline and exports ten fields.

把 sample.json 与脚本放在同一目录。运行 `python extract.py`，与 expected.csv 对照。程序离线读取虚构数据并导出十个字段。

## Check the October 2022 export / 核对 2022 年 10 月的导出结果

The five rows in `duration-summary.csv` summarize 1,890 video records. Each row includes the lower time limit and excludes the upper limit. A blank upper limit means 600 seconds or more. A description counts as blank if it has no text after you remove spaces at both ends.

`duration-summary.csv` 用五行数据汇总 1,890 条视频记录。各区间含下限，不含上限。最后一行上限为空，表示时长至少 600 秒。去除首尾空白后没有文字的描述记为缺失。

1. Add the first two row counts. A total of 1,395 videos lasted less than three minutes. This is 73.81% of the export.
2. Add all five counts in `blank_descriptions`. Divide 84 by 1,890 to get 4.44%. Use the row counts as weights if you start with a percentage for each group.

1. 将前两组数量相加。时长不足三分钟的记录有 1,395 条，占 73.81%。
2. 将 `blank_descriptions` 列的五个数相加。用 84 除以 1,890，得到缺失率 4.44%。如果从各组缺失率开始计算，请按各组记录数加权。

The table contains counts and time limits only. The three fictional examples in `sample.json` form a separate exercise.

汇总表只含数量和时长区间。`sample.json` 中的三条虚构记录用于另一项练习。

## Select a key for a record / 选择记录的标识字段

Run `python check_records.py`. The program uses fictional rows to show how to count fields. It then reads counts from two separate exports. Their original course assignment is unknown.

- **Papers** · Five records have fields for authors, a year and an abstract. A field label alone cannot tell you if the value is complete. Test a blank abstract with spaces.
- **Products** · The 1,257 rows have 1,257 distinct links and 1,214 distinct names. If you keep one row per name, you lose 43 rows. Check whether those records describe different products.
- **Zero values** · In 1,146 rows, both the rating and the comment count are zero. Check the meaning of zero before you compute an average.

运行 `python check_records.py`。程序先用虚构样例演示字段计数，再读取两组独立导出结果的统计值。原样例所属课程待核实。

- **论文** · 五条记录都含作者、年份和摘要字段。仅凭字段名无法判断内容是否完整。用只含空格的摘要做测试。
- **商品** · 1,257 行有 1,257 个不同链接和 1,214 个不同名称。每个名称只保留一行会少 43 行。请检查同名行是否对应不同商品。
- **零值** · 1,146 行的评分与评论数同时为零。计算平均分前先确认零的含义。

## Course notes / 课程说明

The October exercise converts video search results into CSV rows. The public example shows the field structure with fictional values.

| Field / 字段 | Example / 示例 | Check / 检查 |
| --- | --- | --- |
| Title / 标题 | River field notes | Remove display markup. / 移除显示标记。 |
| Description / 描述 | A bridge, a stream & two paths. | Preserve commas inside a field. / 保留字段内的逗号。 |
| Publication date / 发布日期 | 2022-10-01 | Use one date format. / 统一日期格式。 |
| Duration / 时长 | 75 s | Record the unit. / 标明单位。 |

The original export also contained links. This guide omits the original records, request headers and account information.

## 中文说明

十月的实验把视频搜索结果整理成 CSV。上表用虚构值说明部分字段的含义和检查方法。原始导出还包含链接，公开指南不含真实记录、请求头或账号信息。
