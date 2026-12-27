"""An offline model of the library project. / 图书课设的离线模型。
The program uses fictional copy and reader labels. Each run starts in memory.
使用虚构的图书副本和读者标识。所有操作均在内存中进行。
"""
import sqlite3

class Library:
    def __init__(self):
        self.db = sqlite3.connect(":memory:")
        self.db.executescript("""
            PRAGMA foreign_keys = ON;
            CREATE TABLE copy (
                code TEXT PRIMARY KEY NOT NULL,
                title TEXT NOT NULL
            );
            CREATE TABLE loan (
                entry INTEGER PRIMARY KEY,
                copy_code TEXT NOT NULL REFERENCES copy(code),
                reader TEXT NOT NULL,
                active INTEGER NOT NULL CHECK (active IN (0, 1))
            );
            CREATE UNIQUE INDEX open_copy ON loan(copy_code) WHERE active = 1;
        """)

    def add(self, code, title):
        with self.db:
            self.db.execute("INSERT INTO copy VALUES (?,?)", (code, title))

    def borrow(self, code, reader):
        # Both the reference and the single-loan constraint apply at insertion.
        # 插入记录时同时检查图书是否存在，以及是否已有有效借阅。
        try:
            with self.db:
                self.db.execute(
                    "INSERT INTO loan(copy_code,reader,active) VALUES (?,?,1)",
                    (code, reader))
        except sqlite3.IntegrityError:
            return False
        return True

    def give_back(self, code, reader):
        with self.db:
            result = self.db.execute(
                "UPDATE loan SET active=0 WHERE copy_code=? AND reader=? AND active=1",
                (code, reader))
        return result.rowcount == 1

    def history(self):
        return self.db.execute(
            "SELECT copy_code,reader,active FROM loan ORDER BY entry").fetchall()

if __name__ == "__main__":
    lib = Library()
    # Two copies of one title can have separate loans.
    # 同一书名下的两册实体书可以分别借出。
    lib.add("C1", "Maps")
    lib.add("C2", "Maps")
    trials = [
        (lib.borrow, "C1", "A", True),
        (lib.borrow, "C1", "B", False),
        (lib.borrow, "C2", "B", True),
        (lib.give_back, "C1", "B", False),
        (lib.give_back, "C1", "A", True),
        (lib.give_back, "C1", "A", False),
        (lib.borrow, "C1", "B", True),
        (lib.borrow, "C3", "C", False),
    ]
    for action, copy, reader, expected in trials:
        got = action(copy, reader)
        print(action.__name__, copy, reader, got)
        if got != expected:
            raise AssertionError((copy, reader, got))
    assert lib.history() == [("C1", "A", 0), ("C2", "B", 1), ("C1", "B", 1)]
    print("Loan history / 借阅记录", lib.history())
    lib.db.close()
