"""Airline customer features on fictional rows / 用虚构数据计算航空客户特征。"""

from datetime import date
from statistics import mean, stdev


def features(row):
    """Return membership length, recency, frequency, distance, and discount."""
    joined = date.fromisoformat(row["FFP_DATE"])
    observed = date.fromisoformat(row["LOAD_TIME"])
    if joined > observed:
        raise ValueError("The membership date must not follow the observation date.")
    return {
        "L": (observed - joined).days / 30,
        "R": float(row["LAST_TO_END"]),
        "F": int(row["FLIGHT_COUNT"]),
        "M": float(row["SEG_KM_SUM"]),
        "C": float(row["avg_discount"]),
    }


def standardize(records):
    """Use sample standard deviations, as in the original data frame."""
    if len(records) < 2:
        raise ValueError("Use at least two rows.")
    values = [features(row) for row in records]
    result = [{} for _ in values]
    for key in "LRFMC":
        column = [row[key] for row in values]
        center, scale = mean(column), stdev(column)
        for output, value in zip(result, column):
            output["Z" + key] = (value - center) / scale if scale else 0.0
    return result


if __name__ == "__main__":
    fields = ("FFP_DATE", "LOAD_TIME", "LAST_TO_END", "FLIGHT_COUNT",
              "SEG_KM_SUM", "avg_discount")
    # Fictional records only. / 仅使用虚构记录。
    rows = [
        ("2020-01-01", "2021-01-01", 30, 4, 2800, 0.80),
        ("2020-07-01", "2021-01-01", 60, 2, 1400, 0.60),
        ("2019-07-01", "2021-01-01", 15, 6, 4200, 1.00),
    ]
    for record in standardize([dict(zip(fields, row)) for row in rows]):
        print({key: round(value, 3) for key, value in record.items()})
