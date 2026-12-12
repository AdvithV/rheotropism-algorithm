import math

import pytest

from hyphal_analysis.flow_metrics import measure_displacement


def measure(start, end, flow=180):
    return measure_displacement(start, end, flow_angle_deg=flow,
                                um_per_pixel=0.65, delta_hours=0.5)


def test_leftward_tip_with_leftward_flow():
    result = measure((100, 50), (90, 50))
    assert result.cos_alignment == pytest.approx(1.0)
    assert result.speed_um_h == pytest.approx(13.0)
    assert result.along_flow_um_h == pytest.approx(13.0)


def test_reversing_flow_flips_signed_alignment_not_speed():
    a = measure((100, 50), (90, 50), flow=180)
    b = measure((100, 50), (90, 50), flow=0)
    assert a.cos_alignment == pytest.approx(-b.cos_alignment)
    assert a.along_flow_um_h == pytest.approx(-b.along_flow_um_h)
    assert a.speed_um_h == pytest.approx(b.speed_um_h)


def test_perpendicular_flow():
    result = measure((100, 50), (100, 40), flow=180)
    assert abs(result.cos_alignment) < 1e-12


def test_image_y_down_converted_to_math_y_up():
    result = measure((5, 5), (5, 4), flow=90)
    assert result.cos_alignment == pytest.approx(1.0)


def test_zero_motion_is_undefined_not_aligned():
    with pytest.raises(ValueError, match="Zero displacement"):
        measure((3, 4), (3, 4))


@pytest.mark.parametrize("pixel_size,hours", [(0, 1), (1, 0), (-1, 1)])
def test_invalid_calibration(pixel_size, hours):
    with pytest.raises(ValueError):
        measure_displacement((0, 0), (1, 0),
                             flow_angle_deg=0, um_per_pixel=pixel_size,
                             delta_hours=hours)
