import numpy as np
import pytest

from hyphal_analysis.ridges import enhance_ridges, normalize_intensity


def test_flat_image_has_no_ridge_response():
    img = np.zeros((64, 64), dtype=np.uint16)
    assert not np.any(enhance_ridges(img))


def test_bright_horizontal_ridge():
    x = np.arange(96, dtype=np.float32)
    profile = np.exp(-0.5*((x-48)/2.5)**2)
    img = np.repeat(profile[:, None], 96, axis=1)
    response = enhance_ridges(img)
    assert response.shape == img.shape
    assert np.isfinite(response).all()
    assert response[48, 48] > response[10, 48]


def test_nonfinite_rejected():
    img = np.ones((20, 20))
    img[0, 0] = np.nan
    with pytest.raises(ValueError, match="finite"):
        normalize_intensity(img)
