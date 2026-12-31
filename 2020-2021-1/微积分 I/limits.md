# Five limits from the autumn exercises / 秋季作业中的五个极限

[Course guide / 课程指南](README.md) · [Python checks / Python 验算](check_limits.py)

The examples use formulas from three exercise sheets. The dates identify the source sheets. The solutions and the numerical checks are new.

例题采用三份作业中的公式，日期对应原题单。解法和数值验算为新编内容。

## 1. Bound the sequence / 确定数列的界

**24 September 2020 / 2020 年 9 月 24 日**

$$
x_1>0,\qquad x_{n+1}=F(x_n),\qquad F(x)=\frac{2x+125/x^2}{3}.
$$

First, subtract 5 from the next term. Then subtract the current term.

先计算下一项与 5 的差，再计算相邻两项的差。

$$
F(x)-5=\frac{(x-5)^2(2x+5)}{3x^2},\qquad
F(x)-x=\frac{125-x^3}{3x^2}.
$$

The first expression gives $x_2\ge 5$. The second gives $x_{n+1}\le x_n$ for $n\ge 2$.
The sequence has a lower bound and decreases or stays constant from the second term. Its limit $L$ satisfies $L^3=125$. Thus $L=5$.

第一式给出 $x_2\ge 5$。由第二式可知，当 $n\ge 2$ 时，$x_{n+1}\le x_n$。数列从第二项起单调不增，且有下界。极限 $L$ 满足 $L^3=125$，所以 $L=5$。

**Check / 验算** · Try $x_1=2$. The next term is $11.75$. This shows why the proof starts at $x_2$. / 取 $x_1=2$，可得 $x_2=11.75$。此例说明为何单调性要从第二项开始证明。

## 2. Cancel adjacent terms / 相邻项相消

**24 September 2020 / 2020 年 9 月 24 日**

Write the first three terms before you take the limit. / 先展开前三项，再求极限。

$$
S_n=\sum_{k=1}^n\frac{1}{(2k-1)(2k+1)}
=\frac12\sum_{k=1}^n\left(\frac{1}{2k-1}-\frac{1}{2k+1}\right)
=\frac{n}{2n+1}.
$$

Only the first positive fraction and the last negative fraction remain. For $n=3$, the sum is $3/7$. As $n$ increases, the sum approaches $1/2$.

只剩下第一项的正分数和最后一项的负分数。当 $n=3$ 时，和是 $3/7$。当 $n$ 趋于无穷大时，和趋于 $1/2$。

## 3. Compare two cosines / 比较两个余弦值

**10 October 2020 / 2020 年 10 月 10 日**

Use radians. Convert the difference to a product. / 使用弧度。将差化为积。

$$
\frac{\cos(3x)-\cos(7x)}{x^2}
=20\frac{\sin(5x)}{5x}\frac{\sin(2x)}{2x}
\longrightarrow 20\quad(x\to0).
$$

Both sine ratios approach 1. At very small values of $x$, direct subtraction can lose significant digits. Compare the two expressions in the script.

两个正弦比值都趋于 1。若 $x$ 很小，直接相减可能损失有效数字。用脚本比较两种算法。

## 4. Remove the large common term / 消去相同的高阶项

**10 October 2020 / 2020 年 10 月 10 日**

Multiply the difference by its conjugate. Divide the new numerator and denominator by $x^2$.

将根式差乘以它的共轭式，同时保持原式的值不变。再将分子和分母同除以 $x^2$。

$$
\sqrt{x^4+8x^2+3}-\sqrt{x^4+x^2}
=\frac{7+3/x^2}{\sqrt{1+8/x^2+3/x^4}+\sqrt{1+1/x^2}}
\longrightarrow \frac72\quad(x\to+\infty).
$$

## 5. Convert a product to a sum / 化乘积为和

**19 November 2020 / 2020 年 11 月 19 日**

Assume that $f$ is continuous and strictly positive on $[0,1]$. Positivity lets you take the real logarithm at every point.

设 $f$ 在 $[0,1]$ 上连续且处处为正。正值条件保证每一点都能取实对数。

$$
G_n=\left(\prod_{k=1}^n f(k/n)\right)^{1/n},\qquad
\ln G_n=\frac1n\sum_{k=1}^n \ln f(k/n)
\longrightarrow \int_0^1 \ln f(t)\,dt.
$$

Apply the exponential function to both sides. For $f(t)=e^t$, the finite average of the logarithms is $(n+1)/(2n)$. The geometric mean approaches $\sqrt e$.

两边取指数。以 $f(t)=e^t$ 为例，对数的有限平均值为 $(n+1)/(2n)$，几何平均值趋于 $\sqrt e$。

Run `python check_limits.py` with Python 3.9 or later. The script checks specific inputs. Use the algebra above to justify each limit.

用 Python 3.9 或更高版本运行 `python check_limits.py`。脚本检查若干具体数值。各极限的证明见上文。
