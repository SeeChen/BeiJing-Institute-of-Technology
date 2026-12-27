# Lab 6. Semantic analysis / 实验 6 语义分析

[Build instructions / 编译说明](../README.md)

[MySemantic](src/bit/minisys/minicc/semantic/MySemantic.java) reads an abstract syntax tree from JSON. It creates the global scope and starts the visitor.

| Source / 源码 | Role / 作用 |
| --- | --- |
| [ASTNode](src/bit/minisys/minicc/parser/ast/ASTNode.java) | Stores the scope for this lab / 保存本实验的作用域 |
| [SymbolTable](src/bit/minisys/minicc/semantic/SymbolTable.java) | Finds a name in the current scope or a parent scope / 在本层或父层查找名称 |
| [SymbolTableVisitor](src/bit/minisys/minicc/semantic/SymbolTableVisitor.java) | Visits declarations and statements / 遍历声明和语句 |
| [SemanticErrorHandler](src/bit/minisys/minicc/semantic/SemanticErrorHandler.java) | Reports undeclared names, duplicate declarations and loop errors / 报告未声明、重复声明和循环控制错误 |

Use this lab's `ASTNode` first. Its scope uses `bit.minisys.minicc.semantic.SymbolTable`. The earlier version uses a different type.

## 中文说明

入口读取 JSON 格式的抽象语法树，创建全局符号表，再启动访问器。编译时优先使用实验 6 中的 `ASTNode`。它的作用域字段使用本实验的符号表类型，与早期版本不同。
