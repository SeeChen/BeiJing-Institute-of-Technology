# Three matrix exercises / 三组矩阵练习

[Course guide / 课程指南](README.md) · [Exact checks / 精确验算](check_matrices.py)

The input values come from three autumn assignments. The worked steps and checks are new. Use `python check_matrices.py` with Python 3.9 or later.

输入数值取自三份秋季作业。解题步骤与验算程序为新编内容。请用 Python 3.9 或更高版本运行 `python check_matrices.py`。

## 1. Solve a system / 求解方程组

**28 October 2020 · Exercise 32 / 2020 年 10 月 28 日 · 第 32 题**

$$
A=\begin{pmatrix}1&2&3\\4&5&6\\7&8&10\end{pmatrix},
\qquad b=\begin{pmatrix}1\\-1\\0\end{pmatrix}.
$$

Solve $Ax=b$. Form the augmented matrix $[A\mid b]$. Subtract four times row 1 from row 2. Subtract seven times row 1 from row 3.

求解 $Ax=b$。构造增广矩阵 $[A\mid b]$。第二行减去第一行的四倍，第三行减去第一行的七倍。

$$
\left(\begin{array}{rrr|r}
1&2&3&1\\
0&-3&-6&-5\\
0&-6&-11&-7
\end{array}\right).
$$

Subtract twice row 2 from row 3. This gives $x_3=3$. Substitute into the second row, then the first.

第三行减去第二行的两倍，得到 $x_3=3$。先代回第二行，再代回第一行。

$$
x=(2/3,-13/3,3)^\mathsf{T},\qquad Ax=(1,-1,0)^\mathsf{T}.
$$

To use the inverse method, find $A^{-1}$ with the row operations in the [inverse notebook](inverse.ipynb). Compare $A^{-1}b$ with the result above.

如需用逆矩阵法，请参考[逆矩阵笔记本](inverse.ipynb)中的行变换，求出 $A^{-1}$，再将 $A^{-1}b$ 与上面的结果比较。

## 2. Construct an orthonormal basis / 构造标准正交基

**2 December 2020 · Exercise 22(1) / 2020 年 12 月 2 日 · 第 22 题第 1 小题**

Start with $a_1=(1,2,3)$, $a_2=(0,2,3)$ and $a_3=(0,0,3)$. Use the Gram–Schmidt process.

取 $a_1=(1,2,3)$、$a_2=(0,2,3)$、$a_3=(0,0,3)$，使用施密特正交化。

1. Keep $v_1=a_1$. Remove the projection of $a_2$ on $v_1$. The remainder is $(-13,2,3)/14$.
2. Use $v_2=(-13,2,3)$ to keep integer coordinates. Remove both projections from $a_3$. The remainder is $(0,-18,12)/13$.
3. Set $v_3=(0,-3,2)$. Check all three pairwise dot products. Each must be zero.

1. 取 $v_1=a_1$。从 $a_2$ 中减去它在 $v_1$ 上的投影，余量为 $(-13,2,3)/14$。
2. 将第二个方向缩放为整数向量 $v_2=(-13,2,3)$。从 $a_3$ 中减去它在前两个方向上的投影，余量为 $(0,-18,12)/13$。
3. 取 $v_3=(0,-3,2)$。检查三组两两点积，结果都应为零。

Divide each vector by its length. / 各向量分别除以自身长度。

$$
e_1=\frac{(1,2,3)}{\sqrt{14}},\qquad
e_2=\frac{(-13,2,3)}{\sqrt{182}},\qquad
e_3=\frac{(0,-3,2)}{\sqrt{13}}.
$$

## 3. Check the eigenvectors / 验算特征向量

**23 December 2020 · Exercise 5.1 / 2020 年 12 月 23 日 · 习题五第 1 题**

$$
B=\begin{pmatrix}1&-3\\-2&2\end{pmatrix},
\qquad C=\begin{pmatrix}2&1&1\\0&1&-1\\0&1&3\end{pmatrix}.
$$

For $B$, the characteristic polynomial is $(\lambda-4)(\lambda+1)$. Check $B(1,-1)^\mathsf{T}=4(1,-1)^\mathsf{T}$ and $B(3,2)^\mathsf{T}=-(3,2)^\mathsf{T}$.

For $C$, set $N=C-2I$. Its three rows are multiples of $(0,1,1)$. Thus $N$ has rank 1. Direct multiplication gives $N^2=0$. The only eigenvalue of $C$ is 2. Its eigenvectors satisfy $y+z=0$. The eigenspace has dimension 2, so $C$ has no basis of three eigenvectors.

矩阵 $B$ 的特征多项式为 $(\lambda-4)(\lambda+1)$。分别将向量 $(1,-1)^\mathsf{T}$ 与 $(3,2)^\mathsf{T}$ 代入，核对特征值 4 和 $-1$。

对矩阵 $C$，令 $N=C-2I$。三行都是 $(0,1,1)$ 的倍数，因此 $N$ 的秩为 1。相乘可得 $N^2=0$。矩阵 $C$ 唯一的特征值为 2。特征向量满足 $y+z=0$。特征子空间的维数为 2，无法得到三个线性无关的特征向量。
