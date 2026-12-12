"""Local TIFF metadata inspection and strictly selected 2D frame loading."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
import tifffile


@dataclass(frozen=True)
class TiffInfo:
    axes: str
    shape: tuple[int, ...]
    dtype: str
    is_ome: bool
    series_count: int


def inspect_tiff(path: str | Path, *, series_index: int = 0) -> TiffInfo:
    """Read metadata only; never upload the image or its metadata."""
    with tifffile.TiffFile(path) as tif:
        if not 0 <= series_index < len(tif.series):
            raise ValueError(f"Series index {series_index} is invalid")
        series = tif.series[series_index]
        return TiffInfo(series.axes, tuple(series.shape), str(series.dtype),
                        bool(tif.is_ome), len(tif.series))


def load_plane(
    path: str | Path, *, series_index: int = 0,
    time_index: int | None = None, channel_index: int | None = None,
) -> np.ndarray:
    """Select a single YX plane.

    Explicit selection is required for multi-time and multi-channel series.
    Z-stacks, positions, RGB samples, and unknown dimensions are rejected to
    avoid silently mistaking a Z plane for time or a color channel for intensity.
    This starter loads the series into memory; large stacks need lazy IO later.
    """
    with tifffile.TiffFile(path) as tif:
        if not 0 <= series_index < len(tif.series):
            raise ValueError("Invalid TIFF series index")
        series = tif.series[series_index]
        axes = series.axes
        if axes not in {"YX", "TYX", "CYX", "TCYX"}:
            raise ValueError(f"Unsupported axes {axes!r}; select/extract 2D grayscale YX series first")
        if "T" in axes and time_index is None:
            raise ValueError("Time series requires an explicit --time index")
        if "C" in axes and channel_index is None:
            raise ValueError("Multichannel image requires an explicit --channel index")
        arr = series.asarray()
    selectors: list[int | slice] = []
    for axis, size in zip(axes, arr.shape):
        if axis == "T":
            idx = time_index
        elif axis == "C":
            idx = channel_index
        else:
            selectors.append(slice(None))
            continue
        if idx is None or not 0 <= idx < size:
            raise ValueError(f"Invalid {axis} index {idx}; valid range 0..{size-1}")
        selectors.append(idx)
    plane = np.asarray(arr[tuple(selectors)])
    if plane.ndim != 2 or not np.issubdtype(plane.dtype, np.number):
        raise ValueError("Expected a grayscale numeric YX plane")
    return plane
