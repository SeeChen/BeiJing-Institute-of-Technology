# Compiler Principles and Design / 编译原理与设计

[Year 3 · Term 2 / 大三下](../README.md) · [All terms / 全部学期](../../README.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Lab 8 · Code generation and test cases / 实验八 · 代码生成与测试](Reports/code-generation.pdf) | PDF | Study copy / 公开副本 |
| [Lab 1 · Quicksort in five languages / 实验一 · 五种语言的快速排序](Reports/programming-languages.pdf) | PDF | Study copy / 公开副本 |
| [Lab 3 · Lexical analysis / 实验三 · 词法分析](Reports/lexer.pdf) | PDF | Study copy / 公开副本 |
| [Lab 6 · Semantic analysis / 实验六 · 语义分析](Reports/semantic-analysis.pdf) | PDF | Study copy / 公开副本 |

The four reports preserve the lab sequence. Lab 8 replaces two terminal captures with their numeric results. For the source and build notes, use the lab table below.

四份报告按实验编号对应源码。实验八的两张终端截图改为数值结果。源码入口与编译说明见下表。

## Course notes / 课程说明

| Lab / 实验 | Start here / 入口 | Main output / 主要结果 |
| --- | --- | --- |
| 1 | [Quicksort in five languages / 五种语言的快速排序](Lab-1/) | Timing observations / 计时观察 |
| 3 | [Lexical analysis / 词法分析](Lab-3/) | Tokens / 词法单元 |
| 6 | [Semantic analysis / 语义分析](Lab-6/) | Diagnostics / 诊断信息 |
| 8 | [Target code / 目标代码](Lab-8/) | x86 assembly / x86 汇编 |

## Build the Java modules / 编译 Java 模块

Labs 6 and 8 contain extensions to the BIT-MiniCC course framework. They do not include the full compiler distribution.
Each lab has its own source folder. Some class names occur in more than one version.

The checks used JDK 8 and the course libraries. The library folder must include the BIT-MiniCC support JAR, ANTLR 4.8 and Jackson 2.10.2.

1. Set `MINICC_LIB` to the folder with your course JAR files.
2. Open PowerShell in this course folder.
3. Use a different output folder for each lab.
4. Put the current lab before Lab 3 on the source path.

```powershell
foreach ($lab in 'Lab-6', 'Lab-8') {
    $out = Join-Path $env:TEMP ("bit-" + $lab + "-" + [guid]::NewGuid())
    New-Item -ItemType Directory -Path $out | Out-Null
    $files = (Get-ChildItem "$lab/src" -Recurse -Filter '*.java').FullName
    javac -proc:none -encoding UTF-8 -cp "$env:MINICC_LIB/*" -d $out -sourcepath "$lab/src;Lab-3/src" $files
    if ($LASTEXITCODE -ne 0) { throw "Build failed for $lab" }
    Write-Output $out
}
```

实验 6 和 8 是 BIT-MiniCC 的扩展模块。仓库未附完整课程框架。各实验使用不同版本的同名类，请分别编译。

验证环境为 JDK 8。设置 `MINICC_LIB`，指向包含 BIT-MiniCC 支持库、ANTLR 4.8 和 Jackson 2.10.2 的课程 JAR 目录。在本课程目录打开 PowerShell，执行上述命令。每个实验使用独立输出目录，且本实验源码的查找顺序早于实验 3。
