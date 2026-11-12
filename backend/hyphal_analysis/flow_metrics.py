"""Verified geometry for *known* tip correspondences (not a tip detector).

Image pixels: x rightward, y downward. Flow angle: degrees counterclockwise
from image rightward (+x), measured in Cartesian coordinates (y upward).
"""
from __future__ import annotations

from dataclasses import dataclass
from math import atan2, cos, degrees, hypot, radians


@dataclass(frozen=True)
class DisplacementResult:
    angle_deg: float
    relative_angle_deg: float
    cos_alignment: float
    speed_um_h: float
    along_flow_um_h: float


def measure_displacement(
    start_xy: tuple[float, float], end_xy: tuple[float, float], *,
    flow_angle_deg: float, um_per_pixel: float, delta_hours: float,
) -> DisplacementResult:
    """Describe an observed tip displacement relative to independently known flow.

    Stationary displacements are undefined in direction: do not call for them.
    Returns calibration-aware speed; does NOT prove rheotropism.
    """
    if um_per_pixel <= 0 or delta_hours <= 0:
        raise ValueError("um_per_pixel and delta_hours must be positive")
    dx = float(end_xy[0] - start_xy[0])
    dy_cartesian = float(start_xy[1] - end_xy[1])
    distance_px = hypot(dx, dy_cartesian)
    if distance_px == 0:
        raise ValueError("Zero displacement has undefined direction; exclude as stationary")
    angle_deg = degrees(atan2(dy_cartesian, dx))
    relative = (angle_deg - float(flow_angle_deg) + 180) % 360 - 180
    alignment = cos(radians(relative))
    speed = distance_px * um_per_pixel / delta_hours
    return DisplacementResult(angle_deg, relative, alignment, speed, speed * alignment)
