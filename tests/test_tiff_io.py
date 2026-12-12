import numpy as np
import pytest
import tifffile

from hyphal_analysis.tiff_io import inspect_tiff, load_plane


def test_single_plane_round_trip(tmp_path):
    image = np.arange(60, dtype=np.uint16).reshape(6, 10)
    path = tmp_path / "synthetic.tif"
    tifffile.imwrite(path, image)
    info = inspect_tiff(path)
    assert info.axes == "YX"
    assert info.shape == (6, 10)
    np.testing.assert_array_equal(load_plane(path), image)


def test_timeseries_requires_time_index(tmp_path):
    frames = np.arange(3*8*9, dtype=np.uint16).reshape(3, 8, 9)
    path = tmp_path / "synthetic_ome.tif"
    tifffile.imwrite(path, frames, ome=True, metadata={"axes": "TYX"})
    assert inspect_tiff(path).axes == "TYX"
    with pytest.raises(ValueError, match="explicit --time"):
        load_plane(path)
    np.testing.assert_array_equal(load_plane(path, time_index=2), frames[2])


def test_z_stack_rejected(tmp_path):
    stack = np.zeros((3, 8, 9), dtype=np.uint8)
    path = tmp_path / "zstack.ome.tif"
    tifffile.imwrite(path, stack, ome=True, metadata={"axes": "ZYX"})
    with pytest.raises(ValueError, match="Unsupported axes"):
        load_plane(path)
