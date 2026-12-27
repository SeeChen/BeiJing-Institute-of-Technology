"""Measure word error rate. / 计算词错误率。"""
import csv
from pathlib import Path

def align(reference, hypothesis):
    # Each cell stores cost, substitutions, deletions and insertions.
    # 每个单元依次保存总编辑次数、替换次数、删除次数、插入次数。
    prev = [(j, 0, 0, j) for j in range(len(hypothesis) + 1)]
    for i, ref in enumerate(reference, 1):
        now = [(i, 0, i, 0)]
        for j, hyp in enumerate(hypothesis, 1):
            cost, s, d, ins = prev[j-1]
            mismatch = int(ref != hyp)
            diagonal = (cost + mismatch, s + mismatch, d, ins)
            cost, s, d, ins = prev[j]
            delete = (cost + 1, s, d + 1, ins)
            cost, s, d, ins = now[j-1]
            insert = (cost + 1, s, d, ins + 1)
            # Break ties consistently. / 同分时先比较替换次数，再比较删除次数。
            now.append(min(diagonal, delete, insert))
        prev = now
    return prev[-1]

def wer(words, errors):
    if words <= 0:
        raise ValueError("The reference must contain at least one word.")
    return 100 * errors / words

if __name__ == "__main__":
    # The record contains aggregate counts only. / 原报告只提供汇总统计。
    with Path(__file__).with_name("yesno-score.csv").open(encoding="utf-8", newline="") as f:
        result = next(csv.DictReader(f))
    errors = sum(int(result[name]) for name in ("substitutions", "deletions", "insertions"))
    value = wer(int(result["reference_words"]), errors)
    assert value == float(result["wer_percent"])
    print(f"Recorded run / 原实验   {value:.2f}%")

    # These four pairs are new examples. / 以下四组词序列均为新编示例。
    ref = "yes no yes".split()
    for text, counts in [
        ("yes no yes", (0, 0, 0, 0)),
        ("yes yes yes", (1, 1, 0, 0)),
        ("yes yes", (1, 0, 1, 0)),
        ("yes no no yes", (1, 0, 0, 1)),
    ]:
        actual = align(ref, text.split())
        assert actual == counts
        print(text, actual, f"{wer(len(ref), actual[0]):.2f}%")
    assert align(["no"], [])[0] == 1
    assert align([], ["yes"])[0] == 1
