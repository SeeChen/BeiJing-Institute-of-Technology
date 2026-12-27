# Operating Systems / 操作系统

[Year 3 · Term 1 / 大三上](../README.md) · [All terms / 全部学期](../../README.md)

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
