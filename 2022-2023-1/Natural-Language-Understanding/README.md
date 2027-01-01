# Introduction to Natural Language Understanding / 自然语言理解初步

[Year 3 · Term 1 / 大三上](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Retrieve a review and identify an opinion / 检索评论与定位评价对象](review-search.ipynb) | Jupyter | Adaptation / 改编 |
| [Compare two text encodings and count tokens / 比较两种编码并统计词元](check_tokens.py) | Python | Adaptation / 改编 |
| [Token lengths in the original corpus / 原语料的词元长度分布](token-lengths.csv) | CSV | Excerpt / 整理摘录 |

Use four fictional reviews to compare a ranked result, an extracted answer and two aspect labels. Open the notebook in Jupyter. Run each cell in order with Python 3.9 or later.

通过四条虚构评论比较检索排序、抽取答案和两个属性的情感标签。 用 Jupyter 打开笔记本，使用 Python 3.9 或更高版本按顺序运行。

## Avoid counting the same text twice / 避免重复统计同一文本

Run `python check_tokens.py`. It encodes a short example twice. The bytes differ. The decoded strings match.

The original files contained 5,906,861 and 7,728,238 bytes. Decoding the first with GB18030 and the second with UTF-8 gave the same text. Count this text once.

1. Split on whitespace. Retain punctuation. The original text has 19,054 nonempty lines and 1,109,947 tokens.
2. Count Unicode code points per token. The last CSV row includes lengths of 5 or more.
3. Add the first two counts. Divide by the total. The result is 92.26%.

运行 `python check_tokens.py`。程序用两种编码保存同一个短例句的字节串。字节不同，解码后的字符串相同。

两个原文件分别有 5,906,861 和 7,728,238 字节。第一个用 GB18030 解码，第二个用 UTF-8 解码，文字完全相同。只统计一次。

1. 按空白字符切分，保留标点。原文本有 19,054 个非空行，共 1,109,947 个词元。
2. 按 Unicode 码位计算每个词元的长度。CSV 末行包括长度大于或等于 5 的词元。
3. 将前两行数量相加，再除以词元总数，结果为 92.26%。

## Course notes / 课程说明

The six lecture groups include material on retrieval, question answering, sentiment analysis, BERT and machine translation.

## Compare outputs / 比较输出

Use the sentence “The screen is clear, but the battery is weak.”

- Retrieval returns relevant documents.
- Question answering can identify the weak component.
- Aspect sentiment analysis gives separate results for the screen and the battery.
- Translation preserves the contrast between the two descriptions.

## 中文说明

六组讲义及拓展材料涉及检索、问答、情感分析、BERT 与机器翻译。以“屏幕清晰，但电池续航差”为例，检索任务返回相关文档，问答任务可指出薄弱部件，细粒度情感分析分别评价屏幕和电池，翻译任务则要保留两者的转折关系。
