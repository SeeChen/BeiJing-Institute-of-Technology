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
