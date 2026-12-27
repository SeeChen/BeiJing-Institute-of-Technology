# Computer Organization and Architecture / 计算机组成与体系结构

[Year 3 · Term 1 / 大三上](../README.md) · [All terms / 全部学期](../../README.md)

The processor slides use a load instruction followed by an addition. The example below uses the same register dependency.

```asm
LD  X1, [X0]
ADD X2, X3, X1
```

1. Identify the register that the first instruction writes.
2. Find that register in the second instruction.
3. Mark the time when the value becomes available.
4. Compare that time with the time when the addition needs the value.

The addition needs the value in X1. Fetching both instructions does not remove this dependency.

## 中文说明

处理器课件用加载指令和加法指令说明流水线。第一条指令写入 X1，第二条指令读取 X1。先标出加载结果可用的时刻，再与加法需要该值的时刻比较。即使两条指令都完成取指，数据依赖仍然存在。
