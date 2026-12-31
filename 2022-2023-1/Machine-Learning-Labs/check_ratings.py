"""Check the rating totals and reproduce two boundary errors on fictional rows.
核对评分汇总，并用虚构记录复现两处边界错误。
"""
import csv
from collections import defaultdict
from pathlib import Path


def import_rows(rows):
    """Each pair must occur once. / 每个用户与物品的组合只能出现一次。"""
    result = defaultdict(dict)
    for reader, item, score in rows:
        if item in result[reader]:
            raise ValueError("Duplicate pair / 用户与物品组合重复")
        result[reader][item] = score
    return dict(result)


def old_import(rows):
    """Reproduce the original control flow for this test. / 仅用于复现旧逻辑。"""
    active = rows[0][0]
    result, group = {}, {}
    for reader, item, score in rows:
        if active != reader:
            result[active] = group
            active, group = reader, {}  # Skips the new row. / 漏掉新组首行。
        else:
            group[item] = score
    return result  # No final write. / 未保存最后一组。


def main():
    sample = [("A", "a", 2), ("B", "b", 5), ("B", "a", 3),
              ("C", "a", 1), ("C", "b", 4)]
    old = old_import(sample)
    new = import_rows(sample)
    assert old == {"A": {"a": 2}, "B": {"a": 3}}
    assert new == {"A": {"a": 2}, "B": {"b": 5, "a": 3}, "C": {"a": 1, "b": 4}}
    assert new == import_rows(sample[::-1])
    print("Example / 样例:", sum(map(len, old.values())), "->", sum(map(len, new.values())))

    with Path(__file__).with_name("ratings-summary.csv").open(encoding="utf-8") as f:
        rows = [tuple(map(int, row)) for row in list(csv.reader(f))[1:]]
    assert [s for s, _, _ in rows] == [1, 2, 3, 4, 5]
    assert all(0 <= kept <= n for _, n, kept in rows)
    source = sum(n for _, n, _ in rows)
    kept = sum(k for _, _, k in rows)
    # 6,040 ordered groups. The last group has 341 rows.
    # 原表分为 6,040 组，最后一组有 341 行。
    assert (source, kept) == (1_000_209, 993_830)
    assert source - kept == (6_040 - 1) + (341 - 1)
    print(f"Missing / 漏读: {source - kept:,}")
    print(f"Mean score / 原表平均分: {sum(s*n for s, n, _ in rows) / source:.4f}")


if __name__ == "__main__":
    main()
