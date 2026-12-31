"""Use exact fractions for the three matrix exercises.
使用精确分数验算三组矩阵练习。
"""
from fractions import Fraction as F
from itertools import combinations


def dot(u, v):
    assert len(u) == len(v)
    return sum(x*y for x, y in zip(u, v))


def apply(matrix, v):
    return tuple(dot(row, v) for row in matrix)


def solve(matrix, b):
    """Gauss–Jordan elimination / 高斯–约旦消元"""
    n = len(matrix)
    rows = [list(map(F, row)) + [F(rhs)] for row, rhs in zip(matrix, b)]
    for i in range(n):
        pivot = next((j for j in range(i, n) if rows[j][i]), None)
        if pivot is None:
            raise ValueError("No unique solution / 无唯一解")
        rows[i], rows[pivot] = rows[pivot], rows[i]
        scale = rows[i][i]
        rows[i] = [v / scale for v in rows[i]]
        for j in range(n):
            if i != j:
                factor = rows[j][i]
                rows[j] = [x - factor*y for x, y in zip(rows[j], rows[i])]
    return tuple(row[-1] for row in rows)


def residual(vector, basis):
    for direction in basis:
        factor = F(dot(vector, direction), dot(direction, direction))
        vector = tuple(x - factor*y for x, y in zip(vector, direction))
    return vector


def main():
    matrix = ((1, 2, 3), (4, 5, 6), (7, 8, 10))
    rhs = (1, -1, 0)
    x = solve(matrix, rhs)
    assert x == (F(2, 3), F(-13, 3), 3) and apply(matrix, x) == rhs
    print("Solution / 解:", *x)

    u, v, w = (1, 2, 3), (-13, 2, 3), (0, -3, 2)
    assert residual((0, 2, 3), [u]) == tuple(F(x, 14) for x in v)
    assert residual((0, 0, 3), [u, v]) == tuple(F(6*x, 13) for x in w)
    assert all(dot(a, b) == 0 for a, b in combinations([u, v, w], 2))
    squares = [dot(a, a) for a in (u, v, w)]
    assert squares == [14, 182, 13]
    print("Squared lengths / 长度平方:", squares)

    b = ((1, -3), (-2, 2))
    c = ((2, 1, 1), (0, 1, -1), (0, 1, 3))
    for mat, eigenvalue, vector in [(b, 4, (1, -1)), (b, -1, (3, 2)),
                                    (c, 2, (1, 0, 0)), (c, 2, (0, 1, -1))]:
        assert apply(mat, vector) == tuple(eigenvalue*z for z in vector)
    n = tuple(tuple(val - 2*(i == j) for j, val in enumerate(row))
              for i, row in enumerate(c))
    assert n[0] == n[2] == (0, 1, 1) and n[1] == (0, -1, -1)
    assert all(apply(n, col) == (0, 0, 0) for col in zip(*n))
    print("Eigenvectors / 特征向量: OK")


if __name__ == "__main__":
    main()
