"""Measure overlap with fictional bytes. Then check the archived totals.
先用虚构字节检查集合交叠，再核对归档统计。
"""
import csv
from hashlib import sha256
from pathlib import Path


def fingerprints(samples):
    return {sha256(data).digest() for data in samples}


def main():
    # Different names can refer to identical content. / 文件名不同，内容可以相同。
    train = fingerprints([b"sample 1", b"sample 1", b"sample 2"])
    test = fingerprints([b"sample 2", b"sample 3"])
    assert len(train & test) == 1 and len(test - train) == 1

    with Path(__file__).with_name("image-counts.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    counts = {(r["group"], r["partition"]): r for r in rows}
    assert len(rows) == len(counts) == 6
    assert all(0 < int(r["distinct_contents"]) <= int(r["files"]) for r in rows)

    total = shared = distinct = 0
    for group in ("A", "B"):
        training, testing = counts[group, "train"], counts[group, "test"]
        common = int(testing["shared_with_train"])
        size = int(testing["distinct_contents"])
        assert 0 <= common <= min(size, int(training["distinct_contents"]))
        assert size == int(testing["files"])
        total += size
        shared += common
        distinct += size + int(training["distinct_contents"]) - common
        print(group, "test only / 仅测试集:", size - common)
    assert (total, shared, distinct) == (514, 6, 2514)
    print(f"Shared / 交叠: {shared}/{total} ({shared/total:.2%})")
    other = [r for r in rows if r["partition"] == "unsplit"]
    assert sum(int(r["files"]) for r in other) == 20000
    assert sum(int(r["distinct_contents"]) for r in other) == 19998


if __name__ == "__main__":
    main()
