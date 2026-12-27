-- Use a new in-memory SQLite database. All data are fictional.
-- 请在新的 SQLite 内存数据库中执行。全部数据均为虚构。
PRAGMA foreign_keys = ON;
BEGIN;

CREATE TABLE Student (
    sno TEXT PRIMARY KEY NOT NULL,
    label TEXT NOT NULL,
    year_level INTEGER NOT NULL CHECK (year_level BETWEEN 1 AND 4)
);
CREATE TABLE Teacher (
    tno TEXT PRIMARY KEY NOT NULL,
    label TEXT NOT NULL
);
CREATE TABLE Course (
    cno TEXT PRIMARY KEY NOT NULL,
    title TEXT NOT NULL,
    hours INTEGER NOT NULL CHECK (hours > 0),
    tno TEXT NOT NULL REFERENCES Teacher(tno)
);
-- A score describes one enrollment. A student can have more than one score.
-- 成绩属于一条选课记录。一名学生可以有多门课的成绩。
CREATE TABLE Enrollment (
    sno TEXT NOT NULL REFERENCES Student(sno),
    cno TEXT NOT NULL REFERENCES Course(cno),
    score INTEGER CHECK (score BETWEEN 0 AND 100),
    PRIMARY KEY (sno, cno)
);
CREATE TABLE Room (
    rno TEXT PRIMARY KEY NOT NULL,
    capacity INTEGER NOT NULL CHECK (capacity > 0)
);
CREATE TABLE Schedule (
    cno TEXT NOT NULL REFERENCES Course(cno),
    slot TEXT NOT NULL,
    rno TEXT NOT NULL REFERENCES Room(rno),
    PRIMARY KEY (cno, slot),
    UNIQUE (rno, slot)
);

INSERT INTO Student VALUES ('S1','A',2), ('S2','B',2), ('S3','C',1), ('S4','D',1);
INSERT INTO Teacher VALUES ('T1','X'), ('T2','Y');
INSERT INTO Course VALUES ('C1','Databases',32,'T1'), ('C2','Logic',24,'T2');
INSERT INTO Enrollment VALUES ('S1','C1',88), ('S1','C2',78),
                              ('S2','C1',92), ('S3','C2',NULL);
INSERT INTO Room VALUES ('A',30), ('B',40);
INSERT INTO Schedule VALUES ('C1','Mon-1','A'), ('C2','Mon-1','B');
COMMIT;

-- 1. Count enrollments and graded work separately. Expect 2,2,90 and 2,1,78.
-- 1. 分别统计选课人数和已有成绩的人数。结果分别为 2,2,90 和 2,1,78。
SELECT c.cno, count(e.sno) AS enrolled, count(e.score) AS graded,
       avg(e.score) AS mean_score
FROM Course AS c LEFT JOIN Enrollment AS e ON c.cno = e.cno
GROUP BY c.cno ORDER BY c.cno;

-- 2. Find students on both lists. Expect S1.
-- 2. 求两门课选课名单的交集。结果为 S1。
SELECT sno FROM Enrollment WHERE cno = 'C1'
INTERSECT SELECT sno FROM Enrollment WHERE cno = 'C2';

-- 3. Distinguish no enrollment from a missing score. Expect S4.
-- 3. 区分未选课与暂无成绩。结果为 S4。
SELECT sno FROM Student EXCEPT SELECT sno FROM Enrollment;

-- 4. Test an update. Compare the two means, 84 and 78.
-- 4. 试填成绩后回滚。比较两次平均值 84 和 78。
SAVEPOINT trial;
UPDATE Enrollment SET score = 90 WHERE sno = 'S3' AND cno = 'C2';
SELECT avg(score) FROM Enrollment WHERE cno = 'C2';
ROLLBACK TO trial;
RELEASE trial;
SELECT avg(score) FROM Enrollment WHERE cno = 'C2';
