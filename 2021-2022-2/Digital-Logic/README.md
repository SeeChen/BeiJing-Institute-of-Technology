# Digital Logic / 数字逻辑

[Year 2 · Term 2 / 大二下](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Codes, logic gates and a truth table / 编码、门电路与手写真值表](Reports/logic-work.pdf) | PDF | Study copy / 公开副本 |
| [RGB truth table · 16 input combinations / RGB 真值表 · 16 种输入](rgb.csv) | CSV | Excerpt / 整理摘录 |
| [Verify the minterms and test a simplified circuit / 核对最小项与简化电路](check_logic.py) | Python | Adaptation / 改编 |

Run `python check_logic.py` with rgb.csv in this folder. Compare the red output with the Karnaugh map on the first sheet.

将 rgb.csv 与程序放在同一目录，运行 `python check_logic.py`。对照第一页卡诺图核验红色输出。

## Course notes / 课程说明

The handwritten exercises cover binary values, decimal codes and truth tables.

## Compare two codes / 比较两种编码

The decimal number 12 has the binary representation `1100`. In 8421 BCD, each decimal digit has four bits.

| Digit / 数字 | Code / 编码 |
| --- | --- |
| 1 | `0001` |
| 2 | `0010` |

The combined BCD code is `0001 0010`. A truth table with four binary inputs has 16 input combinations.

## 中文说明

手写练习涉及二进制、十进制编码和真值表。十进制 12 的二进制写法为 `1100`。8421 BCD 分别对 1 和 2 编码，得到 `0001 0010`。四个二值输入共有 16 种组合。
