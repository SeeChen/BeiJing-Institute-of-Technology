# Operating Systems / 操作系统

[Year 3 · Term 1 / 大三上](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Lab 1 and Lab 4 · build and copy records / 实验一与实验四 · 内核编译和文件复制记录](build-and-copy.pdf) | PDF | Excerpt / 整理摘录 |
| [Lab 2 · Producers and consumers / 实验二 · 生产者和消费者](Reports/producer-consumer.pdf) | PDF | Study copy / 公开副本 |
| [Lab 3 · Memory use on Windows / 实验三 · Windows 内存观察](Reports/memory-observations.pdf) | PDF | Study copy / 公开副本 |
| [Linux directory copy / Linux 目录复制](Listings/linux-copy.md) | Guide / 指南 | Study copy / 公开副本 |
| [Windows directory copy / Windows 目录复制](Listings/windows-copy.md) | Guide / 指南 | Study copy / 公开副本 |
| [The original bounded queues / 有界队列原稿](Listings/queue-original.md) | Guide / 指南 | Study copy / 公开副本 |
| [Memory counters · units and sample calculation / 内存指标 · 单位和计算示例](Listings/measurements.md) | Guide / 指南 | Excerpt / 整理摘录 |

The two original reports omit identifying screenshots. The other two records summarize the experiments. Read the file-copy listings as historical code. They can overwrite destination data. Use the separate study version for Lab 2.

两份原报告已去除可识别个人的截图，其余两次实验以整理稿呈现。文件复制原码可能覆盖目标数据，仅作阅读。实验二运行下方单独的学习版。

## Lab record / 实验记录

| Lab / 实验 | Work / 内容 | Review question / 复习问题 |
| --- | --- | --- |
| 1 | Linux kernel build / Linux 内核编译 | Which configuration did the build use? / 编译使用了哪份配置？ |
| 2 | Producers and consumers / 生产者与消费者 | What prevents a read from an empty queue? / 什么机制阻止读取空队列？ |
| 3 | Memory monitor / 内存监视 | Which values describe the current and peak use? / 哪些指标表示当前用量和峰值？ |
| 4 | File copy on Linux and Windows / 双平台文件复制 | Which file attributes did the copy retain? / 副本保留了哪些文件属性？ |

## Run Lab 2 on Windows / 在 Windows 上运行实验二

The [study version](producer-consumer.cpp) uses six queues, two producers and three consumers.
Each queue has ten slots. A semaphore counts the available slots. A second semaphore counts the available items.

1. Open a terminal in this folder with MinGW G++ on the path.
2. Compile the program.
3. Run the executable.
4. Check the last line.

```powershell
$exe = Join-Path $env:TEMP ("bit-queue-" + [guid]::NewGuid() + ".exe")
g++ -std=c++11 -Wall -Wextra producer-consumer.cpp -o $exe
if ($LASTEXITCODE -eq 0) { & $exe }
```

The last line must show `produced=24 consumed=24`. The order of the preceding lines can change.
This version uses atomic counters and a separate lock for the output. It closes each semaphore handle after the threads finish.

[学习版](producer-consumer.cpp)保留六个队列、两个生产者和三个消费者。每个队列有十个位置。两个信号量分别统计空位和可取的商品。

在本目录用 MinGW G++ 编译并运行。末行应显示 `produced=24 consumed=24`，其余行的顺序可能变化。学习版使用原子计数器和独立的输出锁。各线程结束后，程序逐一关闭信号量句柄。
