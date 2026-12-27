# Package a Java project / 打包 Java 项目

The archived 2021 brief asked for a working application that used Java as its main language.
It allowed a topic from the lectures or a topic of the student's choice.
The project accounted for 40% of that course grade. The open-book exam accounted for 60%.

2021 年存档要求以 Java 为主要开发语言，实现功能完整的应用。可选择课堂题目，也可自拟题目。
当期课程设计占 40%，开卷考试占 60%。

## Original deliverables / 当期提交物

| Item / 项目 | Check / 检查 |
| --- | --- |
| Java source project / Java 源码工程 | Open the IntelliJ project and compile all sources. / 打开 IntelliJ 工程并编译全部源码。 |
| Executable JAR / 可执行 JAR | Start it in a clean test folder with the specified Java runtime. / 在新的测试目录中用指定运行环境启动。 |
| Development report / 开发文档 | Give the steps for installation and use. Explain the program structure. / 说明安装、使用和程序结构。 |

The original submission instructions contained identifying information. This study copy omits those fields.
The dates and grading rules belong to the archived class.

原提交说明中含身份字段，公开学习版已省略。日期与评分规则仅对应当期课程。

## Practice with ReadingLog / 阅读记录练习

The [example](ReadingLog.java) uses classes, exceptions, streams, maps and LocalDate.
Use a JDK that includes javac and jar. The example runs on Java 8.
Run these commands from this folder in PowerShell. Each run creates a separate temporary build folder.

[示例](ReadingLog.java)使用类、异常、流、映射和日期类型。使用含 javac 和 jar 的 JDK。
在本目录打开 PowerShell，执行下列命令。每次运行都会新建独立的临时构建目录。

~~~powershell
$build = Join-Path ([System.IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $build | Out-Null
javac -encoding UTF-8 -d $build ReadingLog.java
if ($LASTEXITCODE -ne 0) { throw "Compilation failed" }
$app = Join-Path $build "reading-log.jar"
jar cfe $app ReadingLog -C $build ReadingLog.class -C $build 'ReadingLog$Entry.class'
if ($LASTEXITCODE -ne 0) { throw "Packaging failed" }
java -jar $app
~~~

The output has two lines. The example excludes the final date from the interval.

输出应为两行。统计区间不包含结束日期。

~~~text
Databases 15 min
Java 50 min
~~~

## Report outline / 报告提纲

1. List the runtime, build tools and output files. / 列出运行环境、开发工具和输出文件。
2. Explain how a reader starts the program. / 说明如何启动程序。
3. Draw a use case for one weekly summary. / 绘制一周汇总的用例。
4. Identify the entry class and the rule for invalid data. / 指出记录类和无效数据处理规则。
5. Explain how the map groups entries. Estimate the cost for n rows and k courses. / 说明如何分组，估算 n 行记录和 k 门课时的开销。
6. Test a date at each end of the interval and one negative duration. / 验证区间两个端点和一个负时长。
