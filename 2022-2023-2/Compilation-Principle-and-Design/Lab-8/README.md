# Lab 8. Target code / 实验 8 目标代码生成

[Build instructions / 编译说明](../README.md)

The report selects x86 as the target. The module reads an abstract syntax tree and writes assembly text.

1. Start with [MyNCGen](src/myTargetCodeGen/MyNCGen.java).
2. Follow the tree traversal in [MyNCBuilder](src/myTargetCodeGen/MyNCBuilder.java).
3. Inspect the data and code sections in [ASMProgram](src/myTargetCodeGen/ASMProgram.java).

[TemporaryValue](src/bit/minisys/minicc/icgen/TemporaryValue.java) distinguishes a memory value, an address and the EBX register.
The module also includes [semantic analysis](src/mySemantic/) and [intermediate code](src/myICGen/).

## 中文说明

报告选择 x86 为目标平台。模块读取抽象语法树并写出汇编文本。按入口、语法树遍历、汇编程序输出的顺序阅读代码。

本实验的临时变量区分内存值、地址与 EBX 寄存器。请优先使用本目录的版本。目录还保留了配套的语义分析与中间代码模块。
