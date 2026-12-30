import pytest
from convert import convert


def test_conversion():
    assert convert(1) == 149597870700
    assert convert(50) == 7479893535000
    assert convert(1) == 149597870700
    assert convert(50) == 7479893535000

# Test for errors
def test_error():
    with pytest.raises(TypeError):
        convert("1")