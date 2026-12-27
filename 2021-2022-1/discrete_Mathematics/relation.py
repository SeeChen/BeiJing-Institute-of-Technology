"""A finite relation on four points. / 四个元素上的有限关系。"""
from itertools import product

items = {"a", "b", "c", "d"}
original = {("a", "b"), ("b", "c"), ("c", "d")}

def transitive(relation):
    return all((a, c) in relation for (a, b), (x, c) in product(relation, repeat=2)
               if b == x)

def closure(points, relation):
    result = set(relation)
    # Allow one more intermediate vertex at each step.
    # 每轮增加一个可使用的中间顶点。
    for pivot in sorted(points):
        result |= {(a, c) for a, c in product(points, repeat=2)
                   if (a, pivot) in result and (pivot, c) in result}
    return result

complete = closure(items, original)
assert not transitive(original)
assert transitive(complete)
assert complete - original == {("a", "c"), ("a", "d"), ("b", "d")}
assert closure(items, complete) == complete
print("Added pairs / 新增有序对", sorted(complete - original))

# A transitive relation need not contain all diagonal pairs.
# 传递关系不一定包含所有对角线元素。
diagonal = {(x, x) for x in items}
assert complete.isdisjoint(diagonal)
assert transitive(complete | diagonal)
print("Reflexive transitive closure / 自反传递闭包", sorted(complete | diagonal))
