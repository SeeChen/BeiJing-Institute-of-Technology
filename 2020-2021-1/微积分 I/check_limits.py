"""Five limit exercises. Python 3.9+, standard library only.
五个极限算例。只需 Python 3.9 及以上版本的标准库。
"""
from fractions import Fraction
from math import cos, e, exp, fsum, isclose, log, sin, sqrt


def step(x):
    if x <= 0:
        raise ValueError("Use a positive value / 请使用正数")
    return (2 * x + 125 / (x * x)) / 3


def main():
    assert step(2) == 11.75
    for initial in (2, 5, 12):
        x = step(initial)
        for _ in range(20):
            y = step(x)
            assert 5 - 1e-13 <= y <= x + 1e-13
            x = y
        assert isclose(x, 5)
    print("1  Fixed point / 不动点:", x)

    total = Fraction()
    for n in range(1, 101):
        total += Fraction(1, (2*n - 1) * (2*n + 1))
        assert total == Fraction(n, 2*n + 1)
    print("2  S(100):", total)

    x = 1e-10
    direct = (cos(3*x) - cos(7*x)) / x**2
    product = 2 * (sin(5*x)/x) * (sin(2*x)/x)
    assert isclose(product, 20)
    print("3  Direct and product forms / 直接相减与化积:", direct, product)

    x = 1e9
    direct = sqrt(x**4 + 8*x*x + 3) - sqrt(x**4 + x*x)
    u = 1 / x**2
    stable = (7 + 3*u) / (sqrt(1 + 8*u + 3*u*u) + sqrt(1 + u))
    assert isclose(stable, 3.5)
    print("4  Direct and conjugate forms / 直接相减与有理化:", direct, stable)

    n = 10000
    mean_log = fsum(log(exp(k/n)) for k in range(1, n+1)) / n
    assert isclose(mean_log, (n+1)/(2*n))
    assert abs(exp(mean_log) - sqrt(e)) < 0.0001
    print(f"5  G({n}): {exp(mean_log):.6f}    sqrt(e): {sqrt(e):.6f}")


if __name__ == "__main__":
    main()
