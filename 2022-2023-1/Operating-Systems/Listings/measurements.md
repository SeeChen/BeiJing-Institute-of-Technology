# Memory counters / 内存指标

The following two excerpts come from Lab 3. Both snippets read summary values.
The original application refreshed the display every second.

以下两个片段来自实验三，均用于读取汇总指标。原程序每秒刷新一次画面。

## System memory / 系统内存

~~~cpp
MEMORYSTATUSEX stat;
stat.dwLength = sizeof(stat);
GlobalMemoryStatusEx(&stat);
~~~

The program displays the memory load as a percentage. It also reads available and total physical memory in bytes.
In a new application, check the return value before you use the fields.

原程序按百分比显示内存负载，同时读取可用和总物理内存的字节数。编写新程序时，先核对调用是否成功，再读取字段。

## Performance counters / 性能计数

~~~cpp
PERFORMANCE_INFORMATION performInfo;
performInfo.cb = sizeof(performInfo);
GetPerformanceInfo(&performInfo, sizeof(performInfo));
~~~

| Field / 字段 | Interpretation / 含义 |
| --- | --- |
| CommitTotal | Current committed pages / 当前已提交页数 |
| CommitLimit | Commit limit in pages / 提交上限，以页为单位 |
| CommitPeak | Peak committed pages / 峰值已提交页数 |
| PageSize | Bytes per page / 每页字节数 |

## Worked example / 计算示例

Suppose the current count is 1,536 pages, the peak is 2,048 pages and each page has 4,096 bytes.
Multiply the page counts by 4,096. Divide by 1,048,576 to get MiB.
The current amount is 6 MiB. The peak is 8 MiB.

假定当前提交 1,536 页，峰值为 2,048 页，每页 4,096 字节。
页数乘 4,096 后再除以 1,048,576，得到 MiB 数值。当前为 6 MiB，峰值为 8 MiB。
