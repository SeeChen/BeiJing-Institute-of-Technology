# Java Programming / Java 语言程序设计

[Year 2 · Term 1 / 大二上](../README.md) · [All terms](../../README.md) · [全部学期](../../README.zh-CN.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [2021 project brief and a packaging exercise / 2021 年课设要求与打包练习](Practice/project-checklist.md) | Guide / 指南 | Adaptation / 改编 |
| [An offline Java 8 reading log with a self-test / Java 8 离线阅读记录与自检](Practice/ReadingLog.java) | Java | New material / 新编 |
| [74 lessons and the counts of matching Java sources / 74 节课与对应的 Java 源文件数](Practice/lesson-map.csv) | CSV | Index / 索引 |

The lesson map counts 440 files across the original lecture examples. It is separate from the 36 chapters under src. The project checklist gives build and packaging commands for the new Java example.

课程对照表按讲次统计原课件的 440 个示例源码文件。这组资料与 src 下的 36 章分别编排。课设清单含新示例的编译和打包命令。

## Course notes / 课程说明

The Java course ran in this term. The src folder groups 36 chapters of supplementary examples by topic.
The archive does not identify them as course submissions.

本学期开设 Java 语言程序设计。这里按主题整理了 36 章补充示例。现有资料无法确认它们是课程提交件。

## Run the first example / 运行第一个示例

Use a JDK with `javac` and `java` on the system path.

1. Open a terminal in the repository root.
2. Create an empty output folder.
3. Compile [Welcome.java](src/chapter1/Welcome.java).
4. Run the class with its package name.

```sh
mkdir java-out
javac -d java-out 2021-2022-1/Java/src/chapter1/Welcome.java
java -cp java-out chapter1.Welcome
```

The program prints `Welcome to Java!`. Some examples illustrate errors. Compile one example at a time.

请使用能在命令行运行 `javac` 和 `java` 的 JDK。在仓库根目录依次执行上述命令，创建输出目录、编译并运行示例。程序输出 `Welcome to Java!`。部分示例用于演示错误，请逐个编译。

## Chapters / 章节

| Chapter / 章 | Topic / 主题 | Files / 文件数 |
| --- | --- | ---: |
| [1](src/chapter1/) | First programs / 入门程序 | 6 |
| [2](src/chapter2/) | Types and arithmetic / 类型与运算 | 10 |
| [3](src/chapter3/) | Decisions / 条件判断 | 9 |
| [4](src/chapter4/) | Math and strings / 数学与字符串 | 6 |
| [5](src/chapter5/) | Loops / 循环 | 15 |
| [6](src/chapter6/) | Methods / 方法 | 12 |
| [7](src/chapter7/) | Arrays / 数组 | 10 |
| [8](src/chapter8/) | Multidimensional arrays / 多维数组 | 6 |
| [9](src/chapter9/) | Classes and objects / 类与对象 | 11 |
| [10](src/chapter10/) | Object design / 对象设计 | 10 |
| [11](src/chapter11/) | Inheritance / 继承 | 10 |
| [12](src/chapter12/) | Exceptions and text files / 异常与文本文件 | 22 |
| [13](src/chapter13/) | Interfaces and abstract classes / 接口与抽象类 | 16 |
| [14](src/chapter14/) | JavaFX basics / JavaFX 基础 | 21 |
| [15](src/chapter15/) | Events and animation / 事件与动画 | 20 |
| [16](src/chapter16/) | Controls and media / 控件与媒体 | 15 |
| [17](src/chapter17/) | Binary files / 二进制文件 | 8 |
| [18](src/chapter18/) | Recursion / 递归 | 9 |
| [19](src/chapter19/) | Generics / 泛型 | 14 |
| [20](src/chapter20/) | Lists and queues / 列表与队列 | 11 |
| [21](src/chapter21/) | Sets and maps / 集合与映射 | 9 |
| [22](src/chapter22/) | Algorithm efficiency / 算法效率 | 8 |
| [23](src/chapter23/) | Sorting / 排序 | 8 |
| [24](src/chapter24/) | Custom collections / 自定义集合 | 9 |
| [25](src/chapter25/) | Search trees / 搜索树 | 8 |
| [26](src/chapter26/) | AVL trees / AVL 树 | 2 |
| [27](src/chapter27/) | Hash tables / 散列表 | 5 |
| [28](src/chapter28/) | Graphs / 图 | 13 |
| [29](src/chapter29/) | Weighted graphs / 带权图 | 6 |
| [30](src/chapter30/) | Streams / 流处理 | 12 |
| [31](src/chapter31/) | JavaFX controls / JavaFX 控件 | 13 |
| [32](src/chapter32/) | Concurrency / 并发 | 10 |
| [33](src/chapter33/) | Networking / 网络编程 | 10 |
| [34](src/chapter34/) | JDBC / 数据库连接 | 7 |
| [35](src/chapter35/) | SQL and row sets / SQL 与行集 | 8 |
| [36](src/chapter36/) | Internationalization / 国际化 | 8 |

## Dependencies / 依赖项

- The JavaFX examples require the JavaFX libraries.
- The JDBC examples require a compatible driver and a test database.
- For noninteractive connections, set `BIT_DB_URL`, `BIT_DB_USER` and `BIT_DB_PASSWORD` in your environment.
- The two database clients with login forms use the values that you enter.
- Some programs write files or change database rows. Use disposable test data.

图形界面示例需要 JavaFX。数据库示例需要匹配的 JDBC 驱动和测试库。没有登录表单的示例从环境变量读取连接地址、用户名和密码。另两个客户端通过表单读取连接信息。部分程序会写入文件或修改数据库记录，请使用可丢弃的测试数据。

## Compilation check / 批量编译检查

JDK 8 with JavaFX compiled 373 source files together. The check used UTF-8 and excluded the four files below.

| File / 文件 | Reason / 原因 |
| --- | --- |
| [ShowSyntaxErrors.java](src/chapter1/ShowSyntaxErrors.java) | The errors are part of the lesson. / 示例故意保留语法错误。 |
| [AVLTree.java](src/chapter26/AVLTree.java) | This version expects a compatible BST in the same package. / 此版本依赖同包中兼容的 BST。 |
| [TestAVLTree.java](src/chapter26/TestAVLTree.java) | The test requires that AVL tree. / 测试依赖上述 AVL 树。 |
| [AbstractGraph.java](src/chapter28/AbstractGraph.java) | Its search methods return a different tree type from [Graph](src/chapter28/Graph.java). / 搜索方法返回的树类型与接口不同。 |

Open PowerShell in this Java folder. The commands create a new output directory under the system temporary folder.

```powershell
$skip = 'ShowSyntaxErrors.java', 'AVLTree.java', 'TestAVLTree.java', 'AbstractGraph.java'
$out = Join-Path $env:TEMP ("bit-java-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $out | Out-Null
$files = Get-ChildItem src -Recurse -Filter '*.java' | Where-Object { $_.Name -notin $skip }
$list = Join-Path $out 'sources.txt'
$files | ForEach-Object { Resolve-Path -Relative $_.FullName } | Set-Content -Encoding ascii $list
javac -proc:none -encoding UTF-8 -sourcepath src -d $out "@$list"
if ($LASTEXITCODE -eq 0) { java -cp $out chapter1.Welcome }
```

Some examples use internal row set classes or unchecked operations. The compiler can show warnings.
The current [breadth-first](src/chapter28/TestBFS.java) and [depth-first](src/chapter28/TestDFS.java) examples use [UnweightedGraph](src/chapter28/UnweightedGraph.java).

使用包含 JavaFX 的 JDK 8，在本 Java 目录打开 PowerShell。上述命令会在系统临时目录创建独立输出目录，用 UTF-8 编译 373 个源码文件。其余四个文件保留供对照阅读。

部分行集示例使用内部类，部分代码包含未经检查的操作，因此编译器可能显示警告。第 28 章可从广度优先和深度优先示例入手。它们使用与当前接口匹配的无权图实现。
