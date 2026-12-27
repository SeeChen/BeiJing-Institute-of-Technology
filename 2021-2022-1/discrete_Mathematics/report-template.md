# Research report / 研究性学习报告

The 2021 format notes recommend short headings, a Chinese abstract of up to 300 characters and three to five keywords.
Use the same terms in both languages. Keep private contact details out of a public draft.

2021 年格式说明建议中文题名和各级标题一般不超过 20 字，中文摘要一般控制在 300 字以内，关键词选 3 至 5 个。
中英文关键词逐一对应。公开练习稿省略私人联系方式。

## Title / 题名

[Name the object and the question. / 写明研究对象和问题。]

## Abstract / 摘要

[State the purpose. Describe the method. Give one result. State the conclusion.]

［说明目的、方法、结果和结论。］

**Keywords / 关键词**　[Term 1 / 术语一] · [Term 2 / 术语二] · [Term 3 / 术语三]

## Method and evidence / 方法与证据

1. Define the set and the relation. / 定义集合与关系。
2. State the property that you want to test. / 说明待检验的性质。
3. Give a proof or a counterexample. / 给出证明或反例。
4. Compare the prediction with a computed result. / 对照理论推导和计算结果。

## Conclusion / 结论

[State what follows from the evidence. Identify any limits. / 写出证据支持的结论与适用范围。]

## References / 参考文献

[Record each source that you used. Include the relevant page or section. / 列出实际用过的资料和对应页码或章节。]

## Worked abstract / 摘要示例

**Reachability on four vertices / 四个顶点上的可达性**

The relation contains the pairs (a, b), (b, c) and (c, d).
The first two pairs require (a, c) for transitivity.
A closure calculation adds (a, c), (b, d) and (a, d).
The resulting relation is transitive. It contains no pair of the form (x, x).

研究关系由 (a, b)、(b, c) 和 (c, d) 组成。前两对要求传递关系中包含 (a, c)。
闭包计算补入 (a, c)、(b, d) 和 (a, d)。结果满足传递性，且不包含形如 (x, x) 的有序对。

Run [relation.py](relation.py) and record the added pairs. / 运行 [relation.py](relation.py)，核对新增的有序对。
