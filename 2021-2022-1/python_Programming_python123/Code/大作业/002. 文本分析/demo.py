"""Run four original exercises on fictional text in a temporary folder.
在临时目录生成虚构文本，运行四个原练习。
"""
import csv
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent


def prepare(folder):
    # Twenty invented labels, with no real names. / 20 个虚构代号。
    labels = ["小组" + ch for ch in "甲乙丙丁戊己庚辛壬癸子丑寅卯辰巳午未申酉"]
    (folder / "Role.txt").write_text("\n".join(labels) + "\n", encoding="utf-8")
    (folder / "词典.txt").write_text("记录册\n观测点\n", encoding="utf-8")
    with (folder / "corpus.txt").open("w", encoding="utf-8") as out:
        for n in range(1, 213):
            out.write(f"第{n}章\n")
            # All groups meet in four chapters. Each group visits one more chapter.
            # 四次全体集合，另给每组安排一次独立观测。
            if n in (12, 58, 116, 180):
                out.write("、".join(labels) + "一起核对记录册。\n")
            elif 20 <= n < 40:
                out.write(labels[n-20] + "到达观测点。\n")
            else:
                out.write("整理记录册，检查观测点的编号。\n")


def main():
    with TemporaryDirectory(prefix="text-exercise-") as folder:
        path = Path(folder)
        prepare(path)
        for script in ("1.0.py", "2.1.py", "2.2.py", "3.0.py"):
            subprocess.run([sys.executable, "-B", str(HERE / script), folder],
                           check=True, cwd=folder)
        assert len(list((path / "Chapter").glob("*.txt"))) == 212
        with (path / "out" / "showRoleByTimes.csv").open(encoding="utf-8-sig") as f:
            rows = list(csv.reader(f))
        assert len(rows) == 21 and all(len(row) == 213 for row in rows)
        assert all(sum(map(int, row[1:])) == 5 for row in rows[1:])
        pairs = (path / "out" / "共同出场.txt").read_text(encoding="utf-8-sig")
        excerpts = (path / "out" / "文本.txt").read_text(encoding="utf-8-sig")
        assert pairs.count("共出场 5 次") == 20
        assert excerpts.count("次共同出现片段") == 3
        print("OK: 212 chapters / 章, 20 groups / 组, 3 excerpts / 片段")


if __name__ == "__main__":
    main()
