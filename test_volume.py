from shape_volume import sphere_volume
from shape_volume import cube_volume
from shape_volume import cylinder_volume
import pytest
import math

def test_sphere_volume():
    radius = 5
    expected_result = (4 / 3) * 3.1415926535 * (5 ** 3)
    result = sphere_volume(radius)

    assert result == pytest.approx(expected_result)

def test_cube_volume():
    length = 5
    expected_result = 125
    result = cube_volume(length)

    assert result == pytest.approx(expected_result)

def test_ylinder_volume():
    radius = 5
    height = 6
    expected_result = 3.1415926535 * 25 * 6
    result = cylinder_volume(height, radius)

    assert result == pytest.approx(expected_result)

# Write your test_ functions for sphere_volume, cube_volume, 
# and cylinder_volume below and then delete this comment.

