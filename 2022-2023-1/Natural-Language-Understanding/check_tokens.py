"""Check encodings and count tokens. / 核对文本编码和词元数。"""
import csv
from collections import Counter
from pathlib import Path


def histogram(text):
    # Retain punctuation. Count Unicode code points. / 保留标点，按码位计长。
    return Counter(min(len(word), 5) for word in text.split())


def main():
    sample = "春天  到  了  。\n春天\t去  公园  。"
    left, right = sample.encode("gb18030"), sample.encode("utf-8")
    assert left != right
    assert left.decode("gb18030") == right.decode("utf-8")
    assert histogram(sample) == {1: 5, 2: 3}
    print("Example / 例句:", len(sample.split()), "tokens / 词元")

    with Path(__file__).with_name("token-lengths.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert [int(r["min_code_points"]) for r in rows] == list(range(1, 6))
    assert rows[-1]["max_code_points_inclusive"] == ""
    counts = [int(r["tokens"]) for r in rows]
    total = sum(counts)
    assert total == 1_109_947
    print(f"Tokens / 词元: {total:,}")
    print(f"One or two code points / 一至两个码位: {sum(counts[:2])/total:.2%}")


if __name__ == "__main__":
    main()
