"""Compare the saved partitions with the rule in the example script.
比较原清单与示例脚本的划分规则。No images are required. 无需原图。
"""
from math import ceil


def partition_sizes(total, pool_percent, train_percent):
    pool = ceil(total * pool_percent / 100)
    train = ceil(pool * train_percent / 100)
    return train, pool - train, total - pool


def check_groups(train, validation, test, expected):
    return (not train & validation and not train & test and not validation & test
            and train | validation | test == expected)


if __name__ == "__main__":
    # Small artificial sets demonstrate the checks. / 用虚构编号演示集合检查。
    ids = set(range(6))
    assert check_groups({0, 1, 2}, {3, 4}, {5}, ids)
    assert not check_groups({0, 1, 2}, {2, 3, 4}, {5}, ids)
    assert not check_groups({0, 1, 2}, {4}, {5}, ids)
    saved = (205, 87, 72)
    total = sum(saved)
    assert total == 364 and sum(saved[:2]) == 292
    example = partition_sizes(total, 90, 80)
    assert example == (263, 65, 36)
    print("Train, validation, test / 训练、验证、测试")
    print("Saved lists / 已存清单:", saved)
    print("Example rule / 示例规则:", example)
    # This is one possible rule. The counts alone cannot identify the original rule.
    # 这只是可行规则之一。仅凭数量无法反推原始规则。
    assert partition_sizes(total, 80, 70) == saved
