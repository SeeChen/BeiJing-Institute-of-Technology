"""Check two exports with aggregate counts and fictional records.
用汇总数和虚构记录核对两组导出结果。This script makes no requests. 全程离线。
"""
import csv
from collections import Counter
from pathlib import Path


def field_counts(papers):
    counts = Counter(records=len(papers))
    for paper in papers:
        for key in ("abstract", "author", "year"):
            if str(paper.get(key, "")).strip():
                counts[key + "_fields"] += 1
    return counts


def product_counts(rows):
    return {
        "records": len(rows),
        "distinct_links": len({row["link"] for row in rows}),
        "distinct_names": len({row["name"] for row in rows}),
        "zero_rating": sum(row["rating"] == 0 for row in rows),
        "zero_comment_count": sum(row["comments"] == 0 for row in rows),
        "zero_rating_and_comments": sum(
            row["rating"] == 0 and row["comments"] == 0 for row in rows
        ),
        "zero_sales": sum(row["sales"] == 0 for row in rows),
    }


def main():
    papers = [{"author": "A", "abstract": "Small example", "year": 2021},
              {"author": "B", "abstract": " ", "year": 2022}]
    assert field_counts(papers)["abstract_fields"] == 1
    items = [
        dict(name="Pen", link="item-a", rating=0, comments=0, sales=1),
        dict(name="Pen", link="item-b", rating=4, comments=2, sales=3),
        dict(name="Book", link="item-c", rating=0, comments=0, sales=0),
    ]
    demo = product_counts(items)
    assert demo["distinct_links"] == 3 and demo["distinct_names"] == 2
    assert demo["zero_rating_and_comments"] == 2 and demo["zero_sales"] == 1

    saved = {"products": {}, "papers": {}}
    with Path(__file__).with_name("source-checks.csv").open(encoding="utf-8") as source:
        for row in csv.DictReader(source):
            dest = saved[row["collection"]]
            assert row["measure"] not in dest
            dest[row["measure"]] = int(row["count"])
    a, b = saved["papers"], saved["products"]
    assert set(a) == set(field_counts(papers)) and set(a.values()) == {5}
    assert set(b) == set(demo)
    assert b["distinct_links"] == b["records"] == 1257
    assert b["zero_rating"] == b["zero_comment_count"] == b["zero_rating_and_comments"]
    assert b["records"] - b["zero_sales"] == 126
    print("Papers / 论文:", a["records"])
    print("Rows lost with name alone / 仅按名称去重会少的行数:",
          b["records"] - b["distinct_names"])
    print("Zero rating and comments / 评分与评论数同时为零:", b["zero_rating_and_comments"])


if __name__ == "__main__":
    main()
