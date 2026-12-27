# Java examples / Java 示例

[Course index / 课程索引](../README.md)

The [source folder](src/) contains chapters 1 through 36. Each chapter has a separate package.

## Run the first example / 运行第一个示例

Use a JDK with `javac` and `java` on the system path.

1. Open a terminal in the repository root.
2. Create an empty output folder.
3. Compile [Welcome.java](src/chapter1/Welcome.java).
4. Run the class with its package name.

```sh
mkdir java-out
javac -d java-out Java/src/chapter1/Welcome.java
java -cp java-out chapter1.Welcome
```

The program prints `Welcome to Java!`. Some examples in [Chapter 1](src/chapter1/) illustrate errors. Compile each example separately.

## 中文说明

[源码目录](src/)包含第 1 至 36 章，每章使用独立的包。请确保命令行能找到 JDK 的 `javac` 和 `java`。

1. 在仓库根目录打开终端。
2. 新建空的输出目录。
3. 编译 [Welcome.java](src/chapter1/Welcome.java)。
4. 使用含包名的类名运行程序。

程序输出 `Welcome to Java!`。[第 1 章](src/chapter1/)包含演示错误的示例，请逐个编译。
