# Computer Networks / 计算机网络

[Year 3 · Term 2 / 大三下](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Project results and three network labs / 项目实测结果与三个网络实验](network-records.pdf) | PDF | Excerpt / 整理摘录 |
| [Go-Back-N · seven recorded timing pairs / 回退 N 帧 · 七组计时数据](timings.csv) | CSV | Excerpt / 整理摘录 |
| [Lab 7 · all twelve route observations from Table 4-16 / 实验七 · 表 4-16 的十二组路由观察值](route-updates.csv) | CSV | Excerpt / 整理摘录 |

The timing table contains seven observations from the project report. The routing table records the twelve observations in Lab 7. The recovery entries with metric 16 match the original table. Treat the rows as recorded observations.

项目计时表有 7 组记录。路由表保留实验七的 12 组观察，包括恢复后仍显示度量 16 的原始记录。请结合实验条件解读。

## Project 1. Go-Back-N / 项目一 回退 N 帧协议

The original project transfers files over UDP. The public exercise runs in memory. It omits the original network addresses, logs and payloads.

- [Packet format / 帧格式](Go-Back-N/packet.py) preserves the original header. It contains two signed four-byte integers in little-endian order.
- [Window trace / 窗口演示](Go-Back-N/trace.py) uses a window of three frames. The checksum field is a placeholder.

1. Open a terminal in this course folder.
2. Run `python Go-Back-N/trace.py` with Python 3.8 or later.
3. Find the loss of frame 1 and the rejection of frame 2.
4. Check that the sender starts again at frame 1.
5. Check the final line for `ABCDE`.

原项目用 UDP 传输文件。公开示例在内存中演示窗口移动，保留原帧头的两个小端有符号四字节整数。校验字段使用占位值。示例不包含真实地址、传输记录和文件内容。

在本课程目录运行上面的命令。窗口大小为 3。第 1 帧丢失后，接收端丢弃失序的第 2 帧。超时后从第 1 帧重新发送。最后一行应为 `ABCDE`。

## Network labs / 网络实验

| Lab / 实验 | Topic / 主题 |
| --- | --- |
| 7 | RIP routing loops and convergence / RIP 路由环路与收敛 |
| 8 | Network address and port translation / 网络地址与端口转换 |
| 9 | IPv4 tunnel configuration / IPv4 隧道配置 |
