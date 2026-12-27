"""Check the handwritten RGB table. / 验证手写 RGB 真值表。"""
import csv
from pathlib import Path

with Path(__file__).with_name("rgb.csv").open(encoding="utf-8", newline="") as stream:
    table = list(csv.DictReader(stream))

assert len(table) == 16
minterms = {name: [] for name in "RGB"}
for index, row in enumerate(table):
    bits = [int(row[name]) for name in "ABCD"]
    assert all(bit in (0, 1) for bit in bits)
    a, b, c, d = bits
    assert 8*a + 4*b + 2*c + d == index
    for name in minterms:
        assert row[name + "_out"] in ("0", "1")
        if int(row[name + "_out"]):
            minterms[name].append(index)

    # Group the eight cells with D = 0. Check the two remaining cells.
    # 先合并 D = 0 的八格，再检查剩余两格。
    red = (not d) or (not a and b and not c) or (a and b and c)
    green = sum(bits) % 2 == 0
    assert int(red) == int(row["R_out"]), index
    assert int(green) == int(row["G_out"]), index

assert minterms["B"] == [0, 4, 5, 8, 10, 12, 15]
for name, values in minterms.items():
    print(name, values)

# Put D = 1 in place of D = 0. Which rows change?
# 将 D = 0 换成 D = 1，哪些行会变化？
print("R when D = 1 / D 为 1 时的 R", [int(row["R_out"]) for row in table if row["D"] == "1"])
