import pytest
from convert import convert


def test_int_conversion():
    assert convert(1) == 149597870700
    assert convert(50) == 7479893535000


# Test for errors
def test_error():
    with pytest.raises(TypeError):
        convert("1")


# Test for floating points (approximation)
def test_float_conversion():
    # Using pytest.approx()
    # Using abs param for +- ans acception
    # Example pytest.approx(1, abs=1), means accept 0 <= 1 <= 2
    assert convert(0.001) == pytest.approx(149597870.691, abs=1e-2)
