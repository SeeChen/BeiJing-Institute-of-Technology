"""Lecture 1, slides 12–27. / 第一讲第 12 至 27 页。
The lecture credits the location example to Harvard CS50 AI.
课件注明选址示例来自 Harvard CS50 AI。本程序重新实现了计算过程。
"""
import csv
from itertools import combinations, permutations, product
from pathlib import Path

# The top left cell is (0, 0). The y coordinate increases down the page.
# 左上角为 (0, 0)，y 轴向下。
with Path(__file__).with_name("campus.csv").open(encoding="utf-8", newline="") as src:
    records = list(csv.DictReader(src))

def coordinates(kind):
    return tuple((int(r["x"]), int(r["y"])) for r in records if r["type"] == kind)

homes = coordinates("home")
sites = set(product(range(10), range(5))) - set(homes)
start = coordinates("shop")

def distance(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])

def distances(pair):
    return [min(distance(home, shop) for shop in pair) for home in homes]

def total(pair):
    return sum(distances(pair))

def neighbors(pair):
    # Keep one shop. Move the other shop one cell along a row or column.
    # 固定一家店，另一家店沿行或列移动一格。
    return {tuple(sorted((fixed, nxt))) for fixed, old in permutations(pair)
            for nxt in sites - {fixed} if distance(old, nxt) == 1}

# Several moves can give the same score. Follow the choices in the lecture.
# 多个移动方案可能同分。此处按课堂示例依次选择。
trace = [start, ((4, 0), (8, 3)), ((4, 1), (8, 3)), ((3, 1), (8, 3))]
for step, pair in enumerate(trace):
    options = neighbors(pair)
    print(pair, distances(pair), "sum / 和", total(pair), "moves / 邻居", len(options))
    if step + 1 < len(trace):
        chosen = trace[step + 1]
        assert chosen in options and total(chosen) == min(map(total, options))
assert [total(p) for p in trace] == [17, 15, 13, 11]
assert [len(neighbors(p)) for p in trace] == [6, 7, 8, 7]
assert all(total(p) >= 11 for p in neighbors(trace[-1]))

# A local minimum can differ from the global minimum.
# 逐一检查所有位置对，比较局部最优与全局最优。
pairs = list(combinations(sorted(sites), 2))
assert len(pairs) == 1035
best = min(pairs, key=total)
best_radius = min(pairs, key=lambda p: max(distances(p)))
assert total(best) == 9 and max(distances(best_radius)) == 3
print("Minimum sum / 最小总距离", total(best), best, distances(best))
print("Minimum maximum / 最小的最远距离", max(distances(best_radius)), best_radius)
print("Pairs with minimum sum / 总距离最优的方案数", sum(total(p) == 9 for p in pairs))
