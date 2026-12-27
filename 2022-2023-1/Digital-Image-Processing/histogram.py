"""Lab 2. Histogram equalization on an 8-bit image / 实验 2 灰度直方图均衡化。"""

import numpy as np


def equalize(image):
    """Map the cumulative histogram to the original intensity range."""
    image = np.asarray(image)
    if image.ndim != 2 or image.size == 0 or image.dtype != np.uint8:
        raise ValueError("Use a nonempty, two-dimensional uint8 array.")
    low, high = int(image.min()), int(image.max())
    counts = np.bincount(image.ravel(), minlength=256)
    cdf = counts.cumsum() / image.size
    # The original lab uses min + CDF * (max - min).
    lookup = np.rint(low + cdf * (high - low)).astype(np.uint8)
    return lookup[image]


if __name__ == "__main__":
    pixels = np.array([[0, 0, 0, 64], [64, 64, 128, 200]], dtype=np.uint8)
    print(equalize(pixels))
