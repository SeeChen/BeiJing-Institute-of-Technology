"""A queue as an abstract data type. / 队列作为抽象数据类型。
Count shifted list entries and deque removals separately. This is not a timer.
分别统计列表元素移动次数和双端队列的出队次数。本程序不测量运行时间。
"""
from collections import deque

def drain(n):
    slow = list(range(n))
    fast = deque(slow)
    shifts = removals = 0
    for expected in range(n):
        shifts += len(slow) - 1
        left, right = slow.pop(0), fast.popleft()
        removals += 1
        assert left == right == expected
    assert not slow and not fast
    return shifts, removals

print("n   list shifts / 列表移动   deque removals / 双端队列出队")
for size in [0, 1, 4, 8, 16, 32, 64]:
    moves, pops = drain(size)
    assert moves == size*(size-1)//2 and pops == size
    print(size, moves, pops)

# For four people in line, the first departure shifts three entries.
# The other three departures shift 2, 1 and 0 entries. The total is 6.
# 四人排队时，首次出队需移动三个元素，其后三次分别移动 2、1、0 个，共 6 次。
# Try size 128. The counts are 8128 and 128.
# 尝试队长 128，两个计数应为 8128 与 128。
