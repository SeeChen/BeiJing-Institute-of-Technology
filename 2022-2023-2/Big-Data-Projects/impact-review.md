# Check a project's impact / 评估项目影响

[Project topics / 课设题目](project-briefs.csv) · [Course guide / 课程指南](README.md)

Use this new exercise with any project brief. The example uses the library service in [topic 12](loans.py). All numbers are fictional.

本练习为新编材料，适用于不同课设。示例取自[课题 12](loans.py)的图书借还场景，数值均为虚构。

## Compare two versions / 比较两个方案

The library can send a paper receipt or a digital receipt. Compare the same number of completed loans. Include failed deliveries and replacement receipts.

图书馆可提供纸质或电子凭条。按相同的成功借阅次数比较两种方案。计入发送失败和补打的凭条。

| Measure / 指标 | Paper only / 全部用纸 | Digital by default / 默认电子 |
| --- | ---: | ---: |
| Completed loans / 成功借阅 | 1,000 | 1,000 |
| Paper receipts / 纸质凭条 | 1,000 | 80 |
| Extra prints / 补打次数 | 20 | 10 |
| Total sheets / 总用纸张数 | 1,020 | 90 |

1. Add initial prints and extra prints for each version.
2. Subtract the new total from the old total. The difference is 930 sheets per 1,000 loans.
3. Divide 930 by 1,020. The paper count falls by 91.18%.
4. Identify the limits. The table gives no data for electricity, devices, or delivery services. It cannot establish the change in total emissions.

1. 对两个方案分别求首次打印量与补打量之和。
2. 用原总量减去新总量。每 1,000 次借阅少用 930 张纸。
3. 用 930 除以 1,020，得到用纸量降幅 91.18%。
4. 说明结论的适用范围。表中没有用电量、设备或消息投递服务的数据，无法据此判断总排放量的变化。

## Write your review / 撰写评估

| Question / 问题 | Evidence to include / 所需证据 |
| --- | --- |
| Who uses the service? / 谁会使用服务？ | Define one completed operation. Count the same operation in both versions. / 定义一次完整操作。两种方案采用相同口径。 |
| Who can lose access? / 谁可能无法使用？ | Test the paper option with no phone or network. Record the result. / 在无手机或无网络条件下测试纸质选项，记录结果。 |
| What resources change? / 哪些资源用量发生变化？ | Give each measure a unit, a time period and a source. Separate estimates from observations. / 写明单位、时间范围和数据来源。区分估计值和观测值。 |
| What happens when the service fails? / 服务出错时如何处理？ | Retry a failed delivery. Verify that the loan count stays the same. / 重试失败的消息，核对借阅次数不变。 |
| Which facts remain unknown? / 还缺哪些信息？ | Name one missing measurement. Explain how it could change your conclusion. / 指出一项缺失的测量数据，说明它可能怎样改变结论。 |

Report only totals. Omit reader names, account numbers and individual loan histories.

报告仅使用汇总数。省略读者姓名、账号和个人借阅记录。
