"""Exploratory ridge enhancement from image intensity (not identity tracking)."""
from __future__ import annotations

import numpy as np
from skimage.filters import meijering


def normalize_intensity(image: np.ndarray) -> np.ndarray:
    """Robust display-scale normalization; no physical height interpretation."""
    values = np.asarray(image, dtype=np.float32)
    if values.ndim != 2 or not np.isfinite(values).all():
        raise ValueError("Image must be a finite 2-D numeric array")
    low, high = np.percentile(values, [1.0, 99.5])
    if high <= low:
        return np.zeros(values.shape, dtype=np.float32)
    return np.clip((values - low) / (high - low), 0.0, 1.0)


def enhance_ridges(
    image: np.ndarray, *, sigmas: tuple[float, ...] = (1.0, 2.0, 3.0),
    dark_filaments: bool = False,
) -> np.ndarray:
    """Meijering Hessian-based ridge response; not a segmentation or trace."""
    if not sigmas or any(s <= 0 for s in sigmas):
        raise ValueError("sigmas must be nonempty positive scales in pixels")
    norm = normalize_intensity(image)
    if not np.any(norm):
        return np.zeros_like(norm)
    response = meijering(norm, sigmas=sigmas, black_ridges=dark_filaments)
    return np.asarray(response, dtype=np.float32)
