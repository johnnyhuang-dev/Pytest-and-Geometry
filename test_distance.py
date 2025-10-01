from distance import euclidean_distance
import math
import pytest

def test_euclidean_distance_positive_coordinates():
    # Arrange
    x1 = 1
    y1 = 1
    x2 = 4
    y2 = 5
    expected_result = math.sqrt(9+16)    

    # Act
    result = euclidean_distance(x1, y1, x2, y2)

    # Assert
    #
    # Note: We use ptest.approx rather than testing for equality
    # between numbers of type float.  This is because float 
    # are approximations and we can have values close to the 
    # mathematically expected result but not be exactly equal.
    # Details: https://docs.pytest.org/en/stable/reference/reference.html#pytest-approx
    assert result == pytest.approx(expected_result)    

