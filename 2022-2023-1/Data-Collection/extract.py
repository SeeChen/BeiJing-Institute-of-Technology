"""Study version of the search lab. / 搜索结果整理实验的离线学习版。
Run python extract.py to write UTF-8 CSV to standard output.
运行 python extract.py，将 UTF-8 CSV 输出到标准输出。
"""
import csv
import json
import sys
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

class TextOnly(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)

def plain(value):
    parser = TextOnly()
    parser.feed(value)
    parser.close()
    return "".join(parser.parts).strip()

def seconds(text):
    fields = text.split(":")
    if len(fields) not in (2, 3) or not all(t.isdecimal() for t in fields):
        raise ValueError(text)
    values = list(map(int, fields))
    if any(v >= 60 for v in values[1:]):
        raise ValueError(text)
    total = 0
    for value in values:
        total = total * 60 + value
    return total

def convert(row):
    # Select ten study fields. Ignore account identifiers, image links and page links.
    # 只选取十个学习字段。忽略账号标识、图片地址和页面链接。
    date = datetime.fromtimestamp(row["pubdate"], timezone.utc).date().isoformat()
    return [plain(row["title"]), plain(row["description"]), date, seconds(row["duration"]),
            row["play"], row["like"], row["review"], row["danmaku"],
            row["typename"], row["tag"]]

if __name__ == "__main__":
    raw = json.loads(Path(__file__).with_name("sample.json").read_text(encoding="utf-8"))
    rows = [convert(item) for item in raw["data"]["result"]]
    assert [row[3] for row in rows] == [75, 3723, 30]
    assert rows[0][:3] == ["River field notes", "A bridge, a stream & two paths.", "2022-10-01"]
    assert rows[2][1] == ""
    for bad in ["1:60", "-2:00", "no duration"]:
        try:
            seconds(bad)
        except ValueError:
            continue
        raise AssertionError(bad)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["title", "description", "date_utc", "seconds", "play", "like",
                     "review", "danmaku", "typename", "tag"])
    writer.writerows(rows)
