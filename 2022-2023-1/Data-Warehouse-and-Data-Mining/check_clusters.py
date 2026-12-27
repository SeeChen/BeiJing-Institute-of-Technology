"""Check the archived cluster table with Python 3.9 or later.

Run this script with cluster-summary.csv in the same folder.
Use the values as displayed. A large residual calls for a label check.

请把脚本与 cluster-summary.csv 放在同一目录，用 Python 3.9 或更高版本运行。
程序保留表格显示顺序。若加权平均值明显偏离零，请核对标签。
"""

import csv
from math import fsum, isfinite
from pathlib import Path

FEATURES = ("ZL", "ZR", "ZF", "ZM", "ZC")


def read_summary(path):
    """Read the five displayed rows. / 读取原表显示的五行数据。"""
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ["display_row", "count", *FEATURES]:
            raise ValueError("Check the CSV header. / 请检查表头。")
        rows = list(reader)
    if [row["display_row"] for row in rows] != list("01234"):
        raise ValueError("Expected rows 0 to 4. / 应包含第 0 到第 4 行。")
    counts = [int(row["count"]) for row in rows]
    centers = [tuple(float(row[f]) for f in FEATURES) for row in rows]
    if min(counts) <= 0 or not all(isfinite(x) for row in centers for x in row):
        raise ValueError("Invalid count or center. / 组大小或中心值无效。")
    return counts, centers


def weighted_mean(counts, centers):
    """Combine each column with its row counts. / 按组大小计算各列的加权平均值。"""
    total = sum(counts)
    return tuple(fsum(n * x for n, x in zip(counts, column)) / total
                 for column in zip(*centers))


def main():
    counts, centers = read_summary(Path(__file__).with_name("cluster-summary.csv"))
    total = sum(counts)
    print(f"Rows in the five groups / 五组记录总数    {total:,}")
    print("Weighted means in display order / 按原表行顺序计算的加权平均值")
    means = weighted_mean(counts, centers)
    for feature, value in zip(FEATURES, means):
        print(f"  {feature}   {value:+.6f}")
    largest = max(range(len(means)), key=lambda j: abs(means[j]))
    print(f"Largest absolute difference from zero / 偏离零最多的列    {FEATURES[largest]}")
    print("Check the label of each center before you interpret the groups.")
    print("请先核对每个聚类中心的标签，再解释分组。")


if __name__ == "__main__":
    main()
