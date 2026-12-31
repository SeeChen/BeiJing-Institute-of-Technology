# Lab 3. Lexical analysis / 实验 3 词法分析

[Compiler labs / 编译原理实验](../README.md)

1. Open the [C input](1.c).
2. Find the identifier and integer rules in [MyCGrammer.g4](MyCGrammer.g4).
3. Compare the rules with the [generated lexer](MyCGrammer/MyCGrammer/MyCGrammerLexer.java).
4. Locate the [framework sources](src/bit/minisys/minicc/) that the later labs use.

The folder name `MyCGrammer` matches the original project. The generated files and the grammar have different roles. Change the grammar first if you need new rules.

## 中文说明

打开 [C 输入文件](1.c)，在[文法](MyCGrammer.g4)中查找标识符和整数的规则。对照[生成的词法分析器](MyCGrammer/MyCGrammer/MyCGrammerLexer.java)查看实现。后续实验使用[框架源码](src/bit/minisys/minicc/)。

`MyCGrammer` 沿用原项目拼写。如需调整规则，请先修改文法文件。

## Check the lexer / 检查词法分析器

The [archived library](MyCGrammer/out/artifacts/MyCGrammer_jar/MyCGrammer.jar) contains 143 Java 17 classes. Keep its [ANTLR 4.8 dependency](MyCGrammer/out/artifacts/MyCGrammer_jar/antlr-4.8-complete.jar) in the same folder.

存档文法库包含 143 个 Java 17 类。请把 ANTLR 4.8 依赖保留在该库所在目录。

For JDK 8, build the classes from [source](MyCGrammer/MyCGrammer/). Open PowerShell in this lab folder. The following commands use a new temporary folder and the [ANTLR library](MyCGrammer/lib/antlr-4.8-complete.jar).

使用 JDK 8 时，请从源码重新编译。在本实验目录打开 PowerShell，执行以下命令。编译结果会写入新的临时目录。

```powershell
$classes = Join-Path ([IO.Path]::GetTempPath()) ([IO.Path]::GetRandomFileName())
$antlr = 'MyCGrammer/lib/antlr-4.8-complete.jar'
$files = (Get-ChildItem -LiteralPath 'MyCGrammer/MyCGrammer' -Filter '*.java' -File).FullName
New-Item -ItemType Directory -Path $classes -ErrorAction Stop | Out-Null
javac -proc:none -encoding UTF-8 -cp $antlr -d $classes $files
if ($LASTEXITCODE -ne 0) { throw 'Compilation failed. / 编译失败。' }
java -cp "$classes;$antlr" org.antlr.v4.gui.TestRig MyCGrammer.MyCGrammer tokens -tokens 1.c
```

Check for 188 tokens, including the end-of-file marker. The first two tokens are `int` and `add`.

输出应含 188 个词法单元，其中包括文件结束标记。前两个词法单元依次为 `int` 和 `add`。

## Write a token file / 生成词法单元文件

Use a JDK 8 terminal in this lab folder. The [driver](src/bit/minisys/minicc/MyMiniCompiler.java) reads `1.c` by default.
To use a different input or a new output name, supply both paths after the class name.

请在本实验目录使用 JDK 8。[入口程序](src/bit/minisys/minicc/MyMiniCompiler.java)默认读取 `1.c`。需要改变输入或输出文件名时，请在类名后依次加上两个路径。

```sh
javac -proc:none -encoding UTF-8 -cp MyCGrammer/lib/antlr-4.8-complete.jar -d MyCGrammer/out/production/driver -sourcepath "MyCGrammer;src" src/bit/minisys/minicc/MyMiniCompiler.java
java -cp "MyCGrammer/out/production/driver;MyCGrammer/lib/antlr-4.8-complete.jar" bit.minisys.minicc.MyMiniCompiler 1.c 1.c.tokens
```

The commands use the Windows path separator `;`. On Linux or macOS, use `:` in the class path and source path.
Read the first two tokens in `1.c.tokens`. They contain `int` and `add`. The program stops if the output file exists.

命令使用 Windows 的路径分隔符 `;`。在 Linux 或 macOS 上请将类路径和源路径中的分隔符换为 `:`。打开 `1.c.tokens`，前两个词法单元包含 `int` 和 `add`。输出文件已存在时，程序会停止。
