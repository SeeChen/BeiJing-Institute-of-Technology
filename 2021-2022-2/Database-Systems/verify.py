"""Run with Python 3. / 使用 Python 3 运行。"""
from pathlib import Path
import sqlite3

db = sqlite3.connect(":memory:")
sql = Path(__file__).with_name("enrollment.sql").read_text(encoding="utf-8")
expected = [
    [("C1", 2, 2, 90.0), ("C2", 2, 1, 78.0)],
    [("S1",)], [("S4",)], [(84.0,)], [(78.0,)]
]
results = []
statement = ""
for line in sql.splitlines(keepends=True):
    statement += line
    if sqlite3.complete_statement(statement):
        cursor = db.execute(statement)
        if cursor.description:
            results.append(cursor.fetchall())
        statement = ""
assert results == expected, results

# Each insertion must fail for a different reason. / 以下插入应因不同的约束失败。
for table, values in [
    ("Enrollment", "('S1','C1',72)"),  # Duplicate / 重复
    ("Enrollment", "('S1','C3',70)"),  # Missing course / 课程不存在
    ("Enrollment", "('S4','C1',101)"),  # Range / 成绩越界
    ("Schedule", "('C2','Mon-2','Z')"),  # Missing room / 教室不存在
]:
    try:
        db.execute(f"INSERT INTO {table} VALUES {values}")
    except sqlite3.IntegrityError:
        pass
    else:
        raise AssertionError((table, values))
db.execute("INSERT INTO Schedule VALUES ('C1','Fri-1','A')")
try:
    db.execute("INSERT INTO Schedule VALUES ('C2','Fri-1','A')")
except sqlite3.IntegrityError:
    print("Room conflict detected. / 已检测到教室冲突。")
else:
    raise AssertionError("Room conflict")
db.close()
for number, result in enumerate(results, 1):
    print(number, result)
