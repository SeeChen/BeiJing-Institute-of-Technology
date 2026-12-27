"""Lab 3. RGB segmentation with k-means / 实验 3 用 K 均值进行彩色图像分割。"""

import numpy as np


def segment(image, k=3, seed=0, max_steps=100):
    """Replace each pixel with its cluster mean. Keep the input dimensions."""
    image = np.asarray(image)
    if (image.ndim != 3 or image.shape[-1] != 3 or image.size == 0
            or image.dtype != np.uint8):
        raise ValueError("Use a nonempty H x W x 3 uint8 array.")
    pixels = image.reshape(-1, 3).astype(np.float64)
    colors = np.unique(pixels, axis=0)
    if not 1 <= k <= len(colors) or max_steps < 1:
        raise ValueError("Check the number of colors and the iteration limit.")
    rng = np.random.default_rng(seed)
    centers = colors[rng.choice(len(colors), k, replace=False)]
    previous = None
    for _ in range(max_steps):
        distances = np.column_stack([
            np.sum((pixels - center) ** 2, axis=1) for center in centers
        ])
        labels = distances.argmin(axis=1)
        if np.array_equal(previous, labels):
            break
        previous = labels
        for i in range(k):
            members = pixels[labels == i]
            if members.size:
                centers[i] = members.mean(axis=0)
    return np.rint(centers[labels]).astype(np.uint8).reshape(image.shape)


if __name__ == "__main__":
    sample = np.array([
        [[4, 6, 8], [8, 10, 12], [240, 240, 240]],
        [[0, 2, 4], [244, 244, 244], [248, 248, 248]],
    ], dtype=np.uint8)
    print(segment(sample, k=2))
